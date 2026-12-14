"""
Rutas de API para el sistema de Chat con IA
Endpoints para interacciones con inteligencia artificial
"""
from fastapi import APIRouter, HTTPException, status
from typing import Optional
import os
from datetime import datetime

from services.ai_service import get_ai_service, AIService
from schemas.chat import (
    SimpleChatRequest,
    ChatResponse,
    TarotInterpretationRequest,
    TarotInterpretationResponse,
    NatalChartInterpretationRequest,
    NatalChartInterpretationResponse,
    AIHealthCheckResponse,
    AIErrorResponse
)

router = APIRouter(prefix="/api/chat", tags=["Chat IA"])


def get_ai_service_safe() -> Optional[AIService]:
    """
    Obtiene el servicio de IA de forma segura
    Retorna None si no está configurado
    """
    try:
        return get_ai_service()
    except ValueError:
        return None


@router.get("/health", response_model=AIHealthCheckResponse)
async def health_check():
    """
    Health check del servicio de IA
    Verifica que OpenAI esté configurado correctamente
    """
    api_key = os.getenv("OPENAI_API_KEY")
    api_configured = bool(api_key)
    
    if not api_configured:
        return {
            "status": "not_configured",
            "service": "ai",
            "model": "N/A",
            "api_configured": False,
            "timestamp": datetime.now()
        }
    
    try:
        ai_service = get_ai_service()
        return {
            "status": "healthy",
            "service": "ai",
            "model": ai_service.model,
            "api_configured": True,
            "timestamp": datetime.now()
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al inicializar servicio de IA: {str(e)}"
        )


@router.post("/message", response_model=ChatResponse)
async def send_message(data: SimpleChatRequest):
    """
    Envía un mensaje al chat y obtiene una respuesta de la IA
    
    Args:
        data: Mensaje del usuario y contexto opcional
    
    Returns:
        Respuesta generada por la IA
    """
    ai_service = get_ai_service_safe()
    
    if not ai_service:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="El servicio de IA no está configurado. Por favor, configura OPENAI_API_KEY en el archivo .env"
        )
    
    try:
        # Convertir historial a formato esperado
        conversation_history = [
            {"role": msg.role, "content": msg.content}
            for msg in data.conversation_history
        ]
        
        # Generar respuesta
        response_text = await ai_service.simple_chat(
            user_message=data.message,
            conversation_history=conversation_history,
            user_context=None  # TODO: Implementar en FASE 6 con usuarios
        )
        
        return ChatResponse(
            message=response_text,
            timestamp=datetime.now()
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al generar respuesta: {str(e)}"
        )


@router.post("/interpret/tarot", response_model=TarotInterpretationResponse)
async def interpret_tarot(data: TarotInterpretationRequest):
    """
    Genera una interpretación personalizada de una lectura de tarot usando IA
    
    Args:
        data: Cartas de la lectura, pregunta y tipo de lectura
    
    Returns:
        Interpretación personalizada generada por IA
    """
    ai_service = get_ai_service_safe()
    
    if not ai_service:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="El servicio de IA no está configurado. Por favor, configura OPENAI_API_KEY en el archivo .env"
        )
    
    # Validar tipo de lectura
    tipos_validos = ['diaria', 'tres_cartas', 'cruz_celta']
    if data.tipo_lectura not in tipos_validos:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Tipo de lectura inválido. Debe ser uno de: {', '.join(tipos_validos)}"
        )
    
    try:
        # Generar interpretación
        interpretacion = await ai_service.interpret_tarot_reading(
            cartas=data.cartas,
            pregunta=data.pregunta,
            tipo_lectura=data.tipo_lectura
        )
        
        return TarotInterpretationResponse(
            interpretacion=interpretacion,
            cartas=data.cartas,
            pregunta=data.pregunta,
            tipo_lectura=data.tipo_lectura,
            timestamp=datetime.now()
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al generar interpretación: {str(e)}"
        )


@router.post("/interpret/natal-chart", response_model=NatalChartInterpretationResponse)
async def interpret_natal_chart(data: NatalChartInterpretationRequest):
    """
    Genera una interpretación personalizada de una carta natal usando IA
    
    Args:
        data: Datos completos de la carta natal
    
    Returns:
        Interpretación astrológica personalizada
    """
    ai_service = get_ai_service_safe()
    
    if not ai_service:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="El servicio de IA no está configurado. Por favor, configura OPENAI_API_KEY en el archivo .env"
        )
    
    try:
        # Generar interpretación
        interpretacion = await ai_service.interpret_natal_chart(
            chart_data=data.chart_data
        )
        
        # Crear resumen de la carta
        chart_summary = {
            "sol": next((p for p in data.chart_data.get("planets", []) if p["name"] == "Sol"), None),
            "luna": next((p for p in data.chart_data.get("planets", []) if p["name"] == "Luna"), None),
            "ascendente": data.chart_data.get("ascendant", {}),
            "total_planetas": len(data.chart_data.get("planets", [])),
            "total_aspectos": len(data.chart_data.get("aspects", []))
        }
        
        return NatalChartInterpretationResponse(
            interpretacion=interpretacion,
            chart_summary=chart_summary,
            timestamp=datetime.now()
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al generar interpretación: {str(e)}"
        )


@router.get("/test")
async def test_ai_connection():
    """
    Endpoint de prueba simple para verificar la conexión con OpenAI
    """
    ai_service = get_ai_service_safe()
    
    if not ai_service:
        return {
            "status": "not_configured",
            "message": "OPENAI_API_KEY no está configurada en el archivo .env"
        }
    
    try:
        # Hacer una prueba simple
        test_response = await ai_service.simple_chat(
            user_message="Di 'Hola, estoy funcionando correctamente' en una sola línea",
            conversation_history=[]
        )
        
        return {
            "status": "success",
            "message": "Servicio de IA funcionando correctamente",
            "test_response": test_response,
            "model": ai_service.model
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": f"Error al conectar con OpenAI: {str(e)}"
        }
