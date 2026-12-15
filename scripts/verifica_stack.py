# -*- coding: utf-8 -*-
"""Relatorio item a item do stack da AMS."""

from __future__ import annotations

import os
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))

try:
    import boto3
    import httpx
    import psycopg
except ModuleNotFoundError as erro:
    print("⚠️  nao foi possivel verificar")
    print(f"   falta a dependencia: {erro.name}")
    print("   o que fazer: instale requirements.txt")
    raise SystemExit(2)


def ambiente(nome: str, padrao: str = "") -> str:
    return os.environ.get(nome, padrao)


def imprimir(nome: str, ok: bool, detalhe: str = "", remedio: str = "") -> bool:
    print(f"{'✅' if ok else '❌'} {nome}")
    if detalhe:
        print(f"   {detalhe}")
    if not ok and remedio:
        print(f"   o que fazer: {remedio}")
    return ok


def main() -> int:
    print("Verificacao do stack AMS")
    resultados: list[bool] = []

    url = ambiente("BANCO_URL")
    try:
        if not url:
            raise RuntimeError("BANCO_URL vazia")
        with psycopg.connect(url, connect_timeout=5) as conexao:
            conexao.execute("SELECT 1")
        resultados.append(imprimir("banco responde"))
    except Exception as erro:
        resultados.append(imprimir(
            "banco responde", False, str(erro).splitlines()[0],
            "preencha POSTGRES_PASSWORD ou BANCO_URL e suba o banco",
        ))

    try:
        if not url:
            raise RuntimeError("BANCO_URL vazia")
        with psycopg.connect(url, connect_timeout=5) as conexao:
            vetor = conexao.execute(
                "SELECT extname FROM pg_extension WHERE extname = 'vector'"
            ).fetchone()
        resultados.append(imprimir(
            "extensao vector instalada", vetor is not None,
            "" if vetor else "pgvector nao esta instalado",
            "use a imagem pgvector/pgvector:0.8.6-pg16",
        ))
    except Exception as erro:
        resultados.append(imprimir(
            "extensao vector instalada", False, str(erro).splitlines()[0],
            "verifique a URL do banco e suba o servico",
        ))

    try:
        access = ambiente("OBJETOS_ACCESS_KEY")
        secret = ambiente("OBJETOS_SECRET_KEY")
        endpoint = ambiente("OBJETOS_URL")
        if not access or not secret or not endpoint:
            raise RuntimeError("configuracao de objetos vazia")
        cliente = boto3.client(
            "s3",
            endpoint_url=endpoint,
            aws_access_key_id=access,
            aws_secret_access_key=secret,
        )
        cliente.head_bucket(Bucket=ambiente("OBJETOS_BUCKET", "projeto"))
        resultados.append(imprimir("armazenamento de objetos responde"))
    except Exception as erro:
        resultados.append(imprimir(
            "armazenamento de objetos responde", False,
            str(erro).splitlines()[0],
            "copie infra/.env.example para infra/.env e preencha OBJETOS_*",
        ))

    api_url = "http://api:8000/health" if "." not in url else "http://127.0.0.1:8000/health"
    try:
        resposta = httpx.get(api_url, timeout=5)
        resposta.raise_for_status()
        resultados.append(imprimir("aplicacao responde", True, str(resposta.json())))
    except Exception as erro:
        resultados.append(imprimir(
            "aplicacao responde", False, str(erro).splitlines()[0],
            "rode o verificador dentro do container api",
        ))

    return 1 if not all(resultados) else 0


if __name__ == "__main__":
    raise SystemExit(main())
