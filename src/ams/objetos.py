# -*- coding: utf-8 -*-
"""Acesso a armazenamento compativel com S3."""

from __future__ import annotations

import os

import boto3


PREFIXOS = ("brutos", "processados", "indices", "modelos", "avaliacao")


def ambiente(nome: str, padrao: str = "") -> str:
    return os.environ.get(nome, padrao)


def bucket() -> str:
    return ambiente("OBJETOS_BUCKET", "projeto")


def cliente():
    return boto3.client(
        "s3",
        endpoint_url=ambiente("OBJETOS_URL"),
        aws_access_key_id=ambiente("OBJETOS_ACCESS_KEY"),
        aws_secret_access_key=ambiente("OBJETOS_SECRET_KEY"),
    )


def garantir_estrutura(cli=None) -> list[str]:
    cli = cli or cliente()
    nome = bucket()
    existentes = {item["Name"] for item in cli.list_buckets().get("Buckets", [])}
    if nome not in existentes:
        cli.create_bucket(Bucket=nome)

    criados: list[str] = []
    for prefixo in PREFIXOS:
        chave = f"{prefixo}/LEIA-ME.txt"
        resposta = cli.list_objects_v2(Bucket=nome, Prefix=chave)
        if resposta.get("KeyCount", 0) == 0:
            texto = f"Prefixo {prefixo} criado na subida do stack AMS.\n"
            cli.put_object(Bucket=nome, Key=chave, Body=texto)
            criados.append(prefixo)
    return criados
