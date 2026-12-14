from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config.settings import settings
from config.database import engine, Base
import models  # Importar todos los modelos para que SQLAlchemy los registre

# Importar rutas
from routes import astro, tarot, chat

# Crear aplicación FastAPI
app = FastAPI(
    title="AstroRosh API",
    description="API para cálculos astrológicos, lecturas de tarot y chat con IA",
    version="1.0.0"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar routers
app.include_router(astro.router)
app.include_router(tarot.router)
app.include_router(chat.router)

# Crear las tablas en la base de datos al iniciar (solo desarrollo)
@app.on_event("startup")
async def startup_event():
    """Inicializar la base de datos al iniciar la aplicación"""
    if settings.environment == "development":
        Base.metadata.create_all(bind=engine)
        print("✅ Tablas de base de datos verificadas/creadas")

# Ruta raíz
@app.get("/")
def read_root():
    return {
        "message": "Welcome to AstroRosh API! 🌟",
        "version": "1.0.0",
        "status": "active",
        "environment": settings.environment
    }

# Health check
@app.get("/health")
def health_check():
    return {"status": "healthy", "environment": settings.environment}

# Endpoint de prueba para verificar la conexión a BD
@app.get("/api/test/db")
def test_database():
    """Endpoint de prueba para verificar la conexión a la base de datos"""
    from config.database import SessionLocal
    from models.tarot import TarotCard
    from models.astro import Planet, Sign
    
    db = SessionLocal()
    try:
        tarot_count = db.query(TarotCard).count()
        planet_count = db.query(Planet).count()
        sign_count = db.query(Sign).count()
        
        return {
            "status": "connected",
            "counts": {
                "tarot_cards": tarot_count,
                "planets": planet_count,
                "signs": sign_count
            }
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}
    finally:
        db.close()

# Example endpoint for natal chart calculation (mantenido temporalmente)
@app.post("/api/natal-chart")
def calculate_natal_chart(data: dict):
    # TODO: Implementar en FASE 2 con pyswisseph
    return {
        "message": "Endpoint en desarrollo - FASE 2",
        "planets": {
            "Sol": {"glyph": "☉", "sign": "Virgo", "pos": 263.81},
            "Luna": {"glyph": "☽", "sign": "Piscis", "pos": 338.30}
        },
        "houses": [341.07, 18.26, 49.75, 76.33, 101.31, 128.31, 161.07, 198.26, 229.75, 256.33, 281.31, 308.31],
        "aspects": [{"p1": "Sol", "p2": "Júpiter", "type": "opposition"}],
        "interpretation": "Mock data - Se implementará con datos reales en FASE 2"
    }
