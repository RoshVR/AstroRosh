"""
Schemas de Pydantic para la API de Astrología
Validación de requests y responses
"""
from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict
from datetime import datetime, date, time


# ========== REQUEST SCHEMAS ==========

class NatalChartRequest(BaseModel):
    """Request para calcular carta natal"""
    nombre: str = Field(..., min_length=1, max_length=100, description="Nombre de la persona")
    fecha: date = Field(..., description="Fecha de nacimiento (YYYY-MM-DD)")
    hora: str = Field(..., pattern=r"^\d{2}:\d{2}$", description="Hora de nacimiento (HH:MM)")
    lugar: str = Field(..., min_length=3, description="Lugar de nacimiento (ciudad, país)")
    
    # Alternativa: proporcionar coordenadas directamente
    latitud: Optional[float] = Field(None, ge=-90, le=90, description="Latitud (opcional si se proporciona lugar)")
    longitud: Optional[float] = Field(None, ge=-180, le=180, description="Longitud (opcional si se proporciona lugar)")
    zona_horaria: Optional[str] = Field(None, description="Zona horaria (opcional, se calcula automáticamente)")
    
    @validator('fecha')
    def validate_fecha(cls, v):
        """Valida que la fecha no sea futura"""
        if v > date.today():
            raise ValueError("La fecha de nacimiento no puede ser en el futuro")
        # Validar que no sea muy antigua (más de 150 años)
        if v.year < datetime.now().year - 150:
            raise ValueError("La fecha de nacimiento es demasiado antigua")
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "nombre": "Rosh",
                "fecha": "1986-09-16",
                "hora": "17:55",
                "lugar": "Alvaro Obregon, Mexico"
            }
        }


class TransitsRequest(BaseModel):
    """Request para calcular tránsitos"""
    fecha_nacimiento: date = Field(..., description="Fecha de nacimiento")
    hora_nacimiento: str = Field(..., pattern=r"^\d{2}:\d{2}$", description="Hora de nacimiento")
    lugar_nacimiento: str = Field(..., description="Lugar de nacimiento")
    fecha_transito: Optional[datetime] = Field(None, description="Fecha para calcular tránsitos (default: ahora)")
    
    class Config:
        json_schema_extra = {
            "example": {
                "fecha_nacimiento": "1986-09-16",
                "hora_nacimiento": "17:55",
                "lugar_nacimiento": "Alvaro Obregon, Mexico",
                "fecha_transito": "2026-02-04T12:00:00"
            }
        }


class DailyHoroscopeRequest(BaseModel):
    """Request para horóscopo diario"""
    signo_solar: str = Field(..., description="Signo solar del usuario")
    fecha: Optional[date] = Field(None, description="Fecha del horóscopo (default: hoy)")
    
    @validator('signo_solar')
    def validate_signo(cls, v):
        """Valida que el signo sea válido"""
        signos_validos = [
            "Aries", "Tauro", "Géminis", "Cáncer", "Leo", "Virgo",
            "Libra", "Escorpio", "Sagitario", "Capricornio", "Acuario", "Piscis"
        ]
        if v not in signos_validos:
            raise ValueError(f"Signo inválido. Debe ser uno de: {', '.join(signos_validos)}")
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "signo_solar": "Virgo",
                "fecha": "2026-02-04"
            }
        }


class SolarReturnRequest(BaseModel):
    """Request para revolución solar"""
    fecha_nacimiento: date = Field(..., description="Fecha de nacimiento")
    hora_nacimiento: str = Field(..., pattern=r"^\d{2}:\d{2}$", description="Hora de nacimiento")
    lugar_nacimiento: str = Field(..., description="Lugar de nacimiento")
    año: int = Field(..., ge=1900, le=2100, description="Año de la revolución solar")
    lugar_actual: Optional[str] = Field(None, description="Lugar donde se calcula (default: lugar de nacimiento)")
    
    class Config:
        json_schema_extra = {
            "example": {
                "fecha_nacimiento": "1986-09-16",
                "hora_nacimiento": "17:55",
                "lugar_nacimiento": "Alvaro Obregon, Mexico",
                "año": 2026
            }
        }


# ========== RESPONSE SCHEMAS ==========

class PlanetPosition(BaseModel):
    """Posición de un planeta"""
    name: str
    sign: str
    sign_num: int
    position: float
    abs_pos: float
    degree: Optional[float] = None  # Alias de position
    house: Optional[str] = None  # Puede ser str como "Seventh_House" o None
    retrograde: Optional[bool] = False
    quality: Optional[str] = None
    element: Optional[str] = None
    emoji: Optional[str] = None


class HousePosition(BaseModel):
    """Posición de una casa"""
    number: int
    sign: str
    sign_num: int
    position: float
    abs_pos: float


class Aspect(BaseModel):
    """Aspecto entre planetas"""
    planet1: str
    planet2: str
    aspect_type: str
    orb: float
    aspect_degrees: int
    aid: int
    diff: float


class SignInfo(BaseModel):
    """Información de un signo"""
    sign: str
    position: float
    name: str


class BirthData(BaseModel):
    """Datos de nacimiento"""
    date: str
    time: str
    location: Optional[str] = None
    latitude: float
    longitude: float
    timezone: str


class NatalChartResponse(BaseModel):
    """Response de carta natal completa"""
    name: str
    birth_data: BirthData
    planets: List[PlanetPosition]
    houses: List[HousePosition]
    aspects: List[Aspect]
    ascendant: SignInfo
    midheaven: SignInfo
    sun_sign: str
    moon_sign: str
    rising_sign: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Rosh",
                "birth_data": {
                    "date": "1986-09-16",
                    "time": "17:55",
                    "latitude": 19.3889,
                    "longitude": -99.2222,
                    "timezone": "America/Mexico_City"
                },
                "sun_sign": "Virgo",
                "moon_sign": "Piscis",
                "rising_sign": "Acuario"
            }
        }


class TransitsResponse(BaseModel):
    """Response de tránsitos"""
    date: str
    transiting_planets: Dict[str, Dict]
    
    class Config:
        json_schema_extra = {
            "example": {
                "date": "2026-02-04 12:00",
                "transiting_planets": {}
            }
        }


class DailyHoroscopeResponse(BaseModel):
    """Response de horóscopo diario"""
    date: str
    user_sun_sign: str
    current_positions: Dict[str, Dict]
    moon_phase: str
    moon_sign: str
    interpretacion: Optional[str] = None  # Se agregará con IA en FASE 3
    
    class Config:
        json_schema_extra = {
            "example": {
                "date": "2026-02-04",
                "user_sun_sign": "Virgo",
                "moon_phase": "Creciente",
                "moon_sign": "Tauro"
            }
        }


class SolarReturnResponse(BaseModel):
    """Response de revolución solar"""
    year: int
    planets: Dict[str, Dict]
    houses: List[HousePosition]
    sun_position: float
    
    class Config:
        json_schema_extra = {
            "example": {
                "year": 2026,
                "sun_position": 23.45
            }
        }


class GeocodeResponse(BaseModel):
    """Response de geocodificación"""
    latitude: float
    longitude: float
    timezone: str
    display_name: str
    country: str
    city: str
    state: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "latitude": 19.3889,
                "longitude": -99.2222,
                "timezone": "America/Mexico_City",
                "display_name": "Álvaro Obregón, Ciudad de México, México",
                "country": "México",
                "city": "Ciudad de México"
            }
        }


# ========== ERROR RESPONSES ==========

class ErrorResponse(BaseModel):
    """Response de error estándar"""
    error: str
    detail: Optional[str] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "error": "Lugar no encontrado",
                "detail": "No se pudo geocodificar 'XYZ123'"
            }
        }


# ========== V2 SCHEMAS - ADVANCED CONFIGURATION ==========

class OrbProfile(BaseModel):
    """Configuración de órbitas personalizadas"""
    conjunction: float = 8.0
    opposition: float = 8.0
    trine: float = 8.0
    square: float = 8.0
    sextile: float = 6.0
    quincunx: float = 6.0
    sesquisquare: float = 4.0
    semi_sextile: float = 3.0
    parallel: float = 1.2
    contra_parallel: float = 1.2


class NatalChartRequestV2(BaseModel):
    """Request v2 para calcular carta natal con configuración avanzada"""
    nombre: str = Field(..., min_length=1, max_length=100, description="Nombre de la persona")
    fecha: date = Field(..., description="Fecha de nacimiento (YYYY-MM-DD)")
    hora: str = Field(..., pattern=r"^\d{2}:\d{2}$", description="Hora de nacimiento (HH:MM)")
    lugar: str = Field(..., min_length=3, description="Lugar de nacimiento (ciudad, país)")
    
    # Coordenadas (opcional)
    latitud: Optional[float] = Field(None, ge=-90, le=90)
    longitud: Optional[float] = Field(None, ge=-180, le=180)
    zona_horaria: Optional[str] = Field(None)
    
    # Configuración astrológica v2
    house_system: str = Field("placidus", description="Sistema de casas: placidus, koch, campanus, regiomontanus, topocentric, whole, equal, porphyrius")
    time_mode: str = Field("HL", description="Modo de tiempo: HL (Local Hora), UT (Tiempo Universal), LMT (Hora Media Local)")
    
    planets_selection: Optional[List[str]] = Field(
        None, 
        description="Planetas a incluir (default: todos los clásicos). Opciones: sun, moon, mercury, venus, mars, jupiter, saturn, uranus, neptune, pluto, north_node, chiron"
    )
    
    aspects_selection: Optional[Dict[str, bool]] = Field(
        None,
        description="Aspectos a incluir. Keys: conjunction, opposition, trine, square, sextile, quincunx, sesquisquare, semi_sextile"
    )
    
    orb_profile: str = Field("default", description="Perfil de órbitas: default, tight, wide, custom")
    custom_orbs: Optional[OrbProfile] = Field(None, description="Órbitas personalizadas (si orb_profile='custom')")
    
    include_interpretations: bool = Field(True, description="Incluir interpretaciones básicas de aspectos")
    
    @validator('house_system')
    def validate_house_system(cls, v):
        valid_systems = ["placidus", "koch", "campanus", "regiomontanus", "topocentric", "whole", "equal", "porphyrius"]
        if v not in valid_systems:
            raise ValueError(f"Sistema de casas inválido. Debe ser uno de: {', '.join(valid_systems)}")
        return v
    
    @validator('time_mode')
    def validate_time_mode(cls, v):
        valid_modes = ["HL", "UT", "LMT"]
        if v not in valid_modes:
            raise ValueError(f"Modo de tiempo inválido. Debe ser uno de: {', '.join(valid_modes)}")
        return v
    
    @validator('fecha')
    def validate_fecha(cls, v):
        if v > date.today():
            raise ValueError("La fecha de nacimiento no puede ser en el futuro")
        if v.year < datetime.now().year - 150:
            raise ValueError("La fecha de nacimiento es demasiado antigua")
        return v
    
    class Config:
        json_schema_extra = {
            "example": {
                "nombre": "Rosh",
                "fecha": "1986-09-16",
                "hora": "17:55",
                "lugar": "Alvaro Obregon, Mexico",
                "house_system": "placidus",
                "time_mode": "HL",
                "orb_profile": "default",
                "include_interpretations": True
            }
        }


class AspectInterpretation(BaseModel):
    """Interpretación de un aspecto"""
    planet1: str
    planet2: str
    aspect_type: str
    orb: float
    interpretation: Optional[str] = None
    aspect_quality: str  # "armónico", "tenso", "neutro"


class ConfigurationUsed(BaseModel):
    """Configuración aplicada en el cálculo"""
    house_system: str
    time_mode: str
    planets_selected: List[str]
    aspects_selected: Dict[str, bool]
    orb_profile: str
    custom_orbs_applied: Optional[OrbProfile] = None


class NatalChartResponseV2(BaseModel):
    """Response v2 de carta natal con configuración aplicada"""
    name: str
    birth_data: BirthData
    planets: List[PlanetPosition]
    houses: List[HousePosition]
    aspects: List[Aspect]
    aspect_interpretations: Optional[List[AspectInterpretation]] = None
    ascendant: SignInfo
    midheaven: SignInfo
    sun_sign: str
    moon_sign: str
    rising_sign: str
    configuration_used: ConfigurationUsed
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Rosh",
                "birth_data": {
                    "date": "1986-09-16",
                    "time": "17:55",
                    "latitude": 19.3889,
                    "longitude": -99.2222,
                    "timezone": "America/Mexico_City"
                },
                "sun_sign": "Virgo",
                "moon_sign": "Piscis",
                "rising_sign": "Acuario",
                "configuration_used": {
                    "house_system": "placidus",
                    "time_mode": "HL",
                    "planets_selected": ["sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto"],
                    "aspects_selected": {"conjunction": True, "opposition": True, "trine": True, "square": True, "sextile": True},
                    "orb_profile": "default"
                }
            }
        }
