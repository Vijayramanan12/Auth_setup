from pydantic_core import BaseSettings

class Settings(BaseSettings):
    Database_URL: str = "sqlite:///./test.db"
    
    class Config:
        env_file = ".env"
        
settings = Settings()
