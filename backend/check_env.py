import os
from pathlib import Path
from dotenv import load_dotenv

# Obtener el directorio base del proyecto
BASE_DIR = Path(__file__).resolve().parent

print(f"BASE_DIR: {BASE_DIR}")
print(f".env path: {BASE_DIR / '.env'}")
print(f".env exists: {(BASE_DIR / '.env').exists()}")

# Cargar variables de entorno
load_dotenv(BASE_DIR / '.env')

# Mostrar la DATABASE_URL
db_url = os.getenv("DATABASE_URL")
print(f"\nDATABASE_URL from env: {db_url}")

# También verificar qué valor tiene sin cargar .env
os.environ.clear()
print(f"\nDATABASE_URL after clear: {os.getenv('DATABASE_URL')}")

# Cargar de nuevo
load_dotenv(BASE_DIR / '.env')
print(f"DATABASE_URL after reload: {os.getenv('DATABASE_URL')}")


