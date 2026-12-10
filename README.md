<h1 align="center">ENEM 2023 em MySQL</h1>

<p align="center">
Modelagem relacional dos microdados do ENEM 2023 de Minas Gerais e comparação de dez consultas, cada uma escrita de duas ou três formas, lendo o plano do otimizador com <code>EXPLAIN ANALYZE</code>.<br>
Trabalho prático 2 de Introdução a Banco de Dados (DCC/UFMG, 2026/2).
</p>

<p align="center">
<img alt="MySQL 8" src="https://img.shields.io/badge/MySQL-8.0-4479A1?logo=mysql&logoColor=white">
<img alt="Python" src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white">
<img alt="Dados" src="https://img.shields.io/badge/dados-INEP%20ENEM%202023-2E7D32">
<img alt="Grupo" src="https://img.shields.io/badge/trabalho-em%20grupo-6A1B9A">
</p>

<p align="center">
<img src="er/diagrama_er.png" width="760" alt="Diagrama entidade-relacionamento do banco">
</p>

## Sumário

1. [Sobre](#sobre)
2. [Principais resultados](#principais-resultados)
3. [Minha parte](#minha-parte)
4. [Como rodar](#como-rodar)
5. [Estrutura do repositório](#estrutura-do-repositório)
6. [Dados](#dados)

## Sobre

O banco guarda os resultados do ENEM 2023 de quem fez a prova em Minas Gerais, a partir dos microdados públicos do INEP. Um script em Python filtra os arquivos do Brasil inteiro e outro carrega as 7 tabelas no MySQL.

Em cima disso, cada uma das dez consultas (seleção, junção, agregação e subconsultas) ganhou versões alternativas para medir o que realmente muda o tempo:

| Variação testada | Exemplo |
|---|---|
| Índice | sem índice, índice no filtro e índice que cobre o `SELECT` |
| Forma da consulta | `JOIN` contra `IN` com subconsulta contra condição no `WHERE` |
| Ordem de junção | a do otimizador contra uma forçada com `STRAIGHT_JOIN` |
| Momento da agregação | agregar antes ou depois de juntar as tabelas |

Cada versão roda 5 vezes, e o relatório explica cada diferença a partir do plano de execução.

## Principais resultados

| Achado | Onde apareceu |
|---|---|
| Índice na coluna do filtro deu ganhos de 5 a 30 vezes quando poucas linhas atendem à condição | consultas 2, 4, 5 e 8 |
| Se o índice não cobre as colunas do `SELECT`, o banco volta à tabela para cada linha e o ganho cai | consulta 1 |
| `JOIN`, `IN` e condição no `WHERE` quase sempre geraram o mesmo plano, porque o otimizador reescreve a consulta | consultas 3, 5, 8 e 9 |
| Forçar a ordem das tabelas costumou piorar, mas na consulta 6 a ordem do otimizador era a pior | consulta 6 |
| Agregar antes de juntar evitou ordenar mais de um milhão de linhas e deixou a consulta mais de 2 vezes mais rápida | consulta 10 |
| O índice criado nem chegou a ser usado | consulta 9 |

Os tempos e os planos de cada consulta estão no [relatório](relatorio/TP2_Relatorio_Grupo3.pdf).

## Minha parte

O grupo foi Aline Rigo Ceolin, Augusto Tonidandel Caramelli, Gabriel Costa Reis e Henrique Maia Carvalho Vila Real. Eu escrevi as consultas 1 a 8 com as suas versões, o script de medição e a leitura dos planos com `EXPLAIN ANALYZE`. A divisão completa está em [relatorio/autoavaliacao.md](relatorio/autoavaliacao.md).

## Como rodar

Precisa do MySQL 8 e do Python 3.

```sh
git clone https://github.com/gabrielreisz/tp2-enem.git
cd tp2-enem
pip install -r requirements.txt

# baixe os CSVs de MG (link em "Dados") para dados/mg/
python carga/carregar.py            # cria o banco e carrega as tabelas
python medicao/medir.py             # mede todas as consultas (ou: python medicao/medir.py q04)
python relatorio/gerar_relatorio.py # gera o PDF a partir dos tempos em resultados/
```

Os scripts usam o usuário root sem senha. Se o seu MySQL tem senha, rode antes `export MYSQL_PASSWORD=suasenha`.

<details>
<summary>Marcadores usados nos arquivos de consulta</summary>

- `-- @versao` abre uma versão da consulta
- `-- @preparar` cria o índice antes de medir
- `-- @limpar` apaga o índice depois

As medições do relatório foram feitas no MySQL 8.0.46, todas no mesmo computador.

</details>

## Estrutura do repositório

```text
sql/01_schema.sql     cria o banco e as 7 tabelas
carga/                filtro dos arquivos do INEP, conexão e carga
consultas/            as 10 consultas, cada uma com suas versões
medicao/medir.py      roda cada versão 5 vezes e guarda os tempos
resultados/           tempos, planos de execução e amostras (gerados pela medição)
er/                   requisitos e diagrama ER
relatorio/            relatório, autoavaliação e script que gera o PDF
apresentacao/         slides da apresentação
```

## Dados

Os dados não ficam no repositório. Eles vêm dos [microdados do ENEM 2023](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enem), divulgados pelo INEP.

- [Pasta com os dados](https://drive.google.com/drive/folders/1_2TNvieOtuMtcdd6PYUhGcDOaXT00Ats?usp=sharing): `mg/` tem os 7 CSVs já filtrados (vão em `dados/mg/`); `brutos/` tem os arquivos originais, que só servem para refazer o filtro com `python carga/preparar.py`.
