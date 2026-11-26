# Autoavaliação

Divisão das tarefas:

- **Aline Rigo Ceolin:** levantamento dos requisitos, diagrama ER e decisões de modelagem (escola, redação, Bens e Treineiro). No vídeo, apresentou a abertura e a modelagem conceitual.
- **Augusto Tonidandel Caramelli:** mapeamento para o esquema relacional, script de criação das tabelas, scripts de carga e conferência das restrições de totalidade. No vídeo, apresentou o esquema, a carga e a medição.
- **Gabriel Costa Reis:** consultas 1 a 8 e suas versões, script de medição e leitura dos planos de execução com EXPLAIN ANALYZE. No vídeo, apresentou essas consultas.
- **Henrique Maia Carvalho Vila Real:** consultas 9 e 10, comparação dos ganhos, conclusões e montagem do relatório. No vídeo, apresentou o fechamento e a parte de privacidade.

Todos revisaram o relatório e participaram da gravação.

O trabalho ajudou a ligar as partes da disciplina: os requisitos viraram o diagrama ER, o diagrama virou tabelas e só então escrevemos as consultas. Usar dados reais também ajudou, porque com mais de um milhão de notas a diferença entre ter e não ter um índice aparece no tempo, o que não acontece nos exercícios pequenos da aula. Aprendemos a ler o EXPLAIN ANALYZE para entender por que uma versão é mais rápida que a outra.

A maior dificuldade foi adaptar o modelo aos dados. O INEP não divulga o código da escola, então a escola não pôde ser uma entidade e seus dados ficaram no relacionamento ESTUDA_EM. A redação começou como entidade fraca e virou atributo do participante, porque não tinha chave própria. Também só descobrimos na carga que a posição da questão vai até 180 e que uma questão vinha com duas habilidades diferentes nos arquivos do INEP. Outra dificuldade foi medir os tempos: com a configuração padrão do MySQL os resultados variavam muito de uma execução para outra, e tivemos que aumentar a memória do servidor para conseguir comparar as versões.
