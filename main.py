from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def inicio():
    return {
        "mensaje": "Mi primera API con FastAPI",
        "estado": "Funcionando correctamente"
    }
