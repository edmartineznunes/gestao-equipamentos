from sqlalchemy import Column, String
from app.database import Base



class Equipamento(Base):
    __tablename__ = "equipamentos"

    identificacao = Column (String,primary_key=True, index=True)
    nome = Column (String, nullable=False)
    descricao = Column(String)

