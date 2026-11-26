-- @titulo: Os 10 municípios com maior média nas provas objetivas (mínimo de 500 participantes)
-- @tipo: agregação sobre junção

-- @versao A: JOIN com GROUP BY e HAVING
SELECT m.Nome, COUNT(DISTINCT p.Inscricao) AS Participantes, ROUND(AVG(r.Nota), 1) AS Media
FROM Municipio m
JOIN Participante p ON p.MunProva = m.CodIbge
JOIN Realiza r ON r.Inscricao = p.Inscricao
GROUP BY m.CodIbge, m.Nome
HAVING COUNT(DISTINCT p.Inscricao) >= 500
ORDER BY AVG(r.Nota) DESC, m.Nome
LIMIT 10;

-- @versao B: agrega por participante na subconsulta e depois por município
SELECT m.Nome, COUNT(*) AS Participantes, ROUND(SUM(t.Soma) / SUM(t.Qtd), 1) AS Media
FROM (SELECT r.Inscricao, SUM(r.Nota) AS Soma, COUNT(*) AS Qtd
      FROM Realiza r
      GROUP BY r.Inscricao) AS t
JOIN Participante p ON p.Inscricao = t.Inscricao
JOIN Municipio m ON m.CodIbge = p.MunProva
GROUP BY m.CodIbge, m.Nome
HAVING COUNT(*) >= 500
ORDER BY SUM(t.Soma) / SUM(t.Qtd) DESC, m.Nome
LIMIT 10;
