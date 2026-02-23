import os
import sys
from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context

# ------------------------------------------------------------------------------
# 1. Configuração de Ambiente e Imports (O Pulo do Gato)
# ------------------------------------------------------------------------------

# Carrega as variáveis do arquivo .env (segurança)
from urllib.parse import quote_plus
from dotenv import load_dotenv
load_dotenv()

# Adiciona a pasta raiz do projeto ao Python Path para conseguir importar 'infrastructure'
# Isso resolve o erro de "ModuleNotFoundError"
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Importa o SQLModel e SEUS MODELOS (Isso é obrigatório!)
# Se não importar o orm_models, o SQLModel não "vê" as tabelas Transacao e Usuario
from sqlmodel import SQLModel
from infrastructure.database import orm_models 

# Define qual é o Metadata que o Alembic vai ler
target_metadata = SQLModel.metadata

# ------------------------------------------------------------------------------
# 2. Configuração do Alembic
# ------------------------------------------------------------------------------

config = context.config

# Pega a URL do arquivo .env
HOST = os.getenv("HOST")
DATABASE = os.getenv("DATABASE")
USER = os.getenv("USER")
PASSWORD = quote_plus(os.getenv("PASSWORD"))
PORT = os.getenv("PORT")

banco_url = f"postgresql://{USER}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"

if banco_url:
    # Corrige o problema do % na senha (seu erro anterior)
    # Se tiver %, vira %%, senão fica igual.
    final_url = banco_url.replace("%", "%%")
    config.set_main_option("sqlalchemy.url", final_url)

# Configura o log do Alembic
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# ------------------------------------------------------------------------------
# 3. Funções de Migração (Offline e Online)
# ------------------------------------------------------------------------------

def run_migrations_offline() -> None:
    """Roda as migrações no modo 'offline' (sem conectar, apenas gera SQL)."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata, # <--- IMPORTANTE: Passando o metadata aqui
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Roda as migrações no modo 'online' (conectando no banco)."""
    
    # Cria o engine usando a configuração injetada
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata # <--- IMPORTANTE: Passando o metadata aqui
        )

        with context.begin_transaction():
            context.run_migrations()


# Decide qual modo rodar
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()