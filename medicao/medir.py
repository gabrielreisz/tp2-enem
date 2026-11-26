import csv
import platform
import statistics
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "carga"))
from conexao import conectar

VEZES = 5
SAIDA = RAIZ / "resultados"


def ler(arquivo):
    titulo, tipo, versoes, bloco = "", "", [], "sql"
    for linha in arquivo.read_text(encoding="utf-8").splitlines():
        s = linha.strip()
        if s.startswith("-- @titulo:"):
            titulo = s.split(":", 1)[1].strip()
        elif s.startswith("-- @tipo:"):
            tipo = s.split(":", 1)[1].strip()
        elif s.startswith("-- @versao"):
            nome, desc = s[len("-- @versao"):].split(":", 1)
            versoes.append({"id": nome.strip(), "desc": desc.strip(), "preparar": "", "sql": "", "limpar": ""})
            bloco = "sql"
        elif s in ("-- @preparar", "-- @sql", "-- @limpar"):
            bloco = s[4:]
        elif versoes and not s.startswith("--"):
            versoes[-1][bloco] += linha + "\n"
    return titulo, tipo, versoes


def rodar(cur, comandos):
    for c in comandos.split(";"):
        if c.strip():
            cur.execute(c)


SAIDA.mkdir(exist_ok=True)
con = conectar()
cur = con.cursor()
# com o padrão de 128 MB o banco não cabe na memória e os tempos variam muito
cur.execute("SET GLOBAL innodb_buffer_pool_size = 1073741824")
cur.execute("SELECT VERSION()")
(SAIDA / "ambiente.txt").write_text(
    f"MySQL {cur.fetchone()[0]}\n{platform.platform()}\n{platform.processor() or platform.machine()}\n",
    encoding="utf-8")

escolhidas = sys.argv[1:]
with open(SAIDA / "tempos.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["consulta", "titulo", "tipo", "versao", "descricao", "media_ms", "desvio_ms", "linhas"])
    for arq in sorted((RAIZ / "consultas").glob("q*.sql")):
        if escolhidas and arq.stem not in escolhidas:
            continue
        titulo, tipo, versoes = ler(arq)
        print(arq.stem, titulo)
        for v in versoes:
            sql = v["sql"].strip().rstrip(";")
            rodar(cur, v["preparar"])
            try:
                cur.execute(sql)  # execução de aquecimento, fora da média
                cur.fetchall()
                tempos = []
                for _ in range(VEZES):
                    inicio = time.perf_counter()
                    cur.execute(sql)
                    linhas = cur.fetchall()
                    tempos.append((time.perf_counter() - inicio) * 1000)
                colunas = [c[0] for c in cur.description]
                cur.execute("EXPLAIN ANALYZE " + sql)
                plano = "\n".join(l[0] for l in cur.fetchall())
            finally:
                rodar(cur, v["limpar"])
            nome = f"{arq.stem}_{v['id']}"
            (SAIDA / f"{nome}_explain.txt").write_text(sql + "\n\n" + plano + "\n", encoding="utf-8")
            with open(SAIDA / f"{nome}_resultado.csv", "w", newline="", encoding="utf-8") as fr:
                wr = csv.writer(fr)
                wr.writerow(colunas)
                wr.writerows(linhas[:10])
            media, desvio = statistics.mean(tempos), statistics.stdev(tempos)
            w.writerow([arq.stem, titulo, tipo, v["id"], v["desc"], f"{media:.1f}", f"{desvio:.1f}", len(linhas)])
            print(f"  {v['id']}: {media:8.1f} ms  {len(linhas)} linhas")
con.close()
