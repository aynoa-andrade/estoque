# main.py — arquivo principal da API

from fastapi import FastAPI
from usuarios.rotas import router as usuarios_router
from produtos.rotas import router as produtos_router
from solicitacoes.rotas import router as solicitacoes_router

# Criação da API
app = FastAPI(
    title="Sistema de Estoque",
    description="API para controle de estoque e solicitações",
    version="1.0.0"
)
# Rota para verificar se a API está funcionando
@app.get("/saude", summary="Verificar funcionamento da API")
def saude():
    return {"status": "ok"}

# Conectar as rotas dos três assuntos
app.include_router(usuarios_router)
app.include_router(produtos_router)
app.include_router(solicitacoes_router)