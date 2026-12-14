"""
Configuración general de la aplicación
"""
import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    """Configuración de la aplicación desde variables de entorno"""
    
    # Base de datos
    database_url: str = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/astrorosh")
    
    # Seguridad
    secret_key: str = os.getenv("SECRET_KEY", "development_secret_key")
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24 * 7  # 7 días
    
    # Entorno
    environment: str = os.getenv("ENVIRONMENT", "development")
    
    # OpenAI (para fases posteriores)
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    
    # Frontend
    frontend_url: str = os.getenv("FRONTEND_URL", "http://localhost:5500")
    
    # CORS
    allowed_origins: list = [
        "http://localhost:5500",
        "http://127.0.0.1:5500",
        "http://localhost:3000",
    ]
    
    class Config:
        env_file = ".env"

# Instancia global de configuración
settings = Settings()
