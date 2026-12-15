"""API local do AMS — janela de exploração do E4-B4 (FastAPI).

Transforma o cliente do modelo em serviço: Pydantic na entrada e na saída, /docs
automático, TestClient nos testes. Prepara o deploy da D4.

Rodar:
    uvicorn ams.api:app --reload
"""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from contextlib import asynccontextmanager
import os

import psycopg
import httpx
import boto3

from ams.config import carregar_config
from ams.objetos import bucket, garantir_estrutura
from ams.llm import ErroLlm, avaliar_risco
from ams.modelos import AvaliacaoRisco, OrdemServico

CONFIG = carregar_config()


def _preparar_banco() -> None:
    url = os.environ.get("BANCO_URL", "")
    if not url:
        raise RuntimeError("BANCO_URL vazia")
    with psycopg.connect(url, autocommit=True) as conexao:
        conexao.execute("CREATE EXTENSION IF NOT EXISTS vector")
        conexao.execute(
            """
            CREATE TABLE IF NOT EXISTS documentos (
                id bigserial PRIMARY KEY,
                caminho text NOT NULL,
                trecho text NOT NULL,
                criado_em timestamptz DEFAULT now(),
                vetor vector(384)
            )
            """
        )


@asynccontextmanager
async def _vida(app: FastAPI):
    falhas: list[str] = []
    for nome, preparar in (
        ("banco", _preparar_banco),
        ("objetos", garantir_estrutura),
    ):
        try:
            preparar()
        except Exception as erro:
            falhas.append(f"{nome}: {type(erro).__name__}: {erro}")
    app.state.preparacao_falhas = falhas
    yield


app = FastAPI(
    title="AMS — Assistente de Manutenção Segura",
    description="Avalia risco de falha e normas aplicáveis de uma ordem de serviço (D1).",
    version="0.1.0",
    lifespan=_vida,
)


@app.get("/saude")
def saude() -> dict[str, str]:
    """Endpoint de verificação: a API está de pé e em que modo está."""
    return {"status": "ok", "modo": "offline" if CONFIG.modo_offline else "online"}


@app.get("/health")
def health() -> dict:
    """Sonda as dependencias usadas pelo stack completo."""
    estado = {"api": "ok"}
    url = os.environ.get("BANCO_URL", "")
    if url:
        try:
            with psycopg.connect(url, connect_timeout=3) as conexao:
                conexao.execute("SELECT 1")
            estado["banco"] = "ok"
        except Exception as erro:
            estado["banco"] = f"falhou: {type(erro).__name__}"
    else:
        estado["banco"] = "falhou: BANCO_URL vazia"

    try:
        cliente = boto3.client(
            "s3",
            endpoint_url=os.environ.get("OBJETOS_URL", ""),
            aws_access_key_id=os.environ.get("OBJETOS_ACCESS_KEY", ""),
            aws_secret_access_key=os.environ.get("OBJETOS_SECRET_KEY", ""),
        )
        cliente.head_bucket(Bucket=bucket())
        estado["objetos"] = "ok"
    except Exception as erro:
        estado["objetos"] = f"falhou: {type(erro).__name__}"

    estado["automacao"] = "configurado" if os.environ.get("AUTOMACAO_URL", "").strip() else "fluxo em Python"
    destino = os.environ.get("RASTROS_DESTINO", "")
    if destino == "local":
        try:
            resposta = httpx.get(os.environ.get("RASTROS_URL", ""), timeout=3)
            resposta.raise_for_status()
            estado["rastros"] = "ok"
        except Exception as erro:
            estado["rastros"] = f"falhou: {type(erro).__name__}"
    elif destino == "hospedado":
        estado["rastros"] = "hospedado"
    else:
        estado["rastros"] = "nenhuma rota configurada"

    falhas = getattr(app.state, "preparacao_falhas", [])
    estado["preparacao"] = "ok" if not falhas else "; ".join(falhas)
    return estado


@app.post("/avaliar", response_model=AvaliacaoRisco)
def avaliar(ordem: OrdemServico) -> AvaliacaoRisco:
    """Recebe uma ordem de serviço e devolve o parecer validado.

    Falhas da camada de modelo (cota, esquema, rede) viram 503: o problema
    é do fornecedor, não do cliente que chamou — e a resposta diz o que
    fazer, no mesmo padrão do resto do curso.
    """
    try:
        return avaliar_risco(ordem, CONFIG)
    except ErroLlm as erro:
        raise HTTPException(
            status_code=503,
            detail=f"camada de modelo indisponível: {erro}",
        ) from erro
