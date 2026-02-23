from pydantic import BaseModel
from typing import Literal

class RouterOutput(BaseModel):
    next_node:Literal["conversa, analise_financeira, registro_transacao, dados_pessoais"]

def router(state):
    llm_router = llm.structured_output(RouterOutput)
    return {"next":llm.invoke()}

def chat(state):
    llm.invoke(state)
    
def analista_financeiro(state):
    llm.invoke(state)
    
def registrar_transacao(state):
    llm.invoke(state)
    
def dados_pessoais(state):
    llm.invoke()