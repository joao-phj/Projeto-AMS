# Infraestrutura da AMS

Este stack implementa o perfil completo da AO1: banco Postgres com pgvector,
armazenamento MinIO, Ollama, n8n, Phoenix e API FastAPI da AMS.

## Variaveis

```bash
cp infra/.env.example infra/.env
```

Preencha `POSTGRES_PASSWORD`, escolha credenciais alfanumericas para
`OBJETOS_ACCESS_KEY` e `OBJETOS_SECRET_KEY`, e escolha `MODELO_ORIGEM`
(`local` ou `api`). Nunca envie `infra/.env`.

Perfil completo:

```env
POSTGRES_PASSWORD=senha
OBJETOS_ACCESS_KEY=amsobjetos
OBJETOS_SECRET_KEY=chaveobjetos
MODELO_ORIGEM=local
N8N_ENCRYPTION_KEY=chave-longa-inventada
RASTROS_DESTINO=local
```

Se a porta 5432 estiver ocupada, adicione `PORTA_BANCO=5433`.

## Subir e derrubar

```bash
docker compose -f infra/docker-compose.yml up --wait --build
docker compose -f infra/docker-compose.yml exec api python scripts/verifica_stack.py
curl http://localhost:8000/health
curl http://localhost:8000/docs
docker compose -f infra/docker-compose.yml down
docker compose -f infra/docker-compose.yml down -v
```

O endpoint `/health` informa o estado da API, banco, objetos e rastros.
`down` preserva os volumes; `down -v` apaga os dados.

## O que garante cada healthcheck

- Banco: o container aceitou conexoes e o banco `projeto` esta pronto. Nao
  garante que a tabela ou o indice vetorial existem.
- Objetos: o MinIO responde a prova HTTP de vida. Nao garante que o bucket
  de nome escolhido ja foi criado.
- Modelo: o processo Ollama esta respondendo; a ausencia do modelo fica
  neutra na verificacao.
- n8n: a interface esta pronta. Nao garante que um fluxo externo executa.
- Phoenix: o coletor esta pronto na porta 6006. Nao valida uma chave Langfuse.
- API: o processo aceita conexoes. `/health` confirma banco e objetos.

## Busca por similaridade

Os 50 trechos da AMS em `D4/AO1/vetores/ams-trechos.csv` sao carregados pela
mesma ferramenta do laboratorio 03:

```bash
python D4/AO1/rodar-sql.py D4/AO1/vetores/carregar-ams.sql
python D4/AO1/rodar-sql.py D4/AO1/vetores/indexar-buscar-ams.sql
```

Na raiz do projeto, `BANCO_URL` pode apontar para
`postgresql://postgres:<senha>@localhost:5432/projeto`.
