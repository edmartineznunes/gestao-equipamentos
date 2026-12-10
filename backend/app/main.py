from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel

from app.database import engine, Base
from app import models


from fastapi import Depends
from sqlalchemy.orm import Session
from app.database import get_db


#criação da tabela no DB baseada no modelo (models.py)
Base.metadata.create_all(bind=engine)


class Equipamento(BaseModel):
    identificacao:str
    nome:str
    descricao:str


equipamentos = []


app = FastAPI(
    title="Gestão de Equipamentos",
    description="API para gerenciamento de equipamentos",
    version="1.0.0"
)

@app.get("/")
def inicio():
    return {
        "mensagem": "API Gestão de Equipamentos",
        "status": "online"
    }

@app.get("/equipamentos")
def listar_equipamentos ( db: Session = Depends(get_db) ):
    
    dados = db.query(models.Equipamento).all()

    return {
        "mensagem": "Lista de equipamentos",
        "dados": dados
    }

@app.post("/equipamentos")
def cadastrar_equipamento(equipamento:Equipamento):
    novo = equipamento.model_dump()

    equipamentos.append(novo)

    return{
            "mensagem": "Equipamento cadastrado com sucesso",
            "dados": novo
        }

@app.put("/equipamentos/{identificacao}")
def atualizar_equipamento(identificacao: str, equipamento: Equipamento):

    for item in equipamentos:

        if item["identificacao"] == identificacao:

            item["nome"] = equipamento.nome
            item["descricao"] = equipamento.descricao

            return {
                "mensagem": "Equipamento atualizado com sucesso",
                "dados": item
            }

    raise HTTPException(
            status_code=404,
            detail="Equipamento não encontrado" )

@app.delete("/equipamentos/{identificacao}")
def excluir_equipamento(identificacao: str):

    for item in equipamentos:

        if item["identificacao"] == identificacao:

            equipamentos.remove(item)

            return {
                "mensagem": "Equipamento excluído com sucesso",
                "dados": item
            }

    raise HTTPException(
        status_code=404,
        detail="Equipamento não encontrado"
    )
