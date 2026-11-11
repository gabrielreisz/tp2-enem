# TP2 de Introdução a Banco de Dados

Grupo 3: Gabriel Costa Reis, Augusto Tonidandel Caramelli, Aline Rigo Ceolin e Henrique Maia Carvalho Vila Real.

Banco no MySQL com os microdados do ENEM 2023 (só Minas Gerais) e 10 consultas, cada uma escrita de 2 ou 3 jeitos para comparar o tempo.

Prazos: diagrama ER em 16/11, relatório e vídeo em 02/12.

## Pastas

```
consultas/      as 10 consultas, uma por arquivo
dados/brutos/   arquivos originais do INEP (no Drive)
dados/mg/       dados de MG já filtrados (no Drive)
er/             diagrama ER
relatorio/      relatório
resultados/     tempos das consultas
```

## Como começar

1. Instale o MySQL 8.4 e o MySQL Workbench.
2. Baixe os dados na [pasta do Drive](https://drive.google.com/drive/folders/1_2TNvieOtuMtcdd6PYUhGcDOaXT00Ats?usp=sharing). Ela tem duas pastas:
   - `mg`: os 8 CSVs já filtrados só com Minas Gerais, um por tabela. É o que vai no banco; coloque em `dados/mg/`.
   - `brutos`: os arquivos originais do INEP, com o Brasil inteiro. `MICRODADOS_ENEM_2023.csv` (1,7 GB) tem um participante por linha e `ITENS_PROVA_2023.csv` tem as questões de cada caderno. Só servem para consultar a fonte ou refazer o filtro; se baixar, coloque em `dados/brutos/`.

## Combinados

- Todo mundo usa MySQL 8.4.
- Os arquivos de dados não vão para o GitHub.
- Os tempos do relatório saem todos do mesmo computador.
