import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

load_dotenv()

URL_BANCO_TESTE = os.getenv(
    "DATABASE_URL_TEST",
    "postgresql://postgres:200412@localhost:5434/app_test",
)

motor_teste = create_engine(URL_BANCO_TESTE)

SessaoTeste = sessionmaker(autocommit=False, autoflush=False, bind=motor_teste)


def sobrescreve_db():
    sessao = SessaoTeste()
    try:
        yield sessao
    finally:
        sessao.close()
