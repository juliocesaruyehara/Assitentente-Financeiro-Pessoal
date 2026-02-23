import os
from sqlmodel import SQLModel, create_engine, Session
from urllib.parse import quote_plus
from infrastructure.database import orm_models
from configs.env_config import settings

PG_HOST = settings.HOST
PG_DB = settings.DATABASE
PG_USER = settings.USER
PG_PASS = quote_plus(settings.PASSWORD)
PG_PORT = settings.PORT

print(PG_PASS)

DATABASE_URL = f"postgresql://{PG_USER}:{PG_PASS}@{PG_HOST}:{PG_PORT}/{PG_DB}"
print(DATABASE_URL)
engine = create_engine(DATABASE_URL, echo=False)

# 3. Funcao para criar as tabelas
def init_db():
    """
    Inspeciona os modelos criados no orm_models e cria as tabelas físicas no PostgreSQL.
    """
    print("Conectando ao banco de dados e verificando tabelas...")
    SQLModel.metadata.create_all(engine)
    print("Banco de dados inicializado com sucesso!")
    
def get_session():
    """
    Gera uma sessao segura com o banco de dados.
    Garante que a conexao sera fechada apos o uso.
    """
    with Session(engine) as session:
        yield session