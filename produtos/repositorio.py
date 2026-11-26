# produtos/repositorio.py

from produtos.almoxarifado import Almoxarifado
from produtos.produtos import Produto

# Cria o almoxarifado uma única vez
_almoxarifado = Almoxarifado("Unidade principal")

def iniciar():
    if _almoxarifado.produtos:
        return

    # Produtos iniciais para os testes da atividade
    _almoxarifado.adicionar(
        Produto("P001", "Luva de vaqueta", 10, 0.0)
    )
    _almoxarifado.adicionar(
        Produto("P002", "Produto 2", 3, 0.0)
    )
    _almoxarifado.adicionar(
        Produto("P003", "Produto 3", 0, 0.0)
    )
    _almoxarifado.adicionar(
        Produto("P004", "Produto 4", 8, 0.0)
    )

def almoxarifado():
    return _almoxarifado

def buscar(codigo):
    return _almoxarifado.buscar(codigo)
iniciar()