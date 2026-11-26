import sys
from pathlib import Path

from conexao import conectar

RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "dados" / "mg"
# ordem que respeita as chaves estrangeiras
TABELAS = ["Municipio", "Prova", "Item", "Contem", "Participante", "Realiza", "Bens"]

for t in TABELAS:
    if not (DADOS / f"{t.lower()}.csv").exists():
        sys.exit(f"Falta dados/mg/{t.lower()}.csv")

con = conectar(com_banco=False)
cur = con.cursor()
cur.execute("SET GLOBAL local_infile = 1")
for comando in (RAIZ / "sql" / "01_schema.sql").read_text(encoding="utf-8").split(";"):
    if comando.strip():
        cur.execute(comando)

for t in TABELAS:
    arquivo = (DADOS / f"{t.lower()}.csv").as_posix()
    cur.execute(f"LOAD DATA LOCAL INFILE '{arquivo}' INTO TABLE {t} CHARACTER SET utf8mb4 "
                "FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '\"' LINES TERMINATED BY '\\n' IGNORE 1 LINES")
    con.commit()
    cur.execute(f"SELECT COUNT(*) FROM {t}")
    print(f"{t}: {cur.fetchone()[0]} linhas")

cur.execute("ANALYZE TABLE " + ", ".join(TABELAS))
cur.fetchall()
con.close()
