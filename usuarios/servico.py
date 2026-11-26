# usuarios/servico.py

from fastapi import HTTPException
from usuarios import repositorio as repo

def entrar(matricula, senha):
    token = repo.controle_acesso().entrar(matricula, senha)

    if token is None:
        raise HTTPException(
            status_code=401,
            detail="Matrícula ou senha inválida."
        )
    return {"token": token}

def usuario_atual(quem):
    return quem.para_dicionario()

def sair(token):
    resultado = repo.controle_acesso().sair(token)
    if not resultado:
        raise HTTPException(
            status_code=401,
            detail="Sessão inválida."
        )
    return {"mensagem": "Sessão encerrada."}

def listar(quem):
    if not quem.pode("mudar_papeis"):
        raise HTTPException(
            status_code=403,
            detail="Você não tem permissão para listar usuários."
        )
    return repo.listar()

def mudar_papeis(quem, matricula, papeis):
    resultado = repo.controle_acesso().mudar_papeis(
        quem, matricula, papeis
    )

    if resultado == "Usuário não encontrado.":
        raise HTTPException(status_code=404, detail=resultado)

    if resultado is not None:
        raise HTTPException(status_code=403, detail=resultado)
    usuario = repo.buscar(matricula)
    return usuario.para_dicionario()