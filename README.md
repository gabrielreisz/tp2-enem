# ENEM 2023 em MySQL: modelagem e otimização de consultas

Banco relacional com os microdados do ENEM 2023 de Minas Gerais e dez consultas, cada uma escrita de duas ou três formas para comparar o tempo de execução e entender o plano escolhido pelo otimizador.

Trabalho prático 2 de Introdução a Banco de Dados (DCC/UFMG, 2026/2), feito em grupo por Aline Rigo Ceolin, Augusto Tonidandel Caramelli, Gabriel Costa Reis e Henrique Maia Carvalho Vila Real.

<p align="center">
<img src="er/diagrama_er.png" width="720" alt="Diagrama entidade-relacionamento do banco">
</p>

## O que tem aqui

- Requisitos, diagrama ER e esquema relacional com 7 tabelas, a partir dos microdados públicos do INEP.
- Script em Python que filtra os arquivos do Brasil inteiro e deixa só quem fez a prova em MG.
- Dez consultas (seleção, junção, agregação, subconsultas), cada uma com versões alternativas: com e sem índice, JOIN contra `IN`, ordem de junção forçada com `STRAIGHT_JOIN`, agregar antes ou depois de juntar.
- Medição automática: cada versão roda 5 vezes e o plano é lido com `EXPLAIN ANALYZE`.
- Relatório com os tempos e a explicação de cada diferença.

## Minha parte

Escrevi as consultas 1 a 8 com as suas versões, o script de medição e a leitura dos planos de execução. A divisão completa está em [relatorio/autoavaliacao.md](relatorio/autoavaliacao.md).

## Principais resultados

- Índice na coluna do filtro foi o que mais mudou o tempo quando poucas linhas atendem à condição: ganhos de 5 a 30 vezes nas consultas 2, 4, 5 e 8.
- Quando o índice não cobre as colunas do `SELECT`, o banco ainda precisa voltar à tabela para cada linha e o ganho cai (consulta 1).
- Trocar JOIN por subconsulta com `IN` ou por condição no `WHERE` quase nunca mudou o plano, porque o otimizador reescreve a consulta.
- Forçar a ordem das tabelas costumou piorar. Na consulta 6, porém, a ordem escolhida pelo otimizador era a pior.
- Agregar as notas antes de juntar evitou ordenar mais de um milhão de linhas e deixou a consulta 10 mais de 2 vezes mais rápida.
- Na consulta 9, o índice criado nem chegou a ser usado.

Os números e os planos de cada consulta estão no [relatório](relatorio/TP2_Relatorio_Grupo3.pdf).

## Como rodar

1. Instale o MySQL 8, o Python 3 e as bibliotecas: `pip install -r requirements.txt`
2. Baixe os dados na [pasta do Drive](https://drive.google.com/drive/folders/1_2TNvieOtuMtcdd6PYUhGcDOaXT00Ats?usp=sharing):
   - `mg`: os 7 CSVs já filtrados, um por tabela. Coloque em `dados/mg/`.
   - `brutos`: os arquivos originais do INEP. Só servem para refazer o filtro com `python carga/preparar.py`; ficam em `dados/brutos/`.
3. Crie e carregue o banco: `python carga/carregar.py`
4. Meça as consultas: `python medicao/medir.py` (ou `python medicao/medir.py q04` para uma só)
5. Gere o relatório: `python relatorio/gerar_relatorio.py`

Os scripts usam o usuário root sem senha. Se o seu MySQL tem senha, rode antes `export MYSQL_PASSWORD=suasenha`.

Nos arquivos de consulta, `-- @versao` abre uma versão, `-- @preparar` cria o índice antes de medir e `-- @limpar` apaga depois. As medições do relatório foram feitas no MySQL 8.0.46, todas no mesmo computador.

## Estrutura

```text
sql/01_schema.sql     cria o banco e as 7 tabelas
carga/                filtro dos dados do INEP, conexão e carga
consultas/            as 10 consultas, cada uma com suas versões
medicao/medir.py      roda cada versão 5 vezes e guarda os tempos em resultados/
resultados/           tempos, planos de execução e amostras dos resultados
er/                   requisitos e diagrama ER
relatorio/            relatório, autoavaliação e o script que gera o PDF
apresentacao/         slides da apresentação
```

Os dados não estão no repositório. Eles vêm dos [microdados públicos do ENEM](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enem), divulgados pelo INEP.
