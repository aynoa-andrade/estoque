# api/deps.py

from typing import Annotated
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from usuarios import repositorio

seguranca = HTTPBearer()

def obter_usuario(
    credenciais: HTTPAuthorizationCredentials = Depends(seguranca)
):
    token = credenciais.credentials
    usuario = repositorio.controle_acesso().usuario_logado(token)

    if usuario is None:
        raise HTTPException(
            status_code=401,
            detail="Token inválido ou sessão encerrada."
        )
    return usuario
UsuarioAtual = Annotated[object, Depends(obter_usuario)]