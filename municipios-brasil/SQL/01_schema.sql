CREATE TABLE IF NOT EXISTS regiao (
    cod_regiao VARCHAR(2) PRIMARY KEY,
    nome_regiao VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS estado (
    cod_estado VARCHAR(2) PRIMARY KEY,
    sigla_estado CHAR(2) NOT NULL UNIQUE,
    nome_estado VARCHAR(100) NOT NULL,
    cod_regiao VARCHAR(2) NOT NULL,

    CONSTRAINT fk_estado_regiao FOREIGN KEY (cod_regiao) REFERENCES regiao(cod_regiao)
);

CREATE TABLE IF NOT EXISTS municipio (
    cod_municipio VARCHAR(7) PRIMARY KEY,
    nome_municipio VARCHAR(150) NOT NULL,
    cod_estado VARCHAR(2) NOT NULL,

    CONSTRAINT fk_municipio_estado FOREIGN KEY (cod_estado) REFERENCES estado(cod_estado)
);

CREATE TABLE IF NOT EXISTS indice (
    id SERIAL PRIMARY KEY,
    cod_municipio VARCHAR(7) NOT NULL,
    ano SMALLINT NOT NULL,

    idhm NUMERIC(5,4),
    idhm_educacao NUMERIC(5,4),
    idhm_longevidade NUMERIC(5,4),
    idhm_renda NUMERIC(5,4),

    CONSTRAINT fk_indice_municipio FOREIGN KEY (cod_municipio) REFERENCES municipio(cod_municipio),
    CONSTRAINT uk_indice_municipio_ano UNIQUE (cod_municipio, ano),
    CONSTRAINT ck_idhm CHECK (idhm IS NULL OR idhm BETWEEN 0 AND 1),

    CONSTRAINT ck_idhm_educacao
        CHECK (
            idhm_educacao IS NULL
            OR idhm_educacao BETWEEN 0 AND 1
        ),

    CONSTRAINT ck_idhm_longevidade
        CHECK (
            idhm_longevidade IS NULL
            OR idhm_longevidade BETWEEN 0 AND 1
        ),

    CONSTRAINT ck_idhm_renda
        CHECK (
            idhm_renda IS NULL
            OR idhm_renda BETWEEN 0 AND 1
        )
);

CREATE INDEX IF NOT EXISTS idx_municipio_estado
    ON municipio(cod_estado);

CREATE INDEX IF NOT EXISTS idx_indice_municipio
    ON indice(cod_municipio);

CREATE INDEX IF NOT EXISTS idx_indice_ano
    ON indice(ano);

CREATE INDEX IF NOT EXISTS idx_indice_idhm
    ON indice(idhm);
