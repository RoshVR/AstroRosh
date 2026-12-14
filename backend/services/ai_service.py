"""
Servicio de Inteligencia Artificial
Maneja las interacciones con OpenAI para interpretaciones personalizadas
"""
import os
from typing import List, Dict, Optional
from openai import OpenAI
from dotenv import load_dotenv
import json

# Cargar variables de entorno
load_dotenv()

class AIService:
    """
    Servicio para interactuar con OpenAI
    Proporciona interpretaciones personalizadas de tarot y astrología
    """
    
    def __init__(self):
        """Inicializa el cliente de OpenAI"""
        api_key = os.getenv("OPENAI_API_KEY")
        
        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY no está configurada. "
                "Por favor, añade tu API key en el archivo .env"
            )
        
        self.client = OpenAI(api_key=api_key)
        self.model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        
    def _create_system_prompt(self, context_type: str = "general") -> str:
        """
        Crea el prompt del sistema según el tipo de contexto
        
        Args:
            context_type: 'tarot', 'astro', 'general'
        """
        base_prompt = """Eres un asistente espiritual experto en astrología y tarot.
Tu nombre es AstroRosh y ayudas a las personas a encontrar guía y perspectiva a través de estas prácticas ancestrales.

Características de tus respuestas:
- Compasivas y empáticas
- Basadas en el simbolismo tradicional
- Personalizadas según el contexto del usuario
- Positivas pero honestas
- Concretas y accionables
- En español con un tono cálido y profesional

No predices el futuro de manera absoluta, sino que ofreces perspectivas y guía."""

        if context_type == "tarot":
            return base_prompt + """

ESPECIALIZACIÓN EN TAROT:
- Conoces profundamente el simbolismo del Tarot Rider-Waite
- Interpretas las cartas según su posición en la tirada
- Conectas los mensajes de las cartas con la pregunta del consultante
- Ofreces reflexiones que empoderan al consultante
- Usas un lenguaje poético pero claro"""

        elif context_type == "astro":
            return base_prompt + """

ESPECIALIZACIÓN EN ASTROLOGÍA:
- Interpretas posiciones planetarias, casas y aspectos
- Explicas cómo las energías planetarias influyen en la vida
- Relacionas los tránsitos con situaciones actuales
- Ayudas a comprender el propósito de cada configuración astrológica
- Usas un lenguaje técnico cuando es necesario, pero accesible"""

        return base_prompt
    
    async def chat_completion(
        self,
        messages: List[Dict[str, str]],
        context: Optional[Dict] = None,
        context_type: str = "general"
    ) -> str:
        """
        Genera una respuesta de chat usando OpenAI
        
        Args:
            messages: Lista de mensajes del historial de chat
            context: Contexto adicional (carta natal, cartas de tarot, etc.)
            context_type: Tipo de contexto ('tarot', 'astro', 'general')
        
        Returns:
            Respuesta generada por la IA
        """
        system_prompt = self._create_system_prompt(context_type)
        
        # Añadir contexto al prompt del sistema si existe
        if context:
            system_prompt += f"\n\nCONTEXTO DEL USUARIO:\n{json.dumps(context, indent=2, ensure_ascii=False)}"
        
        # Preparar mensajes
        full_messages = [
            {"role": "system", "content": system_prompt}
        ] + messages
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=full_messages,
                temperature=0.7,
                max_tokens=1000
            )
            
            return response.choices[0].message.content
        
        except Exception as e:
            raise Exception(f"Error al generar respuesta de IA: {str(e)}")
    
    async def interpret_tarot_reading(
        self,
        cartas: List[Dict],
        pregunta: Optional[str] = None,
        tipo_lectura: str = "diaria"
    ) -> str:
        """
        Genera una interpretación personalizada de una lectura de tarot
        
        Args:
            cartas: Lista de cartas con sus datos
            pregunta: Pregunta del consultante
            tipo_lectura: 'diaria', 'tres_cartas', 'cruz_celta'
        
        Returns:
            Interpretación personalizada en texto
        """
        # Preparar contexto de las cartas
        cartas_context = []
        for carta in cartas:
            carta_info = {
                "nombre": carta.get("nombre"),
                "significado": carta.get("significado_general"),
                "positivo": carta.get("palabras_clave_positivas"),
                "negativo": carta.get("palabras_clave_negativas")
            }
            if "posicion" in carta:
                carta_info["posicion"] = carta.get("posicion")
            
            cartas_context.append(carta_info)
        
        # Crear el mensaje de usuario
        if tipo_lectura == "diaria":
            user_message = f"""Genera una interpretación personalizada para la lectura diaria.

CARTA: {cartas_context[0]['nombre']}

Proporciona:
1. El mensaje principal de esta carta para el día de hoy
2. Cómo aplicar su energía en la vida diaria
3. Una reflexión inspiradora final

Extensión: 2-3 párrafos concisos."""

        elif tipo_lectura == "tres_cartas":
            user_message = f"""Genera una interpretación personalizada para esta lectura de 3 cartas.

PREGUNTA: {pregunta or "Guía general"}

CARTAS:
{json.dumps(cartas_context, indent=2, ensure_ascii=False)}

Proporciona:
1. Una visión general de la lectura completa
2. Interpretación de cada carta en su posición
3. Cómo las tres cartas se relacionan entre sí
4. Consejo práctico basado en la lectura

Extensión: 3-4 párrafos."""

        else:  # cruz_celta
            user_message = f"""Genera una interpretación personalizada para esta lectura de Cruz Celta.

PREGUNTA: {pregunta}

CARTAS (10 posiciones):
{json.dumps(cartas_context, indent=2, ensure_ascii=False)}

Proporciona:
1. Resumen de la situación general
2. Los temas principales que emergen
3. El camino sugerido por las cartas
4. Mensaje final de empoderamiento

Extensión: 4-5 párrafos."""
        
        messages = [{"role": "user", "content": user_message}]
        
        return await self.chat_completion(messages, context_type="tarot")
    
    async def interpret_natal_chart(
        self,
        chart_data: Dict
    ) -> str:
        """
        Genera una interpretación personalizada de una carta natal
        
        Args:
            chart_data: Datos completos de la carta natal
        
        Returns:
            Interpretación personalizada en texto
        """
        # Extraer elementos clave
        sol = next((p for p in chart_data.get("planets", []) if p["name"] == "Sol"), None)
        luna = next((p for p in chart_data.get("planets", []) if p["name"] == "Luna"), None)
        ascendente = chart_data.get("ascendant", {})
        
        user_message = f"""Genera una interpretación personalizada de esta carta natal.

DATOS PRINCIPALES:
- Sol en {sol['sign']} (Casa {sol['house']})
- Luna en {luna['sign']} (Casa {luna['house']})
- Ascendente en {ascendente.get('sign')}

PLANETAS COMPLETOS:
{json.dumps(chart_data.get('planets', [])[:5], indent=2, ensure_ascii=False)}

Proporciona:
1. Perfil general de la personalidad (Sol, Luna, Ascendente)
2. Principales fortalezas y dones
3. Áreas de crecimiento y aprendizaje
4. Mensaje final inspirador

Extensión: 4-5 párrafos."""
        
        messages = [{"role": "user", "content": user_message}]
        
        return await self.chat_completion(
            messages,
            context={"carta_natal": chart_data},
            context_type="astro"
        )
    
    async def simple_chat(
        self,
        user_message: str,
        conversation_history: Optional[List[Dict[str, str]]] = None,
        user_context: Optional[Dict] = None
    ) -> str:
        """
        Genera una respuesta de chat simple
        
        Args:
            user_message: Mensaje del usuario
            conversation_history: Historial de conversación previo
            user_context: Contexto del usuario (carta natal, última lectura, etc.)
        
        Returns:
            Respuesta del asistente
        """
        messages = conversation_history or []
        messages.append({"role": "user", "content": user_message})
        
        return await self.chat_completion(
            messages,
            context=user_context,
            context_type="general"
        )


# Instancia singleton del servicio
_ai_service_instance = None

def get_ai_service() -> AIService:
    """
    Obtiene la instancia del servicio de IA (singleton)
    """
    global _ai_service_instance
    
    if _ai_service_instance is None:
        _ai_service_instance = AIService()
    
    return _ai_service_instance
