-- @titulo: Participantes com nota 800 ou mais em alguma prova
-- @tipo: junção de duas relações

-- @versao A: JOIN, sem índice em Nota
SELECT p.Inscricao, p.Sexo, p.TipoEscola, r.CodProva, r.Nota
FROM Participante p
JOIN Realiza r ON r.Inscricao = p.Inscricao
WHERE r.Nota >= 800;

-- @versao B: JOIN, com índice em Nota
-- @preparar
CREATE INDEX idx_q04 ON Realiza (Nota);
-- @sql
SELECT p.Inscricao, p.Sexo, p.TipoEscola, r.CodProva, r.Nota
FROM Participante p
JOIN Realiza r ON r.Inscricao = p.Inscricao
WHERE r.Nota >= 800;
-- @limpar
DROP INDEX idx_q04 ON Realiza;

-- @versao C: ordem invertida no FROM (STRAIGHT_JOIN), sem índice
SELECT STRAIGHT_JOIN p.Inscricao, p.Sexo, p.TipoEscola, r.CodProva, r.Nota
FROM Participante p
JOIN Realiza r ON r.Inscricao = p.Inscricao
WHERE r.Nota >= 800;
