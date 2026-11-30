import csv
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (Image, KeepTogether, Paragraph, Preformatted, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

TP2 = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
AQUI = Path(__file__).resolve().parent
pdfmetrics.registerFont(TTFont("DJ", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))

cab = ParagraphStyle("cab", fontName="Helvetica-Bold", fontSize=11, leading=14, alignment=TA_CENTER)
h1 = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=11.5, leading=14, spaceBefore=8, spaceAfter=3, keepWithNext=1)
h2 = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=10, leading=12.5, spaceBefore=6, spaceAfter=2)
txt = ParagraphStyle("txt", fontName="Helvetica", fontSize=10, leading=12.6, alignment=TA_JUSTIFY, spaceAfter=3)
item = ParagraphStyle("item", parent=txt, leftIndent=14, firstLineIndent=-14)
rel = ParagraphStyle("rel", fontName="DJ", fontSize=8.3, leading=11.5, leftIndent=10)
cod = ParagraphStyle("cod", fontName="Courier", fontSize=7.8, leading=9.3, leftIndent=6, spaceBefore=1, spaceAfter=2)
cel = ParagraphStyle("cel", fontName="Helvetica", fontSize=8.3, leading=10)

NOMES = sorted(["Gabriel Costa Reis", "Augusto Tonidandel Caramelli", "Aline Rigo Ceolin",
                "Henrique Maia Carvalho Vila Real"])


def num(v, casas=1):
    return f"{float(v):,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def tabela(linhas, larguras=None, fonte=8.3):
    t = Table(linhas, colWidths=larguras, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"), ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), fonte), ("LEADING", (0, 0), (-1, -1), fonte + 1.7),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.grey), ("BACKGROUND", (0, 0), (-1, 0), colors.whitesmoke),
        ("TOPPADDING", (0, 0), (-1, -1), 1.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.6),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    return t


def ler(arquivo):
    versoes, bloco = [], "sql"
    for linha in arquivo.read_text(encoding="utf-8").splitlines():
        s = linha.strip()
        if s.startswith("-- @versao"):
            nome, desc = s[len("-- @versao"):].split(":", 1)
            versoes.append({"id": nome.strip(), "desc": desc.strip(), "preparar": "", "sql": ""})
            bloco = "sql"
        elif s in ("-- @preparar", "-- @sql", "-- @limpar"):
            bloco = s[4:]
        elif versoes and not s.startswith("--") and bloco != "limpar":
            versoes[-1][bloco] += linha + "\n"
    return versoes


tempos = {}
for r in csv.DictReader(open(TP2 / "resultados" / "tempos.csv", encoding="utf-8")):
    tempos[(r["consulta"], r["versao"])] = r
amb = (TP2 / "resultados" / "ambiente.txt").read_text(encoding="utf-8").splitlines()

CONSULTAS = [
    ("q01", "seleção e projeção", "Listar a inscrição, o sexo, a cor/raça e o tipo de escola dos treineiros "
     "com menos de 17 anos (Conclusao = 3 e FaixaEtaria = 1).", 3,
     "Sem índice (A), o MySQL lê as 358.575 linhas de Participante para achar as 31.889 que interessam. Com o "
     "índice em (Conclusao, FaixaEtaria) (B) ele acha as linhas direto, mas ainda precisa voltar à tabela para "
     "buscar Sexo, CorRaca e TipoEscola de cada uma, por isso o ganho é menor do que esperávamos. Na versão C o "
     "índice já tem todas as colunas da consulta (índice de cobertura) e a tabela nem é lida. Foi a mais rápida."),
    ("q02", "seleção e projeção", "Listar as provas em que o participante tirou zero ou tirou 900 ou mais.", 3,
     "Só 4.046 das 1.027.458 linhas de Realiza atendem à condição (0,4%). Sem índice (A) a tabela inteira é "
     "lida. Com o índice em Nota (B) o MySQL faz duas buscas por faixa no índice e o tempo cai mais de 20 vezes. "
     "O UNION ALL (C) faz as mesmas duas buscas, uma em cada SELECT, e ficou praticamente igual à versão B: o "
     "otimizador já sabe resolver o OR com um índice só."),
    ("q03", "junção de duas relações", "Listar os participantes que fizeram a prova em Belo Horizonte.", 3,
     "As versões A e B tiveram o mesmo plano de execução no EXPLAIN: o otimizador transforma o IN em junção. "
     "Ele começa por Municipio, acha a linha de Belo Horizonte e usa o índice da chave estrangeira MunProva para "
     "buscar os 57.959 participantes. A diferença entre as duas está dentro do desvio. Na versão C o "
     "STRAIGHT_JOIN obriga a começar por Participante: as 358.575 linhas são lidas e o município de cada uma é "
     "consultado, o que deixou a consulta cerca de 3 vezes mais lenta."),
    ("q04", "junção de duas relações", "Listar os participantes que tiraram 800 ou mais em alguma prova "
     "objetiva, com o código da prova e a nota.", 3,
     "Na versão A o MySQL lê Realiza inteira, filtra as 8.285 notas e busca cada participante pela chave "
     "primária. Com o índice em Nota (B) a leitura completa some e o tempo cai cerca de 10 vezes. A versão C "
     "mostra o efeito da ordem: começando por Participante, são 358.575 buscas em Realiza para aproveitar só "
     "8.285 linhas, e ela foi a mais lenta das três."),
    ("q05", "junção de duas relações", "Listar os participantes de escola pública que têm 3 ou mais "
     "computadores em casa, com a faixa de renda.", 3,
     "A e B têm o mesmo plano: escrever JOIN ou colocar a condição no WHERE dá no mesmo para o MySQL. Nas duas "
     "ele lê Participante, fica com os 90.592 de escola pública e procura o computador de cada um em Bens. Com "
     "o índice em (Bem, Quantidade) (C) a ordem inverte: ele parte das 20.439 linhas de Bens com 3 ou mais "
     "computadores e só então busca o participante. Ficou cerca de 9 vezes mais rápida."),
    ("q06", "junção de três ou mais relações", "Listar a nota de Matemática e a cor do caderno de quem fez a "
     "prova em Belo Horizonte.", 3,
     "Aqui o otimizador não escolheu a melhor ordem. Nas versões A e B ele começa pelos 13 cadernos de "
     "Matemática, busca as 251.247 notas deles em Realiza, depois o participante de cada nota, e só no fim "
     "descarta quem não é de Belo Horizonte. As subconsultas com IN da versão B viraram a mesma junção, e a subconsulta no SELECT ainda gerou 40.463 buscas extras em Prova, o que explica B ser mais lenta que A. Na versão C "
     "forçamos a ordem em que a consulta foi escrita: Belo Horizonte, seus 57.959 participantes e as notas "
     "deles pela chave primária de Realiza. Menos linhas passam pelas junções e o tempo caiu para cerca de um "
     "terço."),
    ("q07", "junção de três ou mais relações", "Listar as questões mais difíceis (ParamB acima de 2,5) dos "
     "cadernos azuis de Matemática, com a posição no caderno e a habilidade.", 3,
     "As três tabelas são pequenas (52 provas, 2.405 linhas em Contem e 378 itens) e as duas versões seguem a "
     "mesma ordem de junção. Os tempos ficam perto de 1 ms e a diferença é menor que o desvio, então não dá "
     "para dizer que uma é melhor. Com esse volume a forma de escrever não importa."),
    ("q08", "junção de três ou mais relações", "Listar a nota de Matemática e o município da escola de quem "
     "estuda em escola pública rural e não tem computador em casa.", 3,
     "O LEFT JOIN com IS NULL (A) e o NOT EXISTS (B) viraram a mesma operação no plano (antijoin) e os tempos "
     "são equivalentes. Nas duas o MySQL lê Participante inteira para achar os 1.953 alunos de escola pública "
     "rural. Com o índice em (LocalizacaoEscola, DepAdmEscola) (C) ele vai direto a esses alunos e a consulta "
     "ficou cerca de 5 vezes mais rápida."),
    ("q09", "agregação sobre junção", "Calcular a quantidade de participantes e a média de Matemática por "
     "faixa de renda, separando escola pública (2) e privada (3).", 4,
     "As três versões empataram. A subconsulta da versão B é desfeita pelo otimizador e o plano fica igual ao "
     "da A. O índice da versão C não foi usado: o plano é idêntico ao da A, porque o MySQL chega em "
     "Participante pela chave primária a partir das notas de Matemática e, nesse caminho, um índice em "
     "(TipoEscola, Renda) não ajuda. O tempo vem das 251.247 buscas em Participante e do agrupamento em tabela "
     "temporária."),
    ("q10", "agregação sobre junção", "Listar os 10 municípios com maior média nas provas objetivas, entre os "
     "que tiveram pelo menos 500 participantes presentes.", 10,
     "Foi a consulta em que a forma de escrever mais pesou sem usar índice. A versão A junta as três tabelas, "
     "gera 1.027.458 linhas e precisa ordenar todas para agrupar por município e contar os participantes "
     "distintos. A versão B primeiro soma as notas de cada participante, lendo Realiza na ordem da chave "
     "primária, e só depois junta as 263.714 linhas que sobram com Participante e Municipio. Ficou mais de 2 "
     "vezes mais rápida."),
]

s = [Paragraph(l, cab) for l in [
    "UNIVERSIDADE FEDERAL DE MINAS GERAIS", "INSTITUTO DE CIÊNCIAS EXATAS",
    "DEPARTAMENTO DE CIÊNCIA DA COMPUTAÇÃO", "DISCIPLINA: INTRODUÇÃO A BANCO DE DADOS"]]
s += [Spacer(1, 6), Paragraph("TRABALHO PRÁTICO 2", cab), Spacer(1, 7),
      Paragraph("<b>Grupo 3:</b> " + ", ".join(NOMES[:-1]) + " e " + NOMES[-1], txt)]

s.append(Paragraph("1. Requisitos do banco de dados", h1))
for l in (TP2 / "er" / "requisitos.md").read_text(encoding="utf-8").splitlines():
    l = l.strip()
    if not l or l.startswith("#"):
        if l.startswith("## "):
            break
        continue
    if l.startswith("Tema:"):
        s.append(Paragraph("<b>Tema:</b>" + l[5:], txt))
    elif l[0].isdigit():
        n, r = l.split(" ", 1)
        s.append(Paragraph(n + "&nbsp;&nbsp;" + r, item))
    else:
        s.append(Paragraph(l, txt))

s.append(Paragraph("2. Esquema conceitual (diagrama ER)", h1))
lw = 16.2 * cm
s.append(Image(str(TP2 / "er" / "diagrama_er.png"), width=lw, height=lw * 990 / 1480))
s.append(Paragraph(
    "A linha dupla indica participação total, o atributo sublinhado é a chave, a elipse dupla é o atributo "
    "multivalorado e a elipse tracejada é o atributo derivado. Todo participante faz prova em um município "
    "(participação total em FAZ_PROVA_EM), mas nem todo participante tem município de escola nem realizou "
    "prova, e por isso a participação dele em ESTUDA_EM e em REALIZA é parcial. Toda prova do banco foi "
    "realizada por alguém, toda prova contém itens e todo item está em alguma prova.", txt))

s.append(Paragraph("3. Esquema relacional", h1))
for l in [
    "Municipio (<u>CodIbge</u>(nn), Nome(nn), Uf(nn))",
    "Participante (<u>Inscricao</u>(nn), FaixaEtaria, Sexo, EstadoCivil, CorRaca, Conclusao, TipoEscola, Renda, "
    "EscolPai, EscolMae, Moradores, SitRedacao, NotaRedacao, MunProva(nn), MunEscola, DepAdmEscola, "
    "LocalizacaoEscola)",
    "Prova (<u>CodProva</u>(nn), Area(nn), Cor(nn))",
    "Item (<u>CodItem</u>(nn), Habilidade, Gabarito, ParamA, ParamB, ParamC, Anulado(nn))",
    "Contem (<u>CodProva</u>(nn), <u>CodItem</u>(nn), Posicao(nn))",
    "Realiza (<u>Inscricao</u>(nn), <u>CodProva</u>(nn), Nota(nn))",
    "Bens (<u>Inscricao</u>(nn), <u>Bem</u>(nn), Quantidade(nn))",
]:
    s.append(Paragraph(l, rel))
s.append(Spacer(1, 3))
for a, letra, b in [
    ("Participante [MunProva]", "b", "Municipio [CodIbge]"), ("Participante [MunEscola]", "n", "Municipio [CodIbge]"),
    ("Realiza [Inscricao]", "p", "Participante [Inscricao]"), ("Realiza [CodProva]", "b", "Prova [CodProva]"),
    ("Contem [CodProva]", "p", "Prova [CodProva]"), ("Contem [CodItem]", "b", "Item [CodItem]"),
    ("Bens [Inscricao]", "p", "Participante [Inscricao]"),
]:
    s.append(Paragraph(f"{a} <super>{letra}</super>→ {b}", rel))
s.append(Spacer(1, 3))
for l in ["π<sub>CodProva</sub> (Prova) ⊆ π<sub>CodProva</sub> (Realiza)",
          "π<sub>CodProva</sub> (Prova) ⊆ π<sub>CodProva</sub> (Contem)",
          "π<sub>CodItem</sub> (Item) ⊆ π<sub>CodItem</sub> (Contem)"]:
    s.append(Paragraph(l, rel))
s.append(Spacer(1, 3))
s.append(Paragraph(
    "Na notação da aula, a letra sobre a seta é a opção de remoção: b é bloqueio (ON DELETE RESTRICT), p é "
    "propagação (CASCADE) e n é substituição por nulos (SET NULL). As três últimas linhas são as restrições de "
    "totalidade que a chave estrangeira não garante.", txt))
s.append(Paragraph("Justificativa do mapeamento", h2))
for l in [
    "<b>Entidades.</b> Municipio, Participante, Prova e Item viraram uma relação cada, com o identificador como "
    "chave primária.",
    "<b>Atributo multivalorado.</b> Bens virou a relação Bens, com a chave do participante e os dois componentes "
    "(Bem e Quantidade). A chave é (Inscricao, Bem), porque cada bem aparece no máximo uma vez por participante. "
    "A remoção é por propagação: os bens não fazem sentido sem o participante.",
    "<b>FAZ_PROVA_EM (1:N).</b> Usamos o mapeamento otimizado: a chave do município entra em Participante como "
    "MunProva. Ela é obrigatória (nn) porque a participação do participante é total. A remoção é por bloqueio: "
    "um município com participantes não pode ser removido, senão eles ficariam sem município de prova.",
    "<b>ESTUDA_EM (1:N).</b> Também foi para Participante, como MunEscola, junto com os atributos do "
    "relacionamento (DepAdmEscola e LocalizacaoEscola). Aceita nulo porque a participação é parcial. A remoção "
    "é por substituição por nulos: sem o município da escola o participante continua válido.",
    "<b>REALIZA (M:N).</b> Virou uma relação própria, com as chaves de Participante e de Prova formando a chave "
    "primária e o atributo Nota. Para Participante a remoção é por propagação (as notas somem com ele). Para "
    "Prova é por bloqueio: não deixamos apagar um caderno que tem notas lançadas.",
    "<b>CONTEM (M:N).</b> Também virou uma relação própria, com o atributo Posicao. Para Prova a remoção é por "
    "propagação (a lista de questões some com o caderno). Para Item é por bloqueio: uma questão usada em algum "
    "caderno não pode ser removida.",
    "<b>Atributo derivado.</b> Treineiro não virou coluna. Ele é calculado nas consultas como Conclusao = 3.",
    "<b>Totalidade.</b> O MySQL não tem CREATE ASSERTION, então as três restrições de totalidade acima são "
    "garantidas na carga, que só inclui provas realizadas e itens dessas provas. Depois da carga conferimos "
    "com consultas NOT EXISTS, que voltaram zero linhas.",
]:
    s.append(Paragraph(l, txt))

s.append(Paragraph("4. Carga dos dados e medição", h1))
s.append(Paragraph(
    "Usamos os microdados do ENEM 2023 publicados pelo INEP. O arquivo original tem 3.933.955 participantes do "
    "Brasil inteiro. Um script em Python (carga/preparar.py) fica só com quem fez a prova em Minas Gerais e gera "
    "um arquivo CSV por relação, carregado no MySQL com LOAD DATA. Escolhemos 2023 porque nas edições de 2024 e "
    "2025 o INEP separou o perfil do participante e as notas em arquivos que não se ligam.", txt))
s.append(tabela([["Relação", "Municipio", "Participante", "Prova", "Item", "Contem", "Realiza", "Bens"],
                 ["Linhas", "962", "358.575", "52", "378", "2.405", "1.027.458", "3.579.603"]]))
s.append(Spacer(1, 4))
s.append(Paragraph(
    f"Todas as medições foram feitas na mesma máquina ({amb[0]}, {amb[1].split('-')[0]}, 2 núcleos e 7 GB de "
    "memória), por um script (medicao/medir.py) que mede o tempo entre o envio da consulta e a chegada de todas "
    "as linhas. Cada versão é executada uma vez para aquecimento e depois 5 vezes, e a tabela de cada consulta "
    "traz a média e o desvio padrão dessas 5 execuções. Os índices de cada versão são criados antes da medição "
    "e apagados depois, para não interferirem nas outras consultas. Além da chave primária, todas as versões "
    "contam com os índices das chaves estrangeiras. Aumentamos o innodb_buffer_pool_size para 1 GB porque, com "
    "o padrão de 128 MB, o banco não cabia na memória e a mesma consulta variava de 0,3 s a 17 s conforme o que "
    "tinha sido executado antes. Para explicar as diferenças usamos o EXPLAIN ANALYZE de cada versão.", txt))

s.append(Paragraph("5. Consultas", h1))
for n, (q, tipo, espec, mostra, comentario) in enumerate(CONSULTAS, 1):
    versoes = ler(TP2 / "consultas" / f"{q}.sql")
    bloco = [Paragraph(f"Consulta {n} ({tipo})", h2), Paragraph(espec, txt)]
    sql = []
    for v in versoes:
        sql.append(f"-- Versão {v['id']}: {v['desc']}")
        if v["preparar"].strip():
            sql.append(v["preparar"].strip())
        if v is not versoes[0] and v["sql"].strip() == versoes[0]["sql"].strip():
            sql.append("-- (mesma consulta da versão A)")
        else:
            sql.append(v["sql"].strip())
    bloco.append(Preformatted("\n".join(sql), cod))
    res = list(csv.reader(open(TP2 / "resultados" / f"{q}_A_resultado.csv", encoding="utf-8")))
    total = int(tempos[(q, "A")]["linhas"])
    tt = [["Versão", "Média (ms)", "Desvio (ms)"]]
    for v in versoes:
        t = tempos[(q, v["id"])]
        tt.append([v["id"], num(t["media_ms"]), num(t["desvio_ms"])])
    tr = [res[0]] + [[c.replace(".", ",") if c.replace(".", "").isdigit() and "." in c else c for c in l]
                     for l in res[1:1 + mostra]]
    t_tempos, t_res = tabela(tt), tabela(tr)
    t_tempos.hAlign = t_res.hAlign = "CENTER"
    qtd = f"{total:,}".replace(",", ".")
    legenda = (f"Tempos e resultado ({qtd} linhas; a segunda tabela mostra as {mostra} primeiras)."
               if total > mostra else f"Tempos e resultado completo ({qtd} linhas).")
    resto = [Paragraph(legenda, txt), t_tempos, Spacer(1, 5), t_res, Spacer(1, 4), Paragraph(comentario, txt)]
    s.append(KeepTogether(bloco[:2]))
    s.append(bloco[2])
    s.append(KeepTogether(resto))

s.append(Paragraph("6. Conclusões", h1))
s.append(Paragraph(
    "O que mais mudou o tempo das consultas foi ter um índice na coluna do filtro quando poucas linhas "
    "atendem à condição (consultas 2, 4, 5 e 8, com ganhos de 5 a 30 vezes). Quando o índice não tem as "
    "colunas pedidas no SELECT o ganho diminui, como na versão B da consulta 1. Trocar JOIN por subconsulta "
    "com IN, ou por condição no WHERE, quase nunca mudou o plano, porque o otimizador reescreve a consulta "
    "(consultas 3, 5, 8 e 9). A ordem das tabelas só fez diferença quando foi forçada com STRAIGHT_JOIN. Na "
    "maioria das vezes forçar piorou, mas na consulta 6 a ordem escolhida pelo otimizador era a pior. A "
    "consulta 10 mostrou que agregar antes de juntar evita ordenar um milhão de linhas, e a consulta 9 mostrou "
    "que um índice criado pode nem ser usado.", txt))

s.append(Paragraph("7. Autoavaliação", h1))
auto = (TP2 / "relatorio" / "autoavaliacao.md").read_text(encoding="utf-8")
for l in auto.splitlines():
    l = l.strip()
    if not l or l.startswith("#"):
        continue
    if l.startswith("- "):
        s.append(Paragraph("•&nbsp;&nbsp;" + l[2:].replace("**", "<b>", 1).replace("**", "</b>", 1), item))
    else:
        s.append(Paragraph(l, txt))

SimpleDocTemplate(str(TP2 / "relatorio" / "TP2_Relatorio_Grupo3.pdf"), pagesize=A4, leftMargin=1.9 * cm,
                  rightMargin=1.9 * cm, topMargin=1.5 * cm, bottomMargin=1.4 * cm,
                  title="Trabalho Prático 2 - Grupo 3").build(s)
