# -*- coding: utf-8 -*-
"""Aplicacao FastAPI da linha de base."""

from __future__ import annotations

import os

import uvicorn

import psycopg
from fastapi import FastAPI
from pydantic import BaseModel, Field

from .adaptador_baseline import decidir
from .ferramentas import roteador

app = FastAPI(title="API do projeto")
app.include_router(roteador)


class Caso(BaseModel):
    texto: str = Field(max_length=10_000)
    prioridade: int = 3


class Decisao(BaseModel):
    decisao: str
    fonte: str


_conexao = None


def conexao():
    """Cria uma conexao preguiçosa com o banco pelo nome do serviço."""
    global _conexao
    if _conexao is None or getattr(_conexao, "closed", False):
        _conexao = psycopg.connect(
            os.environ["BANCO_URL"],
            connect_timeout=3,
        )
    return _conexao


@app.get("/health")
def saude() -> dict:
    """Verifica a API e o banco sem propagar excecoes."""
    global _conexao
    estado = {"api": "ok"}
    try:
        conexao().execute("SELECT 1")
        estado["banco"] = "ok"
    except Exception:
        estado["banco"] = "falhou"
        if _conexao is not None:
            try:
                _conexao.close()
            except Exception:
                pass
        _conexao = None
    pronto = all(valor == "ok" for valor in estado.values())
    return {"pronto": pronto, "detalhe": estado}


@app.post("/decidir")
def rota_decidir(caso: Caso) -> Decisao:
    resultado = decidir(caso.texto, caso.prioridade)
    return Decisao(**resultado)

if __name__ == "__main__":
    uvicorn.run(
        "api.principal:app",
        # 0.0.0.0 — o endereço que aceita conexão de QUALQUER origem. É o
        # mesmo erro do primeiro sábado, agora com consequência pública: o
        # serviço vive dentro de um container (ou do ambiente do provedor) e
        # quem chama está fora dele. Um servidor preso a 127.0.0.1 escuta só
        # a interface local DO PRÓPRIO container: de fora, a conexão é
        # recusada — e o serviço "parece no ar" nos registros, o que torna o
        # sintoma cruel de depurar de longe.
        host="0.0.0.0",              # não 127.0.0.1
        # A porta vem de uma variável COM VALOR DE RESERVA, porque cada
        # provedor escolhe a sua e informa por variável de ambiente
        # (Render informa PORT, por exemplo). Porta fixada no código publica
        # um serviço que sobe, responde ao próprio processo e é inalcançável.
        # A reserva vem de um `or`, e NÃO de um segundo argumento do `get`:
        # provedor que define PORT vazia entrega cadeia vazia, o segundo
        # argumento nunca é alcançado, e `int("")` mata o processo na partida.
        # Cadeia vazia conta como ausente — a regra do `exemplo.config`.
        port=int(os.environ.get("PORT") or 8000),
    )