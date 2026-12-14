"""
Script de prueba de conexión a PostgreSQL
"""
import psycopg2
from urllib.parse import quote_plus

# Configuración de conexión
DB_USER = "postgres"
DB_PASSWORD = "postgres123"  # CAMBIAR POR TU CONTRASEÑA REAL
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "astrorosh"

print("Intentando conectar a PostgreSQL...")
print(f"Host: {DB_HOST}:{DB_PORT}")
print(f"Database: {DB_NAME}")
print(f"User: {DB_USER}")

try:
    # Intento 1: Conexión directa con psycopg2
    conn = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )
    print("\n✅ Conexión exitosa con psycopg2!")
    
    # Probar una consulta
    cursor = conn.cursor()
    cursor.execute("SELECT version();")
    version = cursor.fetchone()
    print(f"PostgreSQL version: {version[0]}")
    
    cursor.close()
    conn.close()
    
    # Si llegamos aquí, la conexión funciona
    # Construir URL con encoding correcto
    password_encoded = quote_plus(DB_PASSWORD)
    database_url = f"postgresql://{DB_USER}:{password_encoded}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    print(f"\n✅ URL de conexión correcta:")
    print(f"DATABASE_URL={database_url}")
    print("\n📝 Copia esta línea en tu archivo .env")
    
except Exception as e:
    print(f"\n❌ Error de conexión: {e}")
    print("\nPosibles soluciones:")
    print("1. Verifica que PostgreSQL esté ejecutándose")
    print("2. Verifica el usuario y contraseña")
    print("3. Verifica que la base de datos 'astrorosh' existe")
    print("4. Verifica el puerto (por defecto 5432)")
