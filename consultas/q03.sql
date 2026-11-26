-- @titulo: Participantes que fizeram a prova em Belo Horizonte
-- @tipo: junção de duas relações

-- @versao A: JOIN
SELECT p.Inscricao, p.Sexo, p.TipoEscola
FROM Municipio m
JOIN Participante p ON p.MunProva = m.CodIbge
WHERE m.Nome = 'Belo Horizonte';

-- @versao B: subconsulta com IN
SELECT p.Inscricao, p.Sexo, p.TipoEscola
FROM Participante p
WHERE p.MunProva IN (SELECT m.CodIbge FROM Municipio m WHERE m.Nome = 'Belo Horizonte');

-- @versao C: ordem invertida no FROM (STRAIGHT_JOIN)
SELECT STRAIGHT_JOIN p.Inscricao, p.Sexo, p.TipoEscola
FROM Participante p
JOIN Municipio m ON p.MunProva = m.CodIbge
WHERE m.Nome = 'Belo Horizonte';
