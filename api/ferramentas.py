# -*- coding: utf-8 -*-
"""Roteador vazio reservado para a disciplina seguinte."""

from fastapi import APIRouter

roteador = APIRouter(prefix="/tools", tags=["ferramentas"])
