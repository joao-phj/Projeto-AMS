CREATE TEMP TABLE ams_trechos (
    id integer PRIMARY KEY,
    caminho text,
    trecho text,
    criado_em date
);

CREATE TEMP TABLE ams_vetores (
    id integer PRIMARY KEY,
    vetor text
);

\copy ams_trechos FROM 'ams-trechos.csv' WITH (FORMAT csv, HEADER true)
\copy ams_vetores FROM 'ams-vetores.csv' WITH (FORMAT csv, HEADER true)

DELETE FROM documentos WHERE caminho IN (SELECT caminho FROM ams_trechos);

INSERT INTO documentos (caminho, trecho, criado_em, vetor)
SELECT t.caminho, t.trecho, t.criado_em::timestamptz, v.vetor::vector
FROM ams_trechos t
JOIN ams_vetores v USING (id);

SELECT count(*) AS documentos_carregados FROM documentos;
