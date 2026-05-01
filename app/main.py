from fastapi import FastAPI, Request

from app.routes import serie

# Criar uma API para gerenciar um catalogo de series de TV
# Persistencia de dados em .json
# RQ: Cadastrar serie
# RQ: Listar serie
# RQ: Buscar informacoes sobre as series (simples e organizada)

app = FastAPI(
    title="Series Collection API",
    description="CRM for Series Collection",
    version="1.0.0",
)

app.include_router(serie.router)

@app.get("/")
def home():
    """
    ----API HOME----
    """
    return {"message":"Catalogo de Series em construcao"}