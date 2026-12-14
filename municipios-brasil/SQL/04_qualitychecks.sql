-- 1) qtd de registros por tabela
SELECT 'Regiões' AS tabela, COUNT(*) AS total FROM regiao
UNION ALL

SELECT 'Estados', COUNT(*) FROM estado
UNION ALL

SELECT 'Municípios', COUNT(*) FROM municipio
UNION ALL

SELECT 'Indicadores', COUNT(*) FROM indice;

-- 2) municípios sem indicadores
SELECT m.cod_municipio, m.nome_municipio, e.sigla_estado
FROM municipio m

INNER JOIN estado e ON m.cod_estado = e.cod_estado
LEFT JOIN indice i ON m.cod_municipio = i.cod_municipio

WHERE i.cod_municipio IS NULL
ORDER BY m.nome_municipio;

-- 3) municípios com + de 1 registro no mesmo ano
SELECT cod_municipio, ano, COUNT(*) AS quantidade
FROM indice
GROUP BY cod_municipio, ano
HAVING COUNT(*) > 1;

-- 4) indicadores ausentes
SELECT
    COUNT(*) FILTER (WHERE idhm IS NULL) AS idhm_ausente,
    COUNT(*) FILTER (WHERE idhm_educacao IS NULL) AS educacao_ausente,
    COUNT(*) FILTER (WHERE idhm_longevidade IS NULL) AS longevidade_ausente,
    COUNT(*) FILTER (WHERE idhm_renda IS NULL) AS renda_ausente
FROM indice;

-- 5) municípios sem estado cadastrado (a foreign key impede esse problema)
SELECT m.cod_municipio, m.nome_municipio, m.cod_estado
FROM municipio m

LEFT JOIN estado e ON m.cod_estado = e.cod_estado
WHERE e.cod_estado IS NULL;

-- 6) estados sem região cadastrada
SELECT e.cod_estado, e.nome_estado, e.cod_regiao
FROM estado e

LEFT JOIN regiao r ON e.cod_regiao = r.cod_regiao
WHERE r.cod_regiao IS NULL;

-- 7) verificação de códigos municipais
SELECT cod_municipio, nome_municipio
FROM municipio
WHERE cod_municipio !~ '^[0-9]{7}$';

-- 8) distribuição dos indicadores por ano
SELECT
    ano,
    COUNT(*) AS total_registros,
    COUNT(idhm) AS registros_com_idhm,
    ROUND(AVG(idhm), 4) AS media_idhm
FROM indice
GROUP BY ano
ORDER BY ano;
