import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
BRUTOS = RAIZ / "dados" / "brutos"
SAIDA = RAIZ / "dados" / "mg"
LER = dict(sep=";", encoding="latin-1", dtype=str)
UF = "MG"
AREAS = ["CN", "CH", "LC", "MT"]

# perguntas Q008 a Q025 do questionário (dicionário do INEP)
BENS = {
    "Q008": "banheiro", "Q009": "quarto", "Q010": "carro", "Q011": "motocicleta",
    "Q012": "geladeira", "Q013": "freezer", "Q014": "maquina_lavar", "Q015": "secadora",
    "Q016": "micro_ondas", "Q017": "lava_loucas", "Q018": "aspirador", "Q019": "televisao",
    "Q020": "dvd", "Q021": "tv_assinatura", "Q022": "celular", "Q023": "telefone_fixo",
    "Q024": "computador", "Q025": "internet",
}
QTD = {"A": 0, "B": 1, "C": 2, "D": 3, "E": 4}

COLUNAS = (
    ["NU_INSCRICAO", "TP_FAIXA_ETARIA", "TP_SEXO", "TP_ESTADO_CIVIL", "TP_COR_RACA",
     "TP_ST_CONCLUSAO", "TP_ESCOLA", "Q006", "Q001", "Q002", "Q005",
     "TP_STATUS_REDACAO", "NU_NOTA_REDACAO",
     "CO_MUNICIPIO_PROVA", "NO_MUNICIPIO_PROVA", "SG_UF_PROVA",
     "CO_MUNICIPIO_ESC", "NO_MUNICIPIO_ESC", "SG_UF_ESC",
     "TP_DEPENDENCIA_ADM_ESC", "TP_LOCALIZACAO_ESC"]
    + [f"CO_PROVA_{a}" for a in AREAS] + [f"NU_NOTA_{a}" for a in AREAS] + list(BENS)
)


def inteiro(serie):
    return pd.to_numeric(serie, errors="coerce").astype("Int64")


def salvar(df, nome):
    df.to_csv(SAIDA / f"{nome}.csv", index=False, na_rep=r"\N")
    print(f"{nome}: {len(df)} linhas")


micro = BRUTOS / "MICRODADOS_ENEM_2023.csv"
itens = BRUTOS / "ITENS_PROVA_2023.csv"
if not micro.exists() or not itens.exists():
    sys.exit("Coloque os dois arquivos do INEP em dados/brutos/")
SAIDA.mkdir(parents=True, exist_ok=True)

# o arquivo tem 1,7 GB, então é lido em blocos
partes, bens = [], []
for bloco in pd.read_csv(micro, usecols=COLUNAS, chunksize=300_000, **LER):
    bloco = bloco[bloco["SG_UF_PROVA"] == UF]
    b = bloco[["NU_INSCRICAO"] + list(BENS)].melt(id_vars="NU_INSCRICAO", var_name="q", value_name="r")
    b["Quantidade"] = b["r"].map(QTD)
    b = b[b["Quantidade"] > 0]
    bens.append(pd.DataFrame({"Inscricao": b["NU_INSCRICAO"], "Bem": b["q"].map(BENS),
                              "Quantidade": b["Quantidade"].astype(int)}))
    partes.append(bloco.drop(columns=list(BENS)))
d = pd.concat(partes, ignore_index=True)
print(f"{len(d)} participantes em {UF}")

# Realiza: uma linha para cada prova que o participante fez
linhas = []
for a in AREAS:
    r = pd.DataFrame({"Inscricao": d["NU_INSCRICAO"], "CodProva": inteiro(d[f"CO_PROVA_{a}"]),
                      "Nota": pd.to_numeric(d[f"NU_NOTA_{a}"], errors="coerce")})
    linhas.append(r.dropna())
realiza = pd.concat(linhas, ignore_index=True)

# Prova, Item e Contem: só os cadernos que alguém de MG fez
it = pd.read_csv(itens, **LER)
it["CO_PROVA"] = inteiro(it["CO_PROVA"])
it = it[it["CO_PROVA"].isin(realiza["CodProva"])]
prova = it.groupby("CO_PROVA", as_index=False).agg(Area=("SG_AREA", "first"), Cor=("TX_COR", "first"))
prova = prova.rename(columns={"CO_PROVA": "CodProva"})
# a questão 86783 vem com habilidades diferentes entre cadernos; fica a mais frequente
moda = lambda s: s.mode().iloc[0] if s.notna().any() else None
item = it.groupby("CO_ITEM", as_index=False).agg(
    Habilidade=("CO_HABILIDADE", moda), Gabarito=("TX_GABARITO", moda), ParamA=("NU_PARAM_A", moda),
    ParamB=("NU_PARAM_B", moda), ParamC=("NU_PARAM_C", moda), Anulado=("IN_ITEM_ABAN", moda))
item = item.rename(columns={"CO_ITEM": "CodItem"})
contem = it[["CO_PROVA", "CO_ITEM", "CO_POSICAO"]].drop_duplicates(["CO_PROVA", "CO_ITEM"])
contem.columns = ["CodProva", "CodItem", "Posicao"]
realiza = realiza[realiza["CodProva"].isin(prova["CodProva"])]

mp = d[["CO_MUNICIPIO_PROVA", "NO_MUNICIPIO_PROVA", "SG_UF_PROVA"]]
me = d[["CO_MUNICIPIO_ESC", "NO_MUNICIPIO_ESC", "SG_UF_ESC"]]
mp.columns = me.columns = ["CodIbge", "Nome", "Uf"]
municipio = pd.concat([mp, me]).dropna().drop_duplicates("CodIbge")

participante = pd.DataFrame({
    "Inscricao": d["NU_INSCRICAO"],
    "FaixaEtaria": inteiro(d["TP_FAIXA_ETARIA"]),
    "Sexo": d["TP_SEXO"],
    "EstadoCivil": inteiro(d["TP_ESTADO_CIVIL"]),
    "CorRaca": inteiro(d["TP_COR_RACA"]),
    "Conclusao": inteiro(d["TP_ST_CONCLUSAO"]),
    "TipoEscola": inteiro(d["TP_ESCOLA"]),
    "Renda": d["Q006"],
    "EscolPai": d["Q001"],
    "EscolMae": d["Q002"],
    "Moradores": inteiro(d["Q005"]),
    "SitRedacao": inteiro(d["TP_STATUS_REDACAO"]),
    "NotaRedacao": inteiro(d["NU_NOTA_REDACAO"]),
    "MunProva": inteiro(d["CO_MUNICIPIO_PROVA"]),
    "MunEscola": inteiro(d["CO_MUNICIPIO_ESC"]),
    "DepAdmEscola": inteiro(d["TP_DEPENDENCIA_ADM_ESC"]),
    "LocalizacaoEscola": inteiro(d["TP_LOCALIZACAO_ESC"]),
})

salvar(municipio, "municipio")
salvar(prova, "prova")
salvar(item, "item")
salvar(contem, "contem")
salvar(participante, "participante")
salvar(realiza, "realiza")
salvar(pd.concat(bens, ignore_index=True), "bens")
