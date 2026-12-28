from pydantic import BaseModel, Field

class ProdutoCreate(BaseModel):
    nome: str
    codigo: str
    categoria: str
    unidade: str
    quantidade: int = Field(default=0, ge=0)
    estoque_minimo: int = Field(default=0, ge=0)
    preco: float = Field(default=0.0, ge=0)

class ProdutoResponse(ProdutoCreate):
    id: int

    class Config:
        from_attributes = True