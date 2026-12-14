"""
Servicio de Geocodificación
Convierte nombres de lugares en coordenadas geográficas y zonas horarias
"""
from typing import Tuple, Optional
from geopy.geocoders import Nominatim
from timezonefinder import TimezoneFinder
import logging

logger = logging.getLogger(__name__)

# Inicializar geolocalizador (OpenStreetMap Nominatim)
geolocator = Nominatim(user_agent="astrorosh_v3")
tf = TimezoneFinder()


async def get_coordinates(lugar: str) -> Tuple[float, float, str]:
    """
    Convierte un nombre de lugar en coordenadas geográficas y zona horaria
    
    Args:
        lugar (str): Nombre del lugar (ej: "Ciudad de México, México")
    
    Returns:
        Tuple[float, float, str]: (latitud, longitud, timezone)
        
    Raises:
        ValueError: Si no se encuentra el lugar
        
    Example:
        >>> lat, lon, tz = await get_coordinates("Alvaro Obregon, Mexico")
        >>> print(f"Lat: {lat}, Lon: {lon}, TZ: {tz}")
        Lat: 19.3889, Lon: -99.2222, TZ: America/Mexico_City
    """
    try:
        # Buscar coordenadas del lugar
        location = geolocator.geocode(lugar, timeout=10)
        
        if not location:
            raise ValueError(f"No se encontró el lugar: {lugar}")
        
        lat = location.latitude
        lon = location.longitude
        
        # Obtener zona horaria
        timezone_str = tf.timezone_at(lat=lat, lng=lon)
        
        if not timezone_str:
            # Fallback a UTC si no se encuentra zona horaria
            timezone_str = "UTC"
            logger.warning(f"No se encontró zona horaria para {lugar}, usando UTC")
        
        logger.info(f"Geocodificación exitosa: {lugar} -> ({lat}, {lon}, {timezone_str})")
        
        return lat, lon, timezone_str
        
    except Exception as e:
        logger.error(f"Error en geocodificación de '{lugar}': {str(e)}")
        raise ValueError(f"Error al geocodificar '{lugar}': {str(e)}")


async def get_coordinates_with_details(lugar: str) -> dict:
    """
    Obtiene coordenadas y detalles completos del lugar
    
    Args:
        lugar (str): Nombre del lugar
        
    Returns:
        dict: {
            'latitude': float,
            'longitude': float,
            'timezone': str,
            'display_name': str,
            'country': str,
            'city': str
        }
    """
    try:
        location = geolocator.geocode(lugar, timeout=10, addressdetails=True)
        
        if not location:
            raise ValueError(f"No se encontró el lugar: {lugar}")
        
        lat = location.latitude
        lon = location.longitude
        timezone_str = tf.timezone_at(lat=lat, lng=lon) or "UTC"
        
        # Extraer detalles de la dirección
        address = location.raw.get('address', {})
        
        return {
            'latitude': lat,
            'longitude': lon,
            'timezone': timezone_str,
            'display_name': location.address,
            'country': address.get('country', ''),
            'city': address.get('city') or address.get('town') or address.get('village', ''),
            'state': address.get('state', ''),
        }
        
    except Exception as e:
        logger.error(f"Error al obtener detalles de '{lugar}': {str(e)}")
        raise ValueError(f"Error al obtener detalles de '{lugar}': {str(e)}")


def validate_coordinates(lat: float, lon: float) -> bool:
    """
    Valida que las coordenadas estén en el rango correcto
    
    Args:
        lat (float): Latitud (-90 a 90)
        lon (float): Longitud (-180 a 180)
        
    Returns:
        bool: True si son válidas
    """
    return -90 <= lat <= 90 and -180 <= lon <= 180
