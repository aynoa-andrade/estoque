# solicitacoes/repositorio.py

from datetime import datetime
from solicitacoes.solicitacao import SolicitacaoCompra
_solicitacoes = []

def listar():
    return _solicitacoes

def buscar(numero):
    for solicitacao in _solicitacoes:
        if solicitacao.numero == numero:
            return solicitacao
        return None

def adicionar(solicitacao):
    _solicitacoes.append(solicitacao)
    return solicitacao

def proximo_numero():
    ano = datetime.now().year
    quantidade = len(_solicitacoes) + 1
    return f"{ano}-{quantidade:04d}"

def criar(unidade, solicitante, supervisor):
    numero = proximo_numero()
    solicitacao = SolicitacaoCompra(
        numero,
        unidade,
        solicitante,
        supervisor
    )
    adicionar(solicitacao)
    return solicitacao