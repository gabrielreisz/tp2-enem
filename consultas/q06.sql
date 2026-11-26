-- @titulo: Nota de Matemática e cor do caderno de quem fez a prova em Belo Horizonte
-- @tipo: junção de três ou mais relações

-- @versao A: JOIN
SELECT p.Inscricao, pr.Cor, r.Nota
FROM Municipio m
JOIN Participante p ON p.MunProva = m.CodIbge
JOIN Realiza r ON r.Inscricao = p.Inscricao
JOIN Prova pr ON pr.CodProva = r.CodProva
WHERE m.Nome = 'Belo Horizonte' AND pr.Area = 'MT';

-- @versao B: subconsultas aninhadas
SELECT r.Inscricao, (SELECT pr.Cor FROM Prova pr WHERE pr.CodProva = r.CodProva) AS Cor, r.Nota
FROM Realiza r
WHERE r.CodProva IN (SELECT pr.CodProva FROM Prova pr WHERE pr.Area = 'MT')
  AND r.Inscricao IN (SELECT p.Inscricao FROM Participante p
                      WHERE p.MunProva IN (SELECT m.CodIbge FROM Municipio m
                                           WHERE m.Nome = 'Belo Horizonte'));

-- @versao C: começando por Municipio (STRAIGHT_JOIN)
SELECT STRAIGHT_JOIN p.Inscricao, pr.Cor, r.Nota
FROM Municipio m
JOIN Participante p ON p.MunProva = m.CodIbge
JOIN Realiza r ON r.Inscricao = p.Inscricao
JOIN Prova pr ON pr.CodProva = r.CodProva
WHERE m.Nome = 'Belo Horizonte' AND pr.Area = 'MT';
