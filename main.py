from infrastructure.database.connection import init_db, get_session
from infrastructure.database.orm_models import Usuario
if __name__ == "__main__":
    init_db()
    session = next(get_session())
    
    novo_usuario = Usuario(
            nome="Tester da Silva",
            idade=25,
            salario=3500.00,
            historico_conversa=[] # Passamos uma lista vazia para o campo JSON
        )
    
    session.add(novo_usuario)
    session.commit()