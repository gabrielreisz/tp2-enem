-- @titulo: Treineiros com menos de 17 anos
-- @tipo: seleção e projeção

-- @versao A: sem índice
SELECT Inscricao, Sexo, CorRaca, TipoEscola
FROM Participante
WHERE Conclusao = 3 AND FaixaEtaria = 1;

-- @versao B: índice em (Conclusao, FaixaEtaria)
-- @preparar
CREATE INDEX idx_q01 ON Participante (Conclusao, FaixaEtaria);
-- @sql
SELECT Inscricao, Sexo, CorRaca, TipoEscola
FROM Participante
WHERE Conclusao = 3 AND FaixaEtaria = 1;
-- @limpar
DROP INDEX idx_q01 ON Participante;

-- @versao C: índice com todas as colunas da consulta
-- @preparar
CREATE INDEX idx_q01 ON Participante (Conclusao, FaixaEtaria, Sexo, CorRaca, TipoEscola);
-- @sql
SELECT Inscricao, Sexo, CorRaca, TipoEscola
FROM Participante
WHERE Conclusao = 3 AND FaixaEtaria = 1;
-- @limpar
DROP INDEX idx_q01 ON Participante;
