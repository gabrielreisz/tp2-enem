# TP2 de Introdução a Banco de Dados

Grupo 3: Gabriel Costa Reis, Augusto Tonidandel Caramelli, Aline Rigo Ceolin e Henrique Maia Carvalho Vila Real.

Banco no MySQL com os microdados do ENEM 2023 (só Minas Gerais) e 10 consultas, cada uma escrita de 2 ou 3 jeitos para comparar o tempo.

Prazos: diagrama ER em 16/11, relatório e vídeo em 02/12.

## Pastas

```
consultas/      as 10 consultas, uma por arquivo
dados/brutos/   arquivos do INEP
dados/mg/       dados de MG já filtrados (baixar do Drive)
er/             diagrama ER
relatorio/      relatório
resultados/     tempos das consultas
```

## Como começar

1. Instale o MySQL 8.4 e o MySQL Workbench.
2. Baixe os 8 arquivos CSV da [pasta do Drive](https://drive.google.com/drive/folders/1_2TNvieOtuMtcdd6PYUhGcDOaXT00Ats?usp=sharing) e coloque em `dados/mg/`.

Os dados originais estão no [site do INEP](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enem) (`microdados_enem_2023.zip`), mas não precisa baixar: os arquivos do Drive já são o recorte de MG.

## Combinados

- Todo mundo usa MySQL 8.4.
- Os arquivos de dados não vão para o GitHub.
- Os tempos do relatório saem todos do mesmo computador.
