CREATE OR REPLACE VIEW vw_municipios AS
SELECT
    m.cod_municipio,
    m.nome_municipio,
    e.cod_estado,
    e.sigla_estado,
    e.nome_estado,
    r.cod_regiao,
    r.nome_regiao
FROM municipio m

INNER JOIN estado e ON m.cod_estado = e.cod_estado
INNER JOIN regiao r ON e.cod_regiao = r.cod_regiao;

CREATE OR REPLACE VIEW vw_indicadores_municipais AS
SELECT
    m.cod_municipio,
    m.nome_municipio,
    e.sigla_estado,
    e.nome_estado,
    r.nome_regiao,
    i.ano,
    i.idhm,
    i.idhm_educacao,
    i.idhm_longevidade,
    i.idhm_renda

FROM municipio m

INNER JOIN estado e ON m.cod_estado = e.cod_estado
INNER JOIN regiao r ON e.cod_regiao = r.cod_regiao
LEFT JOIN indice i ON m.cod_municipio = i.cod_municipio; -- left join para manter cidades mesmo que não hajam índices cadastrados
