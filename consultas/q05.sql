-- @titulo: Participantes de escola pública com 3 ou mais computadores em casa
-- @tipo: junção de duas relações

-- @versao A: JOIN
SELECT p.Inscricao, p.Renda, b.Quantidade
FROM Participante p
JOIN Bens b ON b.Inscricao = p.Inscricao
WHERE p.TipoEscola = 2 AND b.Bem = 'computador' AND b.Quantidade >= 3;

-- @versao B: sem o operador JOIN
SELECT p.Inscricao, p.Renda, b.Quantidade
FROM Participante p, Bens b
WHERE b.Inscricao = p.Inscricao
  AND p.TipoEscola = 2 AND b.Bem = 'computador' AND b.Quantidade >= 3;

-- @versao C: JOIN, com índice em Bens (Bem, Quantidade)
-- @preparar
CREATE INDEX idx_q05 ON Bens (Bem, Quantidade);
-- @sql
SELECT p.Inscricao, p.Renda, b.Quantidade
FROM Participante p
JOIN Bens b ON b.Inscricao = p.Inscricao
WHERE p.TipoEscola = 2 AND b.Bem = 'computador' AND b.Quantidade >= 3;
-- @limpar
DROP INDEX idx_q05 ON Bens;
