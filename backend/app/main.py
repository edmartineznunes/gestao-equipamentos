from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException

from app.database import engine, Base
from app.database import get_db
from app import models


from fastapi import Depends
from sqlalchemy.orm import Session

#Criação da tabela do DB baseada no modelo(models.py)
Base.metadata.create_all(bind=engine)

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
           "status":"online"
           }

@app.get("/equipamentos")
def listar_equipamentos(db:Session = Depends(get_db)):

    dados = db.query(models.Equipamento).all()


    return {
            "mensagem": "Lista de Equipamentos",
            "dados": dados
    }

@app.post("/equipamentos")
def cadastro_equipamentos(equipamento:Equipamento , db: Session = Depends(get_db)):
    #novo = equipamento.model_dump() -> transforma em um dicionario a requisição que chega.
    novo = models.Equipamento(**equipamento.model_dump())
    db.add(novo)
    db.commit()
    db.refresh(novo) # -> recupera o registro para a memoria , necessario quando retornar o objeto novo.

    return{
        "mensagem":"Equipamento cadastrado com sucesso",
        "dados": novo
    }

@app.put("/equipamento/{identificacao}")
def atualizar_equipamento(identificacao:str, equipamento:Equipamento, db:Session=Depends(get_db)):

    item = db.query(models.Equipamento).filter(models.Equipamento.identificacao == identificacao).first()
    if item:
        item.nome = equipamento.nome
        item.descricao = equipamento.descricao
        db.commit()
       )


@app.delete("/equipamento/{identificacao}")
def excluir_equipamento(identificacao:str,db:Session=Depends(get_db)):

    item = db.query(models.Equipamento).filter(models.Equipamento.identificacao == identificacao).first()
    if item:
        db.delete(item)
        db.commit()

        return{
                "mensagem": "Equipamento Excluido com Sucesso !",
                "dados": item }

    raise HTTPException(
        status_code=404,
        detail="Equipamento não encontrado"

        )


