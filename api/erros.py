# api/erros.py
from fastapi import HTTPException

def proibido(mensagem="Você não tem permissão para realizar esta ação."):
    return HTTPException(status_code=403, detail=mensagem)

def nao_encontrado(mensagem="Registro não encontrado."):
    return HTTPException(status_code=404, detail=mensagem)

def recusado(mensagem="Não foi possível realizar esta ação."):
    return HTTPException(status_code=422, detail=mensagem)