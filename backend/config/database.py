"""
Configuración de la base de datos con SQLAlchemy
"""
import os
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# Obtener el directorio base del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent

# Cargar variables de entorno desde el archivo .env en la raíz del backend
# override=True para forzar la lectura del archivo incluso si ya existen variables de entorno
load_dotenv(BASE_DIR / '.env', override=True)

# Obtener URL de la base de datos
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/astrorosh")

# Crear motor de SQLAlchemy
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,  # Verificar conexiones antes de usarlas
    echo=True if os.getenv("ENVIRONMENT") == "development" else False  # Log SQL en desarrollo
)

# Crear sesión de base de datos
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para los modelos
Base = declarative_base()

# Dependencia para obtener la sesión de BD en FastAPI
def get_db():
    """
    Generador de sesiones de base de datos para FastAPI.
    Uso: db: Session = Depends(get_db)
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Función para inicializar la base de datos
def init_db():
    """
    Crea todas las tablas en la base de datos.
    Solo usar en desarrollo inicial.
    """
    Base.metadata.create_all(bind=engine)
    print("✅ Tablas creadas exitosamente")

# Función para resetear la base de datos (PELIGRO: elimina todo)
def reset_db():
    """
    CUIDADO: Elimina y recrea todas las tablas.
    Solo usar en desarrollo.
    """
    if os.getenv("ENVIRONMENT") != "development":
        raise Exception("⚠️ reset_db() solo puede ejecutarse en ambiente de desarrollo")
    
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    print("✅ Base de datos reseteada")
