# solicitacoes/rotas.py

from fastapi import APIRouter
from pydantic import BaseModel
from api.deps import UsuarioAtual
from solicitacoes import servico

router = APIRouter(prefix="/pedidos", tags=["Solicitações"])

class ItemPedido(BaseModel):
    codigo: str
    quantidade: int

class DadosPedido(BaseModel):
    itens: list[ItemPedido]

class DadosMotivo(BaseModel):
    motivo: str

@router.post("", status_code=201, summary="Abrir solicitação")
def abrir(dados: DadosPedido, quem: UsuarioAtual):
    return servico.abrir(quem, dados.itens)

@router.get("", summary="Listar solicitações")
def listar(quem: UsuarioAtual):
    return servico.listar(quem)

@router.get("/{numero}", summary="Buscar solicitação")
def buscar(numero: str, quem: UsuarioAtual):
    return servico.buscar(quem, numero)

@router.patch("/{numero}/aprovar", summary="Aprovar solicitação")
def aprovar(numero: str, quem: UsuarioAtual):
    return servico.aprovar(quem, numero)

@router.patch("/{numero}/reprovar", summary="Reprovar solicitação")
def reprovar(
    numero: str,
    dados: DadosMotivo,
    quem: UsuarioAtual
):
    return servico.reprovar(quem, numero, dados.motivo)

@router.patch("/{numero}/avancar", summary="Avançar andamento")
def avancar(numero: str, quem: UsuarioAtual):
    return servico.avancar(quem, numero)

@router.patch("/{numero}/cancelar", summary="Cancelar solicitação")
def cancelar(
    numero: str,
    dados: DadosMotivo,
    quem: UsuarioAtual
):
    return servico.cancelar(quem, numero, dados.motivo)