import mysql.connector
from banco.config import CONFIG

def conectar():
    conexao = mysql.connector.connect(**CONFIG)
    return conexao