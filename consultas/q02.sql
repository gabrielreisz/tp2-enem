-- @titulo: Provas com nota zero ou nota a partir de 900
-- @tipo: seleção e projeção

-- @versao A: OR, sem índice
SELECT Inscricao, CodProva, Nota
FROM Realiza
WHERE Nota = 0 OR Nota >= 900;

-- @versao B: OR, com índice em Nota
-- @preparar
CREATE INDEX idx_q02 ON Realiza (Nota);
-- @sql
SELECT Inscricao, CodProva, Nota
FROM Realiza
WHERE Nota = 0 OR Nota >= 900;
-- @limpar
DROP INDEX idx_q02 ON Realiza;

-- @versao C: UNION ALL, com índice em Nota
-- @preparar
CREATE INDEX idx_q02 ON Realiza (Nota);
-- @sql
SELECT Inscricao, CodProva, Nota FROM Realiza WHERE Nota = 0
UNION ALL
SELECT Inscricao, CodProva, Nota FROM Realiza WHERE Nota >= 900;
-- @limpar
DROP INDEX idx_q02 ON Realiza;
