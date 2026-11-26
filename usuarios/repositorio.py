# usuarios/repositorio.py

from usuarios.usuario import Usuario
from usuarios.controle_acesso import ControleAcesso

# Controle de acesso compartilhado pela API
_controle = ControleAcesso()
def controle_acesso():
    return _controle

def controle():
    return _controle

def buscar(matricula):
    return _controle.buscar(matricula)

def listar():
    return _controle.listar_usuarios()

# Usuários de exemplo usados nos testes da atividade
def iniciar():
    if _controle.usuarios:
        return
    ana = Usuario("1001", "Ana Souza", "senai123", ["solicitante"], "1002")
    bruno = Usuario("1002", "Bruno Lima", "senai123", ["supervisor"])
    carla = Usuario("1003", "Carla Souza", "senai123", ["almoxarifado"])
    _controle.cadastrar(ana)
    _controle.cadastrar(bruno)
    _controle.cadastrar(carla)

iniciar()