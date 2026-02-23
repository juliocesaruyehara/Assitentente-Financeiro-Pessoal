from sqlmodel import SQLModel, Field
from typing import Optional
from enum import Enum
from sqlalchemy import Column
from sqlalchemy.dialects.postgresql import JSON

class TipoTransacao(str, Enum):
    RECEITA = "receita"
    DESPESA = "despesa"
    
class Transacao(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True, index=True, description="ID unico da transacao gerado pelo banco.")
    valor: float =  Field(gt=0, description="Valor da transacao. Deve ser maior que 0.")
    tipo_transacao: TipoTransacao = Field(description="Tipo de transacao, deve ser 'receita' ou 'despesa.'")
    categoria: str = Field(description="Categoria da transacao")
    parcela:Optional[int] = Field(description="Numero da parcela da transacao. Usado apenas para depesas ou receitas parceladas")
    total_parcela:Optional[int] = Field(description="Numero total de parcelas da transacao. Usado apenas para despesas ou receitas parceladas")
    data: str = Field(description="Data da transacao formto = 'YYYY-MM-DD'.")
    descricao: str = Field(description="Descricao da transacao.")
    
class Usuario(SQLModel, table = True):
    id:int | None = Field(default=None, primary_key=True)
    nome:str = Field(description="Nome do usuario")
    idade:int = Field(gt = 0, description="Idade deve ser maior que 0")
    salario:float = Field(gt = 0, description="Salario mensal do usuario")
    historico_conversa: list = Field(
        default=[], 
        sa_column=Column(JSON), 
        description="Historico de conversas com o usuario."
    )