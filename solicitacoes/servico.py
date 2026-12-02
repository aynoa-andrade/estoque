# solicitacoes/servico.py

from api.erros import nao_encontrado, proibido, recusado
from solicitacoes import repositorio as repo
from produtos import repositorio as produtos_repo

def abrir(quem, itens):
    if not quem.pode("abrir_pedido"):
        raise proibido()
    
    if not itens:
        raise recusado("A solicitação precisa ter pelo menos um item.")

    if not quem.supervisor:
        raise recusado("O solicitante precisa ter um supervisor.")
    unidade = getattr(quem, "unidade", quem.matricula)
    solicitacao = repo.criar(
        unidade,
        quem.matricula,
        quem.supervisor
    )
    for item in itens:
        produto = produtos_repo.buscar(item.codigo)

        if produto is None:
            repo.listar().remove(solicitacao)
            raise nao_encontrado("Produto não encontrado.")
        erro = solicitacao.adicionar_item(
            produto.codigo,
            produto.nome,
            item.quantidade
        )
        if erro:
            repo.listar().remove(solicitacao)
            raise recusado(erro)
    return solicitacao.para_dicionario()

def listar(quem):
    if not quem.pode("abrir_pedido"):
        raise proibido()
    return [
        solicitacao.para_dicionario()
        for solicitacao in repo.listar()
    ]

def buscar(quem, numero):
    if not quem.pode("abrir_pedido"):
        raise proibido()
    solicitacao = repo.buscar(numero)

    if solicitacao is None:
        raise nao_encontrado("Solicitação não encontrada.")
    return solicitacao.para_dicionario()

def aprovar(quem, numero):
    solicitacao = repo.buscar(numero)

    if solicitacao is None:
        raise nao_encontrado("Solicitação não encontrada.")
    erro = solicitacao.aprovar(quem)

    if erro:
        raise recusado(erro)

    if erro:
     raise recusado(erro)

    repo.atualizar(solicitacao)
    return solicitacao.para_dicionario()

def reprovar(quem, numero, motivo):
    solicitacao = repo.buscar(numero)

    if solicitacao is None:
        raise nao_encontrado("Solicitação não encontrada.")
    erro = solicitacao.reprovar(quem, motivo)

    if erro:
        raise recusado(erro)
    
    repo.atualizar(solicitacao)
    return solicitacao.para_dicionario()

def avancar(quem, numero):
    solicitacao = repo.buscar(numero)

    if solicitacao is None:
        raise nao_encontrado("Solicitação não encontrada.")
    erro = solicitacao.avancar(quem)

    if erro:
        raise recusado(erro)
    
    repo.atualizar(solicitacao)
    return solicitacao.para_dicionario()


def cancelar(quem, numero, motivo):
    solicitacao = repo.buscar(numero)

    if solicitacao is None:
        raise nao_encontrado("Solicitação não encontrada.")
    erro = solicitacao.cancelar(quem, motivo)

    if erro:
        raise recusado(erro)

    repo.atualizar(solicitacao)
    return solicitacao.para_dicionario()