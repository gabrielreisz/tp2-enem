# TP2 de Introdução a Banco de Dados

Grupo 3: Gabriel Costa Reis, Augusto Tonidandel Caramelli, Aline Rigo Ceolin e Henrique Maia Carvalho Vila Real.

Banco no MySQL com os microdados do ENEM 2023 (só Minas Gerais) e 10 consultas, cada uma escrita de 2 ou 3 jeitos para comparar o tempo.

Prazos: diagrama ER em 16/11, relatório e vídeo em 02/12.

## Arquivos

```
sql/01_schema.sql     cria o banco e as 7 tabelas
carga/preparar.py     gera os CSVs de MG a partir dos arquivos do INEP
carga/carregar.py     cria o banco e carrega os CSVs
carga/conexao.py      conexão com o MySQL
consultas/            as 10 consultas, cada uma com suas versões
medicao/medir.py      roda cada versão 5 vezes e guarda os tempos em resultados/
er/                   requisitos e diagrama ER
relatorio/            relatório final, autoavaliação e o script que gera o PDF
apresentacao/         slides do vídeo em PDF
dados/brutos/         arquivos originais do INEP (no Drive)
dados/mg/             dados de MG já filtrados (no Drive)
resultados/           tempos, planos de execução e amostras dos resultados
```

## Como rodar

1. Instale o MySQL 8, o MySQL Workbench e o Python 3.
2. Instale as bibliotecas: `pip install -r requirements.txt`
3. Baixe os dados na [pasta do Drive](https://drive.google.com/drive/folders/1_2TNvieOtuMtcdd6PYUhGcDOaXT00Ats?usp=sharing). Ela tem duas pastas:
   - `mg`: os 7 CSVs já filtrados só com Minas Gerais, um por tabela. Coloque em `dados/mg/`.
   - `brutos`: os arquivos originais do INEP, com o Brasil inteiro. Só servem para refazer o filtro com `python carga/preparar.py`; se baixar, coloque em `dados/brutos/`.
4. Crie e carregue o banco: `python carga/carregar.py`
5. Meça as consultas: `python medicao/medir.py` (ou `python medicao/medir.py q04` para uma só)
6. Gere o relatório: `python relatorio/gerar_relatorio.py` (lê os tempos de `resultados/` e cria `relatorio/TP2_Relatorio_Grupo3.pdf`)

## Vídeo

Os slides estão em `apresentacao/TP2_Apresentacao.pdf`. Entrega até 02/12, no Wiki do Moodle, com no máximo 20 minutos.

Os scripts usam o usuário root sem senha. Se o seu MySQL tem senha, rode antes `export MYSQL_PASSWORD=suasenha` (no Windows, `set MYSQL_PASSWORD=suasenha`).

Nos arquivos de consulta, `-- @versao` abre uma versão, `-- @preparar` cria o índice antes de medir e `-- @limpar` apaga depois.

## Combinados

- Todo mundo usa MySQL 8.0 (as medições do relatório foram feitas no 8.0.46).
- Os arquivos de dados não vão para o GitHub.
- Os tempos do relatório saem todos do mesmo computador.
