from sqlalchemy import Column, Integer, String, Float
from database import Base

class Produto(Base):
    __tablename__ = "produtos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    codigo = Column(String, unique=True, nullable=False)
    categoria = Column(String, nullable=False)
    unidade = Column(String, nullable=False)  # ex: unidade, caixa, pacote
    quantidade = Column(Integer, default=0)
    estoque_minimo = Column(Integer, default=0)
    preco = Column(Float, default=0.0)