-- @titulo: Nota de Matemática de quem estuda em escola pública rural e não tem computador
-- @tipo: junção de três ou mais relações

-- @versao A: LEFT JOIN com IS NULL
SELECT p.Inscricao, m.Nome, r.Nota
FROM Participante p
JOIN Municipio m ON m.CodIbge = p.MunEscola
JOIN Realiza r ON r.Inscricao = p.Inscricao
JOIN Prova pr ON pr.CodProva = r.CodProva
LEFT JOIN Bens b ON b.Inscricao = p.Inscricao AND b.Bem = 'computador'
WHERE p.DepAdmEscola IN (1, 2, 3) AND p.LocalizacaoEscola = 2
  AND pr.Area = 'MT' AND b.Inscricao IS NULL;

-- @versao B: NOT EXISTS
SELECT p.Inscricao, m.Nome, r.Nota
FROM Participante p
JOIN Municipio m ON m.CodIbge = p.MunEscola
JOIN Realiza r ON r.Inscricao = p.Inscricao
JOIN Prova pr ON pr.CodProva = r.CodProva
WHERE p.DepAdmEscola IN (1, 2, 3) AND p.LocalizacaoEscola = 2 AND pr.Area = 'MT'
  AND NOT EXISTS (SELECT 1 FROM Bens b WHERE b.Inscricao = p.Inscricao AND b.Bem = 'computador');

-- @versao C: NOT EXISTS, com índice em Participante (LocalizacaoEscola, DepAdmEscola)
-- @preparar
CREATE INDEX idx_q08 ON Participante (LocalizacaoEscola, DepAdmEscola);
-- @sql
SELECT p.Inscricao, m.Nome, r.Nota
FROM Participante p
JOIN Municipio m ON m.CodIbge = p.MunEscola
JOIN Realiza r ON r.Inscricao = p.Inscricao
JOIN Prova pr ON pr.CodProva = r.CodProva
WHERE p.DepAdmEscola IN (1, 2, 3) AND p.LocalizacaoEscola = 2 AND pr.Area = 'MT'
  AND NOT EXISTS (SELECT 1 FROM Bens b WHERE b.Inscricao = p.Inscricao AND b.Bem = 'computador');
-- @limpar
DROP INDEX idx_q08 ON Participante;
