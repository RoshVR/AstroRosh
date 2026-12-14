"""
Schemas de validación para el sistema de Chat con IA
Define las estructuras de request y response para el chat
"""
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime


# ============= SCHEMAS DE MENSAJES =============

class ChatMessage(BaseModel):
    """Schema para un mensaje individual en el chat"""
    role: str = Field(
        ...,
        description="Rol del mensaje: 'user' o 'assistant'"
    )
    content: str = Field(
        ...,
        min_length=1,
        max_length=5000,
        description="Contenido del mensaje"
    )
    timestamp: Optional[datetime] = None


# ============= SCHEMAS DE REQUEST =============

class SimpleChatRequest(BaseModel):
    """Request para chat simple"""
    message: str = Field(
        ...,
        min_length=1,
        max_length=2000,
        description="Mensaje del usuario"
    )
    conversation_history: Optional[List[ChatMessage]] = Field(
        default=[],
        max_length=20,
        description="Historial de conversación (máximo 20 mensajes)"
    )
    include_user_context: bool = Field(
        default=False,
        description="Incluir contexto del usuario (carta natal, última lectura, etc.)"
    )


class TarotInterpretationRequest(BaseModel):
    """Request para interpretación de tarot con IA"""
    cartas: List[Dict[str, Any]] = Field(
        ...,
        min_length=1,
        max_length=10,
        description="Lista de cartas de la lectura"
    )
    pregunta: Optional[str] = Field(
        None,
        max_length=500,
        description="Pregunta del consultante"
    )
    tipo_lectura: str = Field(
        ...,
        description="Tipo de lectura: 'diaria', 'tres_cartas', 'cruz_celta'"
    )


class NatalChartInterpretationRequest(BaseModel):
    """Request para interpretación de carta natal con IA"""
    chart_data: Dict[str, Any] = Field(
        ...,
        description="Datos completos de la carta natal"
    )
    focus_areas: Optional[List[str]] = Field(
        default=None,
        description="Áreas específicas de interés: 'amor', 'carrera', 'familia', etc."
    )


# ============= SCHEMAS DE RESPONSE =============

class ChatResponse(BaseModel):
    """Respuesta del chat"""
    message: str = Field(
        ...,
        description="Respuesta generada por la IA"
    )
    timestamp: datetime = Field(
        default_factory=datetime.now,
        description="Timestamp de la respuesta"
    )
    tokens_used: Optional[int] = Field(
        default=None,
        description="Número de tokens utilizados (si está disponible)"
    )


class TarotInterpretationResponse(BaseModel):
    """Respuesta de interpretación de tarot"""
    interpretacion: str = Field(
        ...,
        description="Interpretación generada por IA"
    )
    cartas: List[Dict[str, Any]] = Field(
        ...,
        description="Cartas de la lectura"
    )
    pregunta: Optional[str] = None
    tipo_lectura: str
    timestamp: datetime = Field(default_factory=datetime.now)


class NatalChartInterpretationResponse(BaseModel):
    """Respuesta de interpretación de carta natal"""
    interpretacion: str = Field(
        ...,
        description="Interpretación astrológica generada por IA"
    )
    chart_summary: Dict[str, Any] = Field(
        ...,
        description="Resumen de la carta natal"
    )
    timestamp: datetime = Field(default_factory=datetime.now)


class AIHealthCheckResponse(BaseModel):
    """Respuesta del health check del servicio de IA"""
    status: str
    service: str = "ai"
    model: str
    api_configured: bool
    timestamp: datetime = Field(default_factory=datetime.now)


# ============= SCHEMAS DE ERROR =============

class AIErrorResponse(BaseModel):
    """Respuesta de error del servicio de IA"""
    error: str
    detail: str
    timestamp: datetime = Field(default_factory=datetime.now)
