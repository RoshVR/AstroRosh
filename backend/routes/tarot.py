"""
Rutas de API para el sistema de Tarot
Endpoints para lecturas de cartas
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from config.database import get_db
from services.tarot_reader import TarotReader
from schemas.tarot import (
    TarotCardSchema,
    AllCardsResponse,
    CardsByTypeResponse,
    DailyReadingResponse,
    ThreeCardReadingResponse,
    CelticCrossReadingResponse,
    ThreeCardReadingRequest,
    CelticCrossReadingRequest,
    HealthCheckResponse,
)

router = APIRouter(prefix="/api/tarot", tags=["Tarot"])


@router.get("/health", response_model=HealthCheckResponse)
async def health_check(db: Session = Depends(get_db)):
    """
    Health check del servicio de tarot
    Verifica que el servicio esté funcionando y devuelve estadísticas básicas
    """
    tarot_service = TarotReader(db)
    total_cards = len(tarot_service.get_all_cards())
    
    return {
        "status": "healthy",
        "service": "tarot",
        "total_cards": total_cards,
        "timestamp": datetime.now()
    }


@router.get("/cards", response_model=AllCardsResponse)
async def get_all_cards(db: Session = Depends(get_db)):
    """
    Obtiene todas las 78 cartas del Tarot Rider-Waite
    
    Returns:
        Lista completa de cartas con sus significados
    """
    tarot_service = TarotReader(db)
    cards = tarot_service.get_all_cards()
    
    return {
        "total": len(cards),
        "cartas": cards
    }


@router.get("/cards/type/{tipo}", response_model=CardsByTypeResponse)
async def get_cards_by_type(
    tipo: str,
    db: Session = Depends(get_db)
):
    """
    Obtiene cartas filtradas por tipo
    
    Args:
        tipo: 'mayores', 'copas', 'bastos', 'espadas', 'oros'
    
    Returns:
        Cartas del tipo especificado
    """
    tipos_validos = ['mayores', 'copas', 'bastos', 'espadas', 'oros']
    
    if tipo.lower() not in tipos_validos:
        raise HTTPException(
            status_code=400,
            detail=f"Tipo inválido. Debe ser uno de: {', '.join(tipos_validos)}"
        )
    
    tarot_service = TarotReader(db)
    cards = tarot_service.get_cards_by_type(tipo.lower())
    
    if not cards:
        raise HTTPException(
            status_code=404,
            detail=f"No se encontraron cartas del tipo '{tipo}'"
        )
    
    return {
        "tipo": tipo.lower(),
        "total": len(cards),
        "cartas": cards
    }


@router.get("/cards/{card_id}", response_model=TarotCardSchema)
async def get_card_by_id(
    card_id: str,
    db: Session = Depends(get_db)
):
    """
    Obtiene una carta específica por su ID
    
    Args:
        card_id: ID de la carta (0, I, II, 1O, 2C, etc.)
    
    Returns:
        Datos completos de la carta
    """
    tarot_service = TarotReader(db)
    card = tarot_service.get_card_by_id(card_id)
    
    if not card:
        raise HTTPException(
            status_code=404,
            detail=f"No se encontró la carta con ID '{card_id}'"
        )
    
    return card


@router.get("/reading/daily", response_model=DailyReadingResponse)
async def get_daily_reading(db: Session = Depends(get_db)):
    """
    Lectura diaria de una sola carta
    
    Returns:
        Una carta aleatoria con su interpretación para el día
    """
    tarot_service = TarotReader(db)
    reading = tarot_service.get_daily_reading()
    
    return reading


@router.post("/reading/daily", response_model=DailyReadingResponse)
async def post_daily_reading(db: Session = Depends(get_db)):
    """
    Lectura diaria de una sola carta (POST)
    Idéntico al GET, pero permite ser llamado desde formularios
    
    Returns:
        Una carta aleatoria con su interpretación para el día
    """
    tarot_service = TarotReader(db)
    reading = tarot_service.get_daily_reading()
    
    return reading


@router.post("/reading/three-cards", response_model=ThreeCardReadingResponse)
async def get_three_card_reading(
    data: ThreeCardReadingRequest,
    db: Session = Depends(get_db)
):
    """
    Lectura de 3 cartas (Pasado, Presente, Futuro)
    
    Args:
        data: Datos de la lectura (pregunta opcional)
    
    Returns:
        3 cartas aleatorias con interpretaciones para cada posición
    """
    tarot_service = TarotReader(db)
    reading = tarot_service.get_three_card_reading(pregunta=data.pregunta)
    
    return reading


@router.post("/reading/celtic-cross", response_model=CelticCrossReadingResponse)
async def get_celtic_cross_reading(
    data: CelticCrossReadingRequest,
    db: Session = Depends(get_db)
):
    """
    Lectura de Cruz Celta (10 cartas)
    
    Posiciones:
    1. Situación actual
    2. Obstáculo/Desafío
    3. Raíz del asunto
    4. Pasado reciente
    5. Corona/Mejor resultado posible
    6. Futuro cercano
    7. Tu posición/Actitud
    8. Influencias externas
    9. Esperanzas y miedos
    10. Resultado final
    
    Args:
        data: Datos de la lectura (pregunta requerida)
    
    Returns:
        10 cartas aleatorias con interpretaciones para cada posición
    """
    tarot_service = TarotReader(db)
    reading = tarot_service.get_celtic_cross_reading(pregunta=data.pregunta)
    
    return reading


@router.get("/card-of-the-day", response_model=TarotCardSchema)
async def get_card_of_the_day(
    tipo: str = Query(
        "mayores",
        description="Tipo de cartas: 'mayores', 'copas', 'bastos', 'espadas', 'oros', 'todos'"
    ),
    db: Session = Depends(get_db)
):
    """
    Obtiene una carta del día de un tipo específico
    
    Args:
        tipo: Tipo de cartas a seleccionar
    
    Returns:
        Una carta aleatoria del tipo especificado
    """
    tipos_validos = ['mayores', 'copas', 'bastos', 'espadas', 'oros', 'todos']
    
    if tipo.lower() not in tipos_validos:
        raise HTTPException(
            status_code=400,
            detail=f"Tipo inválido. Debe ser uno de: {', '.join(tipos_validos)}"
        )
    
    tarot_service = TarotReader(db)
    
    try:
        card = tarot_service.get_card_of_the_day(tipo=tipo.lower())
        return card
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/search", response_model=List[TarotCardSchema])
async def search_cards(
    q: str = Query(
        ...,
        min_length=2,
        max_length=100,
        description="Término de búsqueda (nombre de la carta)"
    ),
    db: Session = Depends(get_db)
):
    """
    Busca cartas por nombre
    
    Args:
        q: Término de búsqueda
    
    Returns:
        Lista de cartas que coinciden con la búsqueda
    """
    tarot_service = TarotReader(db)
    cards = tarot_service.search_cards(q)
    
    if not cards:
        raise HTTPException(
            status_code=404,
            detail=f"No se encontraron cartas que coincidan con '{q}'"
        )
    
    return cards
