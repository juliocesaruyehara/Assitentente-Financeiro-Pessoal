from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    #POSTGRES
    HOST:str
    DATABASE:str
    USER:str
    PASSWORD:str
    PORT:int = 5432
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"

settings = Settings()