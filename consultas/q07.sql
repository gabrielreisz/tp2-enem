-- @titulo: Questões mais difíceis dos cadernos azuis de Matemática
-- @tipo: junção de três ou mais relações

-- @versao A: JOIN
SELECT c.CodProva, c.Posicao, i.CodItem, i.Habilidade, i.ParamB
FROM Prova pr
JOIN Contem c ON c.CodProva = pr.CodProva
JOIN Item i ON i.CodItem = c.CodItem
WHERE pr.Area = 'MT' AND pr.Cor = 'AZUL' AND i.ParamB > 2.5
ORDER BY i.ParamB DESC, c.CodProva;

-- @versao B: subconsultas com IN
SELECT c.CodProva, c.Posicao, c.CodItem,
       (SELECT i.Habilidade FROM Item i WHERE i.CodItem = c.CodItem) AS Habilidade,
       (SELECT i.ParamB FROM Item i WHERE i.CodItem = c.CodItem) AS ParamB
FROM Contem c
WHERE c.CodProva IN (SELECT pr.CodProva FROM Prova pr WHERE pr.Area = 'MT' AND pr.Cor = 'AZUL')
  AND c.CodItem IN (SELECT i.CodItem FROM Item i WHERE i.ParamB > 2.5)
ORDER BY ParamB DESC, c.CodProva;
