-- 1) consulta indicadores
SELECT * FROM vw_indicadores_municipais
ORDER BY nome_regiao, nome_estado, nome_municipio;

-- 2) média idhm por estado 
SELECT sigla_estado, nome_estado,
    ROUND(AVG(idhm), 4) AS media_idhm,
    COUNT(idhm) AS municipios_com_indicador
FROM vw_indicadores_municipais WHERE ano = 2010
GROUP BY sigla_estado, nome_estado
ORDER BY media_idhm DESC;

-- 3) média idhm por região
SELECT nome_regiao,
    ROUND(AVG(idhm), 4) AS media_idhm,
    COUNT(idhm) AS municipios_com_indicador

FROM vw_indicadores_municipais WHERE ano = 2010
GROUP BY nome_regiao
ORDER BY media_idhm DESC;

-- 4) municípios com maior idhm
SELECT
    nome_municipio,
    sigla_estado,
    nome_estado,
    idhm
FROM vw_indicadores_municipais WHERE ano = 2010 AND idhm IS NOT NULL
ORDER BY idhm DESC
LIMIT 10;

-- 5) municípios com menor idhm
SELECT
    nome_municipio,
    sigla_estado,
    nome_estado,
    idhm
FROM vw_indicadores_municipais WHERE ano = 2010 AND idhm IS NOT NULL
ORDER BY idhm ASC
LIMIT 10;

-- 6) comparação idhm por região
SELECT
    nome_regiao,
    ROUND(AVG(idhm), 4) AS media_idhm,
    ROUND(AVG(idhm_educacao), 4) AS media_educacao,
    ROUND(AVG(idhm_longevidade), 4) AS media_longevidade,
    ROUND(AVG(idhm_renda), 4) AS media_renda
FROM vw_indicadores_municipais WHERE ano = 2010
GROUP BY nome_regiao
ORDER BY media_idhm DESC;

-- 7) classificação por idhm
SELECT
    CASE
        WHEN idhm < 0.500 THEN 'Muito baixo'
        WHEN idhm < 0.600 THEN 'Baixo'
        WHEN idhm < 0.700 THEN 'Médio'
        WHEN idhm < 0.800 THEN 'Alto'
        ELSE 'Muito alto'
    END AS faixa_idhm,
    COUNT(*) AS quantidade_municipios
FROM vw_indicadores_municipais WHERE ano = 2010 AND idhm IS NOT NULL
GROUP BY faixa_idhm
ORDER BY MIN(idhm);

-- 8) exemplo de evolução do idhm
SELECT
    nome_municipio,
    sigla_estado,
    ano,
    idhm
FROM vw_indicadores_municipais WHERE cod_municipio = '2927408' AND idhm IS NOT NULL
ORDER BY ano;

-- 9) ranking de municípios por estado
SELECT
    nome_municipio,
    sigla_estado,
    ano,
    idhm,

    RANK() OVER (PARTITION BY sigla_estado, ano ORDER BY idhm DESC) 
      AS ranking_estadual

FROM vw_indicadores_municipais WHERE ano = 2010 AND idhm IS NOT NULL
ORDER BY sigla_estado, ranking_estadual;
