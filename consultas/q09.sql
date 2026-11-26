-- @titulo: Média de Matemática por faixa de renda, escola pública e privada
-- @tipo: agregação sobre junção

-- @versao A: JOIN com GROUP BY
SELECT p.Renda, p.TipoEscola, COUNT(*) AS Participantes, ROUND(AVG(r.Nota), 1) AS MediaMT
FROM Participante p
JOIN Realiza r ON r.Inscricao = p.Inscricao
JOIN Prova pr ON pr.CodProva = r.CodProva
WHERE pr.Area = 'MT' AND p.TipoEscola IN (2, 3)
GROUP BY p.Renda, p.TipoEscola
ORDER BY p.Renda, p.TipoEscola;

-- @versao B: subconsulta no FROM que filtra as notas de Matemática antes da junção
SELECT p.Renda, p.TipoEscola, COUNT(*) AS Participantes, ROUND(AVG(mt.Nota), 1) AS MediaMT
FROM (SELECT r.Inscricao, r.Nota
      FROM Realiza r
      WHERE r.CodProva IN (SELECT CodProva FROM Prova WHERE Area = 'MT')) AS mt
JOIN Participante p ON p.Inscricao = mt.Inscricao
WHERE p.TipoEscola IN (2, 3)
GROUP BY p.Renda, p.TipoEscola
ORDER BY p.Renda, p.TipoEscola;

-- @versao C: JOIN com GROUP BY, com índice em Participante (TipoEscola, Renda)
-- @preparar
CREATE INDEX idx_q09 ON Participante (TipoEscola, Renda);
-- @sql
SELECT p.Renda, p.TipoEscola, COUNT(*) AS Participantes, ROUND(AVG(r.Nota), 1) AS MediaMT
FROM Participante p
JOIN Realiza r ON r.Inscricao = p.Inscricao
JOIN Prova pr ON pr.CodProva = r.CodProva
WHERE pr.Area = 'MT' AND p.TipoEscola IN (2, 3)
GROUP BY p.Renda, p.TipoEscola
ORDER BY p.Renda, p.TipoEscola;
-- @limpar
DROP INDEX idx_q09 ON Participante;
