"""
Rutas de API para Astrología
Endpoints para cálculos astrológicos
"""
from fastapi import APIRouter, HTTPException, status
from datetime import datetime, time as datetime_time
from typing import Optional
import logging

from schemas.astro import (
    NatalChartRequest, NatalChartResponse,
    NatalChartRequestV2, NatalChartResponseV2,
    TransitsRequest, TransitsResponse,
    DailyHoroscopeRequest, DailyHoroscopeResponse,
    SolarReturnRequest, SolarReturnResponse,
    GeocodeResponse, ErrorResponse
)
from services.geocoding import get_coordinates, get_coordinates_with_details
from services.astro_calculator import (
    calculate_natal_chart,
    calculate_natal_chart_v2,
    calculate_transits,
    calculate_solar_return,
    get_daily_horoscope_data
)

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/astro",
    tags=["Astrología"],
    responses={
        404: {"model": ErrorResponse, "description": "No encontrado"},
        400: {"model": ErrorResponse, "description": "Solicitud inválida"},
        500: {"model": ErrorResponse, "description": "Error del servidor"}
    }
)


@router.post("/natal-chart", response_model=NatalChartResponse, status_code=status.HTTP_200_OK)
async def get_natal_chart(data: NatalChartRequest):
    """
    Calcula la carta natal completa de una persona
    
    - **nombre**: Nombre de la persona
    - **fecha**: Fecha de nacimiento (YYYY-MM-DD)
    - **hora**: Hora de nacimiento (HH:MM en formato 24h)
    - **lugar**: Lugar de nacimiento (ciudad, país)
    
    Alternativamente puedes proporcionar:
    - **latitud** y **longitud**: Coordenadas exactas
    - **zona_horaria**: Zona horaria (ej: "America/Mexico_City")
    
    Retorna la carta natal con:
    - Posiciones de todos los planetas
    - 12 casas astrológicas
    - Aspectos planetarios
    - Ascendente y Medio Cielo
    """
    try:
        logger.info(f"Solicitud de carta natal para {data.nombre}")
        
        # Geocodificar si no se proporcionaron coordenadas
        if data.latitud is None or data.longitud is None:
            lat, lon, timezone_str = await get_coordinates(data.lugar)
        else:
            lat = data.latitud
            lon = data.longitud
            timezone_str = data.zona_horaria or "UTC"
        
        # Parsear hora
        hora_parts = data.hora.split(':')
        hora = datetime_time(int(hora_parts[0]), int(hora_parts[1]))
        
        # Calcular carta natal
        chart = calculate_natal_chart(
            nombre=data.nombre,
            fecha=datetime.combine(data.fecha, datetime_time.min),
            hora=hora,
            lat=lat,
            lon=lon,
            timezone_str=timezone_str,
            location=data.lugar
        )
        
        logger.info(f"Carta natal calculada exitosamente para {data.nombre}")
        return chart
        
    except ValueError as e:
        logger.error(f"Error de validación: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error inesperado: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al calcular carta natal: {str(e)}"
        )


@router.post("/transits", response_model=TransitsResponse, status_code=status.HTTP_200_OK)
async def get_transits(data: TransitsRequest):
    """
    Calcula los tránsitos planetarios actuales sobre una carta natal
    
    - **fecha_nacimiento**: Fecha de nacimiento
    - **hora_nacimiento**: Hora de nacimiento
    - **lugar_nacimiento**: Lugar de nacimiento
    - **fecha_transito**: Fecha para calcular tránsitos (opcional, default: ahora)
    
    Retorna las posiciones planetarias actuales
    """
    try:
        logger.info(f"Solicitud de tránsitos para {data.lugar_nacimiento}")
        
        # Primero obtener la carta natal
        lat, lon, timezone_str = await get_coordinates(data.lugar_nacimiento)
        hora_parts = data.hora_nacimiento.split(':')
        hora = datetime_time(int(hora_parts[0]), int(hora_parts[1]))
        
        natal_chart = calculate_natal_chart(
            nombre="User",
            fecha=datetime.combine(data.fecha_nacimiento, datetime_time.min),
            hora=hora,
            lat=lat,
            lon=lon,
            timezone_str=timezone_str
        )
        
        # Calcular tránsitos
        transits = calculate_transits(
            natal_chart_data=natal_chart,
            fecha_transito=data.fecha_transito
        )
        
        logger.info("Tránsitos calculados exitosamente")
        return transits
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error calculando tránsitos: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al calcular tránsitos: {str(e)}"
        )


@router.post("/daily-horoscope", response_model=DailyHoroscopeResponse, status_code=status.HTTP_200_OK)
async def get_daily_horoscope(data: DailyHoroscopeRequest):
    """
    Obtiene los datos astrológicos del día para generar un horóscopo
    
    - **signo_solar**: Signo solar del usuario (Aries, Tauro, etc.)
    - **fecha**: Fecha del horóscopo (opcional, default: hoy)
    
    Retorna:
    - Posiciones planetarias del día
    - Fase lunar
    - Signo lunar
    - (La interpretación con IA se agregará en FASE 3)
    """
    try:
        logger.info(f"Solicitud de horóscopo diario para {data.signo_solar}")
        
        # Obtener datos del día
        horoscope_data = get_daily_horoscope_data(
            sun_sign=data.signo_solar,
            fecha=datetime.combine(data.fecha, datetime_time.min) if data.fecha else None
        )
        
        logger.info(f"Horóscopo diario obtenido para {data.signo_solar}")
        return horoscope_data
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error obteniendo horóscopo: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al obtener horóscopo: {str(e)}"
        )


@router.post("/solar-return", response_model=SolarReturnResponse, status_code=status.HTTP_200_OK)
async def get_solar_return(data: SolarReturnRequest):
    """
    Calcula la revolución solar para un año específico
    
    - **fecha_nacimiento**: Fecha de nacimiento
    - **hora_nacimiento**: Hora de nacimiento
    - **lugar_nacimiento**: Lugar de nacimiento
    - **año**: Año de la revolución solar
    - **lugar_actual**: Lugar donde se calcula (opcional, default: lugar de nacimiento)
    
    La revolución solar es una carta calculada para el momento exacto
    en que el Sol retorna a su posición natal cada año.
    """
    try:
        logger.info(f"Solicitud de revolución solar para año {data.año}")
        
        # Obtener carta natal
        lat_natal, lon_natal, tz_natal = await get_coordinates(data.lugar_nacimiento)
        hora_parts = data.hora_nacimiento.split(':')
        hora = datetime_time(int(hora_parts[0]), int(hora_parts[1]))
        
        natal_chart = calculate_natal_chart(
            nombre="User",
            fecha=datetime.combine(data.fecha_nacimiento, datetime_time.min),
            hora=hora,
            lat=lat_natal,
            lon=lon_natal,
            timezone_str=tz_natal
        )
        
        # Determinar lugar de cálculo
        if data.lugar_actual:
            lat, lon, timezone_str = await get_coordinates(data.lugar_actual)
        else:
            lat, lon, timezone_str = lat_natal, lon_natal, tz_natal
        
        # Calcular revolución solar
        solar_return = calculate_solar_return(
            natal_chart_data=natal_chart,
            year=data.año,
            lat=lat,
            lon=lon,
            timezone_str=timezone_str
        )
        
        logger.info(f"Revolución solar calculada para año {data.año}")
        return solar_return
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error calculando revolución solar: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al calcular revolución solar: {str(e)}"
        )


# ========== V2 ENDPOINTS - ADVANCED CONFIGURATION ==========

@router.post("/natal-chart-v2", response_model=NatalChartResponseV2, status_code=status.HTTP_200_OK)
async def get_natal_chart_v2(data: NatalChartRequestV2):
    """
    Calcula la carta natal con opciones de configuración avanzada (V2)
    
    ### Parámetros:
    - **nombre**: Nombre de la persona
    - **fecha**: Fecha de nacimiento (YYYY-MM-DD)
    - **hora**: Hora de nacimiento (HH:MM)
    - **lugar**: Lugar de nacimiento
    
    ### Configuración Astrológica:
    - **house_system**: Sistema de casas (placidus, koch, campanus, regiomontanus, topocentric, whole, equal, porphyrius)
    - **time_mode**: Modo de tiempo (HL: Hora Local, UT: Tiempo Universal, LMT: Hora Media Local)
    - **planets_selection**: Planetas a incluir (default: todos)
    - **aspects_selection**: Aspectos a incluir (default: mayores)
    - **orb_profile**: Perfil de órbitas (default, tight, wide, custom)
    - **custom_orbs**: Órbitas personalizadas (si orb_profile='custom')
    - **include_interpretations**: Incluir interpretaciones de aspectos
    
    ### Ejemplo:
    ```json
    {
        "nombre": "Rosh",
        "fecha": "1986-09-16",
        "hora": "17:55",
        "lugar": "Alvaro Obregon, Mexico",
        "house_system": "placidus",
        "time_mode": "HL",
        "aspects_selection": {
            "conjunction": true,
            "opposition": true,
            "trine": true,
            "square": true,
            "sextile": true
        },
        "orb_profile": "default",
        "include_interpretations": true
    }
    ```
    """
    try:
        logger.info(f"Solicitud de carta natal V2 para {data.nombre} con {data.house_system}/{data.time_mode}")
        
        # Geocodificar si no se proporcionaron coordenadas
        if data.latitud is None or data.longitud is None:
            lat, lon, timezone_str = await get_coordinates(data.lugar)
        else:
            lat = data.latitud
            lon = data.longitud
            timezone_str = data.zona_horaria or "UTC"
        
        # Parsear hora
        hora_parts = data.hora.split(':')
        hora = datetime_time(int(hora_parts[0]), int(hora_parts[1]))
        
        # Convertir planets_selection a lista si es necesario
        planets_selection = data.planets_selection
        if planets_selection and isinstance(planets_selection, str):
            planets_selection = [p.strip() for p in planets_selection.split(',')]
        
        # Convertir aspects_selection a dict si es necesario
        aspects_selection = data.aspects_selection
        if aspects_selection and isinstance(aspects_selection, str):
            # Si viene como JSON string, mantener como está
            pass
        
        # Convertir custom_orbs Pydantic a dict si es necesario
        custom_orbs_dict = None
        if data.custom_orbs:
            if hasattr(data.custom_orbs, 'dict'):
                custom_orbs_dict = data.custom_orbs.dict()
            else:
                custom_orbs_dict = data.custom_orbs
        
        # Calcular carta natal v2
        chart = calculate_natal_chart_v2(
            nombre=data.nombre,
            fecha=datetime.combine(data.fecha, datetime_time.min),
            hora=hora,
            lat=lat,
            lon=lon,
            timezone_str=timezone_str,
            location=data.lugar,
            house_system=data.house_system,
            time_mode=data.time_mode,
            planets_selection=planets_selection,
            aspects_selection=aspects_selection,
            orb_profile=data.orb_profile,
            custom_orbs=custom_orbs_dict,
            include_interpretations=data.include_interpretations
        )
        
        logger.info(f"Carta natal V2 calculada exitosamente para {data.nombre}")
        return chart
        
    except ValueError as e:
        logger.error(f"Error de validación V2: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error inesperado en V2: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al calcular carta natal V2: {str(e)}"
        )


@router.get("/planetas")
async def get_planetas():
    """
    Obtiene todos los planetas con sus significados
    """
    from config.database import SessionLocal
    from models.astro import Planet
    
    db = SessionLocal()
    try:
        planetas = db.query(Planet).all()
        return [
            {
                "nombre": p.nombre,
                "simbolo": p.glifo,
                "significado": p.significado_general,
                "rige_signo": p.palabras_clave.split(',')[0] if p.palabras_clave else ""
            }
            for p in planetas
        ]
    finally:
        db.close()


@router.get("/casas")
async def get_casas():
    """
    Obtiene todas las casas astrológicas con sus significados
    """
    from config.database import SessionLocal
    from models.astro import House
    
    db = SessionLocal()
    try:
        casas = db.query(House).all()
        return [
            {
                "numero": c.numero,
                "nombre": c.nombre,
                "significado": c.significado_general,
                "areas_vida": c.area_vida.split(',') if c.area_vida else []
            }
            for c in casas
        ]
    finally:
        db.close()


@router.get("/aspectos")
async def get_aspectos():
    """
    Obtiene todos los aspectos astrológicos con sus significados
    """
    from config.database import SessionLocal
    from models.astro import Aspect
    
    db = SessionLocal()
    try:
        aspectos = db.query(Aspect).all()
        return [
            {
                "tipo": a.nombre.lower(),
                "simbolo": "☌" if a.nombre == "Conjunción" else "⚹" if a.nombre == "Sextil" else "□" if a.nombre == "Cuadratura" else "△" if a.nombre == "Trígono" else "☍" if a.nombre == "Oposición" else "⚻",
                "angulo": a.grados,
                "naturaleza": a.tipo.capitalize(),
                "significado": a.significado_general
            }
            for a in aspectos
        ]
    finally:
        db.close()


@router.get("/geocode/{lugar}", response_model=GeocodeResponse, status_code=status.HTTP_200_OK)
async def geocode_location(lugar: str):
    """
    Convierte un nombre de lugar en coordenadas geográficas
    
    - **lugar**: Nombre del lugar (ciudad, país)
    
    Retorna:
    - Latitud y longitud
    - Zona horaria
    - Nombre completo del lugar
    - País y ciudad
    
    Útil para verificar que el lugar se geocodifica correctamente
    antes de calcular una carta natal.
    """
    try:
        logger.info(f"Solicitud de geocodificación para '{lugar}'")
        
        result = await get_coordinates_with_details(lugar)
        
        logger.info(f"Geocodificación exitosa para '{lugar}'")
        return result
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error en geocodificación: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error en geocodificación: {str(e)}"
        )


@router.get("/health", status_code=status.HTTP_200_OK)
async def health_check():
    """
    Verifica que el servicio de astrología esté funcionando
    """
    return {
        "status": "healthy",
        "service": "astrology",
        "message": "Servicio de cálculos astrológicos operativo"
    }
