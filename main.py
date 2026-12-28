from fastapi import FastAPI

app = FastAPI(title="Sistema de Controle de Estoque")

@app.get("/")
def inicio():
    return {"mensagem": "Sistema de Controle de Estoque funcionando"}

@app.get("/sobre")
def sobre():
    return {"mensagem": "Esse sistema será desenvolvido em python"}