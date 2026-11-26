# usuarios/rotas.py

from fastapi import APIRouter
from pydantic import BaseModel
from api.deps import UsuarioAtual
from usuarios import servico, repositorio as repo

router = APIRouter(tags=["Usuários e autenticação"])
class DadosLogin(BaseModel):
    matricula: str
    senha: str

class DadosPapeis(BaseModel):
    papeis: list[str]

@router.post("/auth/login", summary="Fazer login")
def login(dados: DadosLogin):
    return servico.entrar(dados.matricula, dados.senha)

@router.get("/auth/eu", summary="Ver usuário logado")
def eu(quem: UsuarioAtual):
    return servico.usuario_atual(quem)

@router.get("/usuarios", summary="Listar usuários")
def listar(quem: UsuarioAtual):
    return servico.listar(quem)

@router.patch("/usuarios/{matricula}/papeis", summary="Alterar papéis")
def mudar_papeis(
    matricula: str,
    dados: DadosPapeis,
    quem: UsuarioAtual
):
    return servico.mudar_papeis(quem, matricula, dados.papeis)