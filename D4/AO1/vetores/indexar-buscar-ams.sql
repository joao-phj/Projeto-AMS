CREATE INDEX IF NOT EXISTS documentos_vetor_hnsw
    ON documentos USING hnsw (vetor vector_cosine_ops);

SELECT caminho,
       trecho,
       vetor <=> (SELECT vetor FROM documentos WHERE caminho = 'brutos/oms-001.txt') AS distancia
FROM documentos
ORDER BY distancia
LIMIT 5;

SELECT caminho,
       trecho,
       vetor <=> (SELECT vetor FROM documentos WHERE caminho = 'brutos/oms-001.txt') AS distancia
FROM documentos
WHERE criado_em >= '2026-01-01'
ORDER BY distancia
LIMIT 5;
