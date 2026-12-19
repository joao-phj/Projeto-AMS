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
