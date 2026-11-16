# Requisitos do banco de dados

Tema: Sistema de Análise de Desempenho no ENEM.

O banco guarda os resultados do ENEM 2023 dos participantes que fizeram a prova em Minas Gerais. Os dados vêm dos microdados públicos do INEP.

1. De cada participante guardamos o número de inscrição, que o identifica, a faixa etária, o sexo, o estado civil, a cor/raça, a situação de conclusão do ensino médio, o tipo de escola (pública ou privada), a renda mensal da família, a escolaridade do pai e da mãe e quantas pessoas moram na casa. Também guardamos a situação e a nota da redação. É treineiro quem só vai concluir o ensino médio depois de 2023. Como isso sai da situação de conclusão, Treineiro é um atributo derivado.
2. O participante informa os bens que tem em casa (carro, computador, celular, geladeira etc.), cada um com a quantidade. Como um participante pode ter vários bens, esse atributo é multivalorado.
3. De cada município guardamos o código do IBGE, que o identifica, o nome e a UF.
4. Todo participante faz a prova em exatamente um município. Um município recebe vários participantes, e há municípios no banco em que ninguém fez prova, porque aparecem só como município de escola.
5. Só quem conclui o ensino médio em 2023 tem o município da escola onde estuda, no máximo um. Dessa ligação guardamos a dependência administrativa da escola (federal, estadual, municipal ou privada) e a localização (urbana ou rural). Um município pode ter vários participantes estudando nele ou nenhum.
6. Cada prova é um caderno de uma área (Ciências da Natureza, Ciências Humanas, Linguagens ou Matemática). Guardamos o código, que a identifica, a área e a cor do caderno.
7. Um participante realiza de zero a quatro provas, uma por área, e cada prova é realizada por vários participantes. Para cada prova realizada guardamos a nota. Quem faltou nos dois dias não realizou nenhuma prova. Só entram no banco as provas que alguém realizou.
8. De cada item (questão) guardamos o código, que o identifica, a habilidade cobrada, o gabarito, os três parâmetros da TRI (discriminação, dificuldade e acerto ao acaso) e se foi anulado. A área do item é a mesma das provas em que ele aparece, por isso fica só na prova.
9. Uma prova contém vários itens e o mesmo item aparece em várias provas, porque os cadernos de cores diferentes têm as mesmas questões em outra ordem. Guardamos a posição do item em cada prova. Toda prova tem itens e todo item está em pelo menos uma prova.

## Cardinalidade e participação

- FAZ_PROVA_EM (1:N): cada participante faz prova em um município e um município tem vários participantes. A participação do participante é total e a do município é parcial.
- ESTUDA_EM (1:N), com os atributos DepAdmEscola e LocalizaçãoEscola: cada participante estuda em no máximo um município e um município tem vários participantes. A participação é parcial dos dois lados.
- REALIZA (M:N), com o atributo Nota: a participação do participante é parcial e a da prova é total.
- CONTÉM (M:N), com o atributo Posição: a participação é total dos dois lados.

No diagrama, a linha dupla indica participação total, o atributo sublinhado é a chave, a elipse dupla é o atributo multivalorado (Bens, composto por Bem e Quantidade) e a elipse tracejada é o atributo derivado (Treineiro).
