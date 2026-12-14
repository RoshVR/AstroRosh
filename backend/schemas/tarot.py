"""
Schemas de validación para los endpoints de Tarot
Define las estructuras de request y response usando Pydantic
"""
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime


# ============= SCHEMAS DE RESPUESTA =============

class TarotCardSchema(BaseModel):
    """Schema para una carta de tarot individual"""
    id: int
    card_id: str
    nombre: str
    significado_general: Optional[str] = None
    palabras_clave_positivas: Optional[str] = None
    palabras_clave_negativas: Optional[str] = None
    energia_dia: Optional[str] = None
    mejor_actitud: Optional[str] = None
    tipo: Optional[str] = None
    imagen_url: Optional[str] = None
    created_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class TarotCardWithPositionSchema(TarotCardSchema):
    """Schema para una carta con su posición en la lectura"""
    posicion: Optional[str] = None
    numero_posicion: Optional[int] = None


class InterpretacionDiariaSchema(BaseModel):
    """Schema para la interpretación de una lectura diaria"""
    energia_dia: Optional[str]
    mejor_actitud: Optional[str]
    significado: Optional[str]
    palabras_clave_positivas: Optional[str]
    palabras_clave_negativas: Optional[str]


class InterpretacionPosicionSchema(BaseModel):
    """Schema para interpretación de una posición específica"""
    carta: str
    significado: str
    posicion: str


class InterpretacionTresCartasSchema(BaseModel):
    """Schema para interpretación de lectura de 3 cartas"""
    pasado: InterpretacionPosicionSchema
    presente: InterpretacionPosicionSchema
    futuro: InterpretacionPosicionSchema


class DailyReadingResponse(BaseModel):
    """Respuesta para lectura diaria de una carta"""
    tipo_lectura: str = "diaria"
    cartas: List[Dict[str, Any]]
    interpretacion: InterpretacionDiariaSchema


class ThreeCardReadingResponse(BaseModel):
    """Respuesta para lectura de 3 cartas"""
    tipo_lectura: str = "tres_cartas"
    pregunta: Optional[str] = None
    cartas: List[Dict[str, Any]]
    interpretacion: InterpretacionTresCartasSchema


class CelticCrossReadingResponse(BaseModel):
    """Respuesta para lectura de Cruz Celta (10 cartas)"""
    tipo_lectura: str = "cruz_celta"
    pregunta: Optional[str] = None
    cartas: List[Dict[str, Any]]
    interpretacion: Dict[str, Any]


class AllCardsResponse(BaseModel):
    """Respuesta con todas las cartas del tarot"""
    total: int
    cartas: List[TarotCardSchema]


class CardsByTypeResponse(BaseModel):
    """Respuesta con cartas filtradas por tipo"""
    tipo: str
    total: int
    cartas: List[TarotCardSchema]


# ============= SCHEMAS DE REQUEST =============

class ThreeCardReadingRequest(BaseModel):
    """Request para lectura de 3 cartas"""
    pregunta: Optional[str] = Field(
        None,
        max_length=500,
        description="Pregunta opcional del consultante"
    )


class CelticCrossReadingRequest(BaseModel):
    """Request para lectura de Cruz Celta"""
    pregunta: str = Field(
        ...,
        min_length=5,
        max_length=500,
        description="Pregunta del consultante (requerida para Cruz Celta)"
    )


class CardOfTheDayRequest(BaseModel):
    """Request para la carta del día"""
    tipo: str = Field(
        "mayores",
        description="Tipo de cartas: 'mayores', 'copas', 'bastos', 'espadas', 'oros', 'todos'"
    )
    
    @classmethod
    def validate_tipo(cls, value: str) -> str:
        """Valida que el tipo sea válido"""
        tipos_validos = ['mayores', 'copas', 'bastos', 'espadas', 'oros', 'todos']
        if value.lower() not in tipos_validos:
            raise ValueError(
                f"Tipo inválido. Debe ser uno de: {', '.join(tipos_validos)}"
            )
        return value.lower()


class SearchCardsRequest(BaseModel):
    """Request para buscar cartas"""
    query: str = Field(
        ...,
        min_length=2,
        max_length=100,
        description="Término de búsqueda (nombre de la carta)"
    )


# ============= SCHEMAS DE UTILIDAD =============

class HealthCheckResponse(BaseModel):
    """Respuesta del health check"""
    status: str
    service: str
    total_cards: int
    timestamp: datetime
