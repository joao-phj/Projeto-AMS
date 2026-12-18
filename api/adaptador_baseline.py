# -*- coding: utf-8 -*-
"""Adaptador da linha de base para a rota HTTP."""

from __future__ import annotations


def decidir(texto: str, prioridade: int = 3) -> dict:
    """Recebe o caso do dominio e devolve a decisao da linha de base."""
    if prioridade <= 2:
        decisao = "atender agora"
    elif prioridade == 3:
        decisao = "agendar na janela da semana"
    else:
        decisao = "aguardar próxima janela"
    return {"decisao": decisao, "fonte": "baseline (regra por prioridade)"}
