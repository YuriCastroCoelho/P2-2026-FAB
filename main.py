import os
from contextlib import asynccontextmanager
from typing import List

from dotenv import load_dotenv
load_dotenv()

from fastapi import Depends, FastAPI, HTTPException, status
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy import Boolean, Column, Float, Integer, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:200412@localhost:5432/app_dev")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


class Produto(Base):
    __tablename__ = "produtos"

    id      = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nome    = Column(String, nullable=False)
    preco   = Column(Float, nullable=False)
    estoque = Column(Integer, default=0, nullable=False)
    ativo   = Column(Boolean, default=True, nullable=False)


class ProdutoCreate(BaseModel):
    nome:    str   = Field(..., min_length=1, description="Nome do produto")
    preco:   float = Field(..., gt=0, description="Preço deve ser maior que zero")
    estoque: int   = Field(default=0, ge=0, description="Quantidade em estoque")
    ativo:   bool  = Field(default=True, description="Produto ativo?")


class ProdutoOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id:      int
    nome:    str
    preco:   float
    estoque: int
    ativo:   bool


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="API de Produtos",
    description="CRUD de produtos com FastAPI + SQLAlchemy + PostgreSQL",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get(
    "/produtos",
    response_model=List[ProdutoOut],
    status_code=status.HTTP_200_OK,
    summary="Lista todos os produtos",
)
def listar_produtos(db: Session = Depends(get_db)):
    return db.query(Produto).all()


@app.post(
    "/produtos",
    response_model=ProdutoOut,
    status_code=status.HTTP_201_CREATED,
    summary="Cria um novo produto",
)
def criar_produto(payload: ProdutoCreate, db: Session = Depends(get_db)):
    produto = Produto(**payload.model_dump())
    db.add(produto)
    db.commit()
    db.refresh(produto)
    return produto


@app.get(
    "/produtos/{id}",
    response_model=ProdutoOut,
    status_code=status.HTTP_200_OK,
    summary="Busca produto por ID",
)
def buscar_produto(id: int, db: Session = Depends(get_db)):
    produto = db.get(Produto, id)
    if produto is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Produto não encontrado")
    return produto


@app.delete(
    "/produtos/{id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Remove produto por ID",
)
def deletar_produto(id: int, db: Session = Depends(get_db)):
    produto = db.get(Produto, id)
    if produto is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Produto não encontrado")
    db.delete(produto)
    db.commit()
