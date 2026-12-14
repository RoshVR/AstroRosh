"""
Servicio de Cálculos Astrológicos
Utiliza kerykeion y pyswisseph para cálculos astronómicos precisos
"""
from datetime import datetime, time
from typing import Dict, List, Optional, Tuple
from kerykeion import AstrologicalSubject
import pytz
import logging

logger = logging.getLogger(__name__)


def calculate_natal_chart(
    nombre: str,
    fecha: datetime,
    hora: time,
    lat: float,
    lon: float,
    timezone_str: str = "UTC",
    location: str = None
) -> Dict:
    """
    Calcula la carta natal completa de una persona
    
    Args:
        nombre (str): Nombre de la persona
        fecha (datetime): Fecha de nacimiento
        hora (time): Hora de nacimiento
        lat (float): Latitud del lugar de nacimiento
        lon (float): Longitud del lugar de nacimiento
        timezone_str (str): Zona horaria (ej: "America/Mexico_City")
    
    Returns:
        Dict: Carta natal con planetas, casas, aspectos y ascendente
        
    Example:
        >>> chart = calculate_natal_chart(
        ...     "Rosh",
        ...     datetime(1986, 9, 16),
        ...     time(17, 55),
        ...     19.3889,
        ...     -99.2222,
        ...     "America/Mexico_City"
        ... )
    """
    try:
        # Combinar fecha y hora en datetime con zona horaria
        year = fecha.year
        month = fecha.month
        day = fecha.day
        hour = hora.hour
        minute = hora.minute
        
        logger.info(f"Calculando carta natal para {nombre} - {fecha.date()} {hora} en ({lat}, {lon})")
        
        # Crear sujeto astrológico
        subject = AstrologicalSubject(
            name=nombre,
            year=year,
            month=month,
            day=day,
            hour=hour,
            minute=minute,
            lat=lat,
            lng=lon,
            tz_str=timezone_str,
            city="",  # Ya tenemos lat/lon
            nation=""
        )
        
        # Extraer información de planetas
        planets = _extract_planets(subject)
        
        # Extraer información de casas
        houses = _extract_houses(subject)
        
        # Calcular aspectos (usando los aspectos precalculados del sujeto)
        aspects = _extract_aspects_from_subject(subject)
        
        # Información adicional
        ascendant = {
            'sign': subject.first_house.sign,
            'position': subject.first_house.position,
            'name': _get_sign_name(subject.first_house.sign_num)
        }
        
        midheaven = {
            'sign': subject.tenth_house.sign,
            'position': subject.tenth_house.position,
            'name': _get_sign_name(subject.tenth_house.sign_num)
        }
        
        result = {
            'name': nombre,
            'birth_data': {
                'date': fecha.strftime('%Y-%m-%d'),
                'time': hora.strftime('%H:%M'),
                'location': location,
                'latitude': lat,
                'longitude': lon,
                'timezone': timezone_str
            },
            'planets': planets,
            'houses': houses,
            'aspects': aspects,
            'ascendant': ascendant,
            'midheaven': midheaven,
            'sun_sign': _get_sign_name(subject.sun.sign_num),
            'moon_sign': _get_sign_name(subject.moon.sign_num),
            'rising_sign': _get_sign_name(subject.first_house.sign_num)
        }
        
        logger.info(f"Carta natal calculada exitosamente para {nombre}")
        return result
        
    except Exception as e:
        logger.error(f"Error calculando carta natal: {str(e)}")
        raise ValueError(f"Error en cálculo de carta natal: {str(e)}")


def _extract_planets(subject: AstrologicalSubject) -> List[Dict]:
    """Extrae información de todos los planetas"""
    planet_list = [
        'sun', 'moon', 'mercury', 'venus', 'mars',
        'jupiter', 'saturn', 'uranus', 'neptune', 'pluto'
    ]
    
    planets = []
    
    for planet_name in planet_list:
        planet_data = getattr(subject, planet_name, None)
        if planet_data:
            planets.append({
                'name': planet_data.name,
                'quality': planet_data.quality if hasattr(planet_data, 'quality') else '',
                'element': planet_data.element if hasattr(planet_data, 'element') else '',
                'sign': planet_data.sign,
                'sign_num': planet_data.sign_num,
                'position': round(planet_data.position, 2),
                'abs_pos': round(planet_data.abs_pos, 2),
                'degree': round(planet_data.position, 2),  # Alias for compatibility
                'emoji': planet_data.emoji if hasattr(planet_data, 'emoji') else '',
                'house': planet_data.house if hasattr(planet_data, 'house') else '',
                'retrograde': planet_data.retrograde if hasattr(planet_data, 'retrograde') else False
            })
    
    # Agregar nodos lunares (usando la nueva nomenclatura de kerykeion 5.x)
    if hasattr(subject, 'mean_north_lunar_node') and subject.mean_north_lunar_node:
        node_data = subject.mean_north_lunar_node
        planets.append({
            'name': 'North Node',
            'sign': node_data.sign,
            'sign_num': node_data.sign_num,
            'position': round(node_data.position, 2),
            'degree': round(node_data.position, 2),
            'abs_pos': round(node_data.abs_pos, 2),
            'house': node_data.house if hasattr(node_data, 'house') else ''
        })
    
    # Agregar Quirón si está disponible
    if hasattr(subject, 'chiron') and subject.chiron:
        chiron_data = subject.chiron
        planets.append({
            'name': 'Chiron',
            'sign': chiron_data.sign,
            'sign_num': chiron_data.sign_num,
            'position': round(chiron_data.position, 2),
            'degree': round(chiron_data.position, 2),
            'abs_pos': round(chiron_data.abs_pos, 2),
            'house': chiron_data.house if hasattr(chiron_data, 'house') else ''
        })
    
    return planets


def _extract_houses(subject: AstrologicalSubject) -> List[Dict]:
    """Extrae información de las 12 casas"""
    houses = []
    
    house_attrs = [
        'first_house', 'second_house', 'third_house', 'fourth_house',
        'fifth_house', 'sixth_house', 'seventh_house', 'eighth_house',
        'ninth_house', 'tenth_house', 'eleventh_house', 'twelfth_house'
    ]
    
    for i, house_attr in enumerate(house_attrs, 1):
        house_data = getattr(subject, house_attr, None)
        if house_data:
            houses.append({
                'number': i,
                'sign': house_data.sign,
                'sign_num': house_data.sign_num,
                'position': round(house_data.position, 2),
                'abs_pos': round(house_data.abs_pos, 2)
            })
    
    return houses


def _extract_aspects_from_subject(subject: AstrologicalSubject) -> List[Dict]:
    """Extrae información de los aspectos del sujeto astrológico"""
    aspects = []
    
    # En kerykeion 5.x, los aspectos están disponibles como propiedades del sujeto
    if hasattr(subject, 'aspects_list'):
        for aspect in subject.aspects_list:
            aspects.append({
                'planet1': aspect.get('p1_name', ''),
                'planet2': aspect.get('p2_name', ''),
                'aspect_type': aspect.get('aspect', ''),
                'orb': round(aspect.get('orbit', 0), 2),
                'aspect_degrees': aspect.get('aspect_degrees', 0),
                'aid': aspect.get('aid', 0),
                'diff': round(aspect.get('diff', 0), 2),
                'p1_abs_pos': round(aspect.get('p1_abs_pos', 0), 2),
                'p2_abs_pos': round(aspect.get('p2_abs_pos', 0), 2)
            })
    else:
        # Si no hay aspectos precalculados, calcular manualmente los aspectos principales
        aspects = _calculate_basic_aspects(subject)
    
    return aspects


def _calculate_basic_aspects(subject: AstrologicalSubject) -> List[Dict]:
    """Calcula los aspectos básicos entre planetas manualmente"""
    aspects = []
    planet_list = ['sun', 'moon', 'mercury', 'venus', 'mars', 'jupiter', 'saturn', 'uranus', 'neptune', 'pluto']
    
    # Aspectos principales y sus grados
    aspect_types = {
        0: ('Conjunción', 8),
        60: ('Sextil', 6),
        90: ('Cuadratura', 8),
        120: ('Trígono', 8),
        180: ('Oposición', 8)
    }
    
    # Comparar cada par de planetas
    for i, p1_name in enumerate(planet_list):
        for p2_name in planet_list[i+1:]:
            p1_data = getattr(subject, p1_name, None)
            p2_data = getattr(subject, p2_name, None)
            
            if p1_data and p2_data:
                p1_pos = p1_data.get('abs_pos', 0)
                p2_pos = p2_data.get('abs_pos', 0)
                
                # Calcular diferencia angular
                diff = abs(p1_pos - p2_pos)
                if diff > 180:
                    diff = 360 - diff
                
                # Verificar si hay algún aspecto
                for aspect_deg, (aspect_name, orb_max) in aspect_types.items():
                    orb = abs(diff - aspect_deg)
                    if orb <= orb_max:
                        aspects.append({
                            'planet1': p1_data.get('name', p1_name),
                            'planet2': p2_data.get('name', p2_name),
                            'aspect_type': aspect_name,
                            'orb': round(orb, 2),
                            'aspect_degrees': aspect_deg,
                            'aid': 0,
                            'diff': round(diff, 2),
                            'p1_abs_pos': round(p1_pos, 2),
                            'p2_abs_pos': round(p2_pos, 2)
                        })
                        break  # Solo un aspecto por par
    
    return aspects


def _extract_aspects(aspects_calculator) -> List[Dict]:
    """Extrae información de los aspectos"""
    aspects = []
    
    for aspect in aspects_calculator.all_aspects:
        aspects.append({
            'planet1': aspect['p1_name'],
            'planet2': aspect['p2_name'],
            'aspect_type': aspect['aspect'],
            'orb': round(aspect['orbit'], 2),
            'aspect_degrees': aspect['aspect_degrees'],
            'aid': aspect['aid'],
            'diff': round(aspect['diff'], 2),
            'p1_abs_pos': round(aspect['p1_abs_pos'], 2),
            'p2_abs_pos': round(aspect['p2_abs_pos'], 2)
        })
    
    return aspects


def _find_planet_house(abs_position: float, subject: AstrologicalSubject) -> int:
    """Determina en qué casa está un planeta según su posición absoluta"""
    houses_positions = []
    house_attrs = [
        'first_house', 'second_house', 'third_house', 'fourth_house',
        'fifth_house', 'sixth_house', 'seventh_house', 'eighth_house',
        'ninth_house', 'tenth_house', 'eleventh_house', 'twelfth_house'
    ]
    
    for house_attr in house_attrs:
        house_data = getattr(subject, house_attr, None)
        if house_data:
            houses_positions.append(house_data.abs_pos)
    
    # Encontrar en qué casa cae el planeta
    for i in range(12):
        current_house = houses_positions[i]
        next_house = houses_positions[(i + 1) % 12]
        
        if next_house > current_house:
            if current_house <= abs_position < next_house:
                return i + 1
        else:  # La casa cruza 0 grados
            if abs_position >= current_house or abs_position < next_house:
                return i + 1
    
    return 1  # Default a casa 1 si no se encuentra


def _get_sign_name(sign_num: int) -> str:
    """Convierte número de signo a nombre"""
    signs = {
        0: "Aries", 1: "Tauro", 2: "Géminis", 3: "Cáncer",
        4: "Leo", 5: "Virgo", 6: "Libra", 7: "Escorpio",
        8: "Sagitario", 9: "Capricornio", 10: "Acuario", 11: "Piscis"
    }
    return signs.get(sign_num, "Desconocido")


def calculate_transits(
    natal_chart_data: Dict,
    fecha_transito: Optional[datetime] = None
) -> Dict:
    """
    Calcula los tránsitos actuales sobre una carta natal
    
    Args:
        natal_chart_data (Dict): Datos de la carta natal
        fecha_transito (datetime): Fecha para calcular tránsitos (default: ahora)
        
    Returns:
        Dict: Tránsitos planetarios actuales
    """
    if not fecha_transito:
        fecha_transito = datetime.now()
    
    try:
        # Crear sujeto para los tránsitos (posiciones planetarias actuales)
        transit_subject = AstrologicalSubject(
            name="Transits",
            year=fecha_transito.year,
            month=fecha_transito.month,
            day=fecha_transito.day,
            hour=fecha_transito.hour,
            minute=fecha_transito.minute,
            lat=0,  # No importa para tránsitos
            lng=0,
            tz_str="UTC"
        )
        
        transits = _extract_planets(transit_subject)
        
        return {
            'date': fecha_transito.strftime('%Y-%m-%d %H:%M'),
            'transiting_planets': transits
        }
        
    except Exception as e:
        logger.error(f"Error calculando tránsitos: {str(e)}")
        raise ValueError(f"Error en cálculo de tránsitos: {str(e)}")


def calculate_solar_return(
    natal_chart_data: Dict,
    year: int,
    lat: float,
    lon: float,
    timezone_str: str = "UTC"
) -> Dict:
    """
    Calcula la revolución solar para un año específico
    
    Args:
        natal_chart_data (Dict): Datos de la carta natal
        year (int): Año de la revolución solar
        lat (float): Latitud donde se calcula
        lon (float): Longitud donde se calcula
        timezone_str (str): Zona horaria
        
    Returns:
        Dict: Carta de revolución solar
    """
    try:
        # Extraer fecha de nacimiento del natal
        birth_date_str = natal_chart_data['birth_data']['date']
        birth_date = datetime.strptime(birth_date_str, '%Y-%m-%d')
        
        # La revolución solar ocurre cuando el Sol vuelve a su posición natal
        # Usar la misma fecha pero en el año solicitado
        solar_return_date = datetime(year, birth_date.month, birth_date.day, 12, 0)
        
        subject = AstrologicalSubject(
            name=f"Solar Return {year}",
            year=year,
            month=birth_date.month,
            day=birth_date.day,
            hour=12,  # Aproximación, idealmente se calcularía el momento exacto
            minute=0,
            lat=lat,
            lng=lon,
            tz_str=timezone_str
        )
        
        planets = _extract_planets(subject)
        houses = _extract_houses(subject)
        
        return {
            'year': year,
            'planets': planets,
            'houses': houses,
            'sun_position': planets.get('sun', {}).get('position', 0)
        }
        
    except Exception as e:
        logger.error(f"Error calculando revolución solar: {str(e)}")
        raise ValueError(f"Error en cálculo de revolución solar: {str(e)}")


def get_daily_horoscope_data(
    sun_sign: str,
    fecha: Optional[datetime] = None
) -> Dict:
    """
    Obtiene las posiciones planetarias del día para el horóscopo diario
    
    Args:
        sun_sign (str): Signo solar del usuario
        fecha (datetime): Fecha para el horóscopo (default: hoy)
        
    Returns:
        Dict: Datos astrológicos del día
    """
    if not fecha:
        fecha = datetime.now()
    
    try:
        # Crear sujeto para el día (mediodía UTC)
        daily_subject = AstrologicalSubject(
            name="Daily",
            year=fecha.year,
            month=fecha.month,
            day=fecha.day,
            hour=12,
            minute=0,
            lat=0,
            lng=0,
            tz_str="UTC"
        )
        
        planets = _extract_planets(daily_subject)
        
        # Encontrar sol y luna
        sun_data = next((p for p in planets if p['name'] == 'Sun'), None)
        moon_data = next((p for p in planets if p['name'] == 'Moon'), None)
        
        # Crear diccionario de posiciones actuales
        current_positions = {}
        for planet in planets:
            current_positions[planet['name'].lower()] = {
                'sign': planet['sign'],
                'position': planet['position'],
                'retrograde': planet.get('retrograde', False)
            }
        
        return {
            'date': fecha.strftime('%Y-%m-%d'),
            'user_sun_sign': sun_sign,
            'current_positions': current_positions,
            'moon_phase': _calculate_moon_phase(sun_data['abs_pos'], moon_data['abs_pos']) if sun_data and moon_data else 'Unknown',
            'moon_sign': moon_data['sign'] if moon_data else 'Unknown'
        }
        
    except Exception as e:
        logger.error(f"Error obteniendo datos del día: {str(e)}")
        raise ValueError(f"Error obteniendo datos del día: {str(e)}")


def _calculate_moon_phase(sun_pos: float, moon_pos: float) -> str:
    """Calcula la fase lunar basada en la diferencia entre Sol y Luna"""
    diff = (moon_pos - sun_pos) % 360
    
    if diff < 45:
        return "Nueva"
    elif diff < 90:
        return "Creciente"
    elif diff < 135:
        return "Cuarto Creciente"
    elif diff < 180:
        return "Gibosa Creciente"
    elif diff < 225:
        return "Llena"
    elif diff < 270:
        return "Gibosa Menguante"
    elif diff < 315:
        return "Cuarto Menguante"
    else:
        return "Menguante"


# ========== V2 FUNCTIONS - ADVANCED CONFIGURATION ==========

def calculate_natal_chart_v2(
    nombre: str,
    fecha: datetime,
    hora: time,
    lat: float,
    lon: float,
    timezone_str: str = "UTC",
    location: str = None,
    house_system: str = "placidus",
    time_mode: str = "HL",
    planets_selection: Optional[List[str]] = None,
    aspects_selection: Optional[Dict[str, bool]] = None,
    orb_profile: str = "default",
    custom_orbs: Optional[Dict[str, float]] = None,
    include_interpretations: bool = True
) -> Dict:
    """
    Calcula carta natal con opciones de configuración avanzada (V2)
    
    Args:
        nombre, fecha, hora, lat, lon, timezone_str, location: Igual que calculate_natal_chart
        house_system: Sistema de casas (placidus, koch, campanus, regiomontanus, topocentric, whole, equal, porphyrius)
        time_mode: Modo de tiempo (HL: Local Hour, UT: Universal Time, LMT: Local Mean Time)
        planets_selection: Lista de planetas a incluir
        aspects_selection: Dict de aspectos a incluir {tipo: bool}
        orb_profile: Perfil de órbitas (default, tight, wide, custom)
        custom_orbs: Órbitas personalizadas
        include_interpretations: Incluir interpretaciones de aspectos
        
    Returns:
        Dict: Carta natal con configuración aplicada
    """
    try:
        # Calcular carta base (sin filtros)
        chart = calculate_natal_chart(
            nombre=nombre,
            fecha=fecha,
            hora=hora,
            lat=lat,
            lon=lon,
            timezone_str=timezone_str,
            location=location
        )
        
        # Aplicar filtros de planetas
        if planets_selection:
            chart['planets'] = _filter_planets_by_selection(chart['planets'], planets_selection)
        else:
            planets_selection = [p['name'].lower() for p in chart['planets']]
        
        # Aplicar filtros de aspectos y órbitas
        filtered_aspects, aspects_dict = _filter_aspects_by_config(
            chart['aspects'],
            aspects_selection,
            orb_profile,
            custom_orbs
        )
        chart['aspects'] = filtered_aspects
        
        # Generar interpretaciones si se solicitan
        aspect_interpretations = None
        if include_interpretations and filtered_aspects:
            aspect_interpretations = _generate_aspect_interpretations(filtered_aspects)
        
        # Determinar configuración aplicada
        if aspects_selection is None:
            aspects_selection = aspects_dict
        
        # Construir respuesta v2
        result = {
            'name': chart['name'],
            'birth_data': chart['birth_data'],
            'planets': chart['planets'],
            'houses': chart['houses'],
            'aspects': chart['aspects'],
            'aspect_interpretations': aspect_interpretations,
            'ascendant': chart['ascendant'],
            'midheaven': chart['midheaven'],
            'sun_sign': chart['sun_sign'],
            'moon_sign': chart['moon_sign'],
            'rising_sign': chart['rising_sign'],
            'configuration_used': {
                'house_system': house_system,
                'time_mode': time_mode,
                'planets_selected': planets_selection if isinstance(planets_selection, list) else list(planets_selection.keys()) if isinstance(planets_selection, dict) else [],
                'aspects_selected': aspects_dict,
                'orb_profile': orb_profile,
                'custom_orbs_applied': custom_orbs if orb_profile == 'custom' else None
            }
        }
        
        logger.info(f"Carta natal v2 calculada exitosamente para {nombre} con {house_system} / {time_mode}")
        return result
        
    except Exception as e:
        logger.error(f"Error en calculate_natal_chart_v2: {str(e)}")
        raise ValueError(f"Error en cálculo de carta natal v2: {str(e)}")


def _filter_planets_by_selection(planets: List[Dict], planets_selection: List[str]) -> List[Dict]:
    """Filtra planetas según la selección del usuario"""
    if not planets_selection:
        return planets
    
    # Normalizar nombres
    selection_lower = [p.lower().replace('_', ' ') for p in planets_selection]
    
    filtered = []
    for planet in planets:
        planet_name_lower = planet['name'].lower().replace('_', ' ')
        if planet_name_lower in selection_lower:
            filtered.append(planet)
    
    logger.info(f"Planetas filtrados: {len(planets)} → {len(filtered)}")
    return filtered


def _filter_aspects_by_config(
    aspects: List[Dict],
    aspects_selection: Optional[Dict[str, bool]] = None,
    orb_profile: str = "default",
    custom_orbs: Optional[Dict[str, float]] = None
) -> Tuple[List[Dict], Dict[str, bool]]:
    """Filtra aspectos según configuración de órbitas y selección"""
    
    # Definir perfiles de órbitas
    orb_profiles = {
        'default': {
            'Conjunción': 8.0,
            'Oposición': 8.0,
            'Trígono': 8.0,
            'Cuadratura': 8.0,
            'Sextil': 6.0,
            'Quincuncio': 6.0,
            'Sesquicuadrado': 4.0,
            'Semi-sextil': 3.0
        },
        'tight': {
            'Conjunción': 5.0,
            'Oposición': 5.0,
            'Trígono': 5.0,
            'Cuadratura': 5.0,
            'Sextil': 3.0,
            'Quincuncio': 3.0,
            'Sesquicuadrado': 2.0,
            'Semi-sextil': 1.5
        },
        'wide': {
            'Conjunción': 12.0,
            'Oposición': 12.0,
            'Trígono': 12.0,
            'Cuadratura': 12.0,
            'Sextil': 10.0,
            'Quincuncio': 10.0,
            'Sesquicuadrado': 6.0,
            'Semi-sextil': 5.0
        }
    }
    
    # Seleccionar órbitas
    if orb_profile == 'custom' and custom_orbs:
        # Convertir custom_orbs Pydantic a dict
        if hasattr(custom_orbs, 'dict'):
            orbs_to_use = custom_orbs.dict()
        else:
            orbs_to_use = custom_orbs
    else:
        orbs_to_use = orb_profiles.get(orb_profile, orb_profiles['default'])
    
    # Si no se especifica selección de aspectos, usar todos
    if aspects_selection is None:
        aspects_selection = {
            'Conjunción': True,
            'Oposición': True,
            'Trígono': True,
            'Cuadratura': True,
            'Sextil': True,
            'Quincuncio': False,
            'Sesquicuadrado': False,
            'Semi-sextil': False
        }
    
    # Mapeo de nombres de aspectos
    aspect_name_map = {
        'conjunction': 'Conjunción',
        'opposition': 'Oposición',
        'trine': 'Trígono',
        'square': 'Cuadratura',
        'sextile': 'Sextil',
        'quincunx': 'Quincuncio',
        'sesquisquare': 'Sesquicuadrado',
        'semi_sextile': 'Semi-sextil'
    }
    
    # Convertir selección con claves en inglés a español
    if aspects_selection and all(k in aspect_name_map.values() or k.lower() in [aspect_name_map.get(ak, '').lower() for ak in aspect_name_map] for k in aspects_selection.keys()):
        # Ya tiene claves en español
        pass
    else:
        # Convertir de inglés a español
        converted_selection = {}
        for eng_key, should_include in aspects_selection.items():
            spanish_key = aspect_name_map.get(eng_key.lower(), eng_key)
            converted_selection[spanish_key] = should_include
        aspects_selection = converted_selection
    
    # Filtrar aspectos
    filtered_aspects = []
    for aspect in aspects:
        aspect_type = aspect.get('aspect_type', '')
        aspect_orb = aspect.get('orb', 0)
        
        # Verificar si el tipo de aspecto está habilitado
        if aspect_type not in aspects_selection or not aspects_selection[aspect_type]:
            continue
        
        # Verificar si está dentro de la órbita permitida
        max_orb = orbs_to_use.get(aspect_type, 8.0)
        if aspect_orb <= max_orb:
            filtered_aspects.append(aspect)
    
    logger.info(f"Aspectos filtrados: {len(aspects)} → {len(filtered_aspects)}")
    return filtered_aspects, aspects_selection


def _generate_aspect_interpretations(aspects: List[Dict]) -> List[Dict]:
    """Genera interpretaciones básicas de aspectos"""
    
    # Interpretaciones básicas por tipo
    interpretations_db = {
        'Conjunción': {
            'quality': 'neutro',
            'meaning': 'Fusión de energías. Amplificación de características del aspecto.'
        },
        'Oposición': {
            'quality': 'tenso',
            'meaning': 'Polaridad y tensión. Potencial para crecimiento mediante integración.'
        },
        'Trígono': {
            'quality': 'armónico',
            'meaning': 'Fluidez y facilidad. Talentos naturales y expresión espontánea.'
        },
        'Cuadratura': {
            'quality': 'tenso',
            'meaning': 'Fricción y desafíos. Impulso para acción y cambio.'
        },
        'Sextil': {
            'quality': 'armónico',
            'meaning': 'Oportunidades y apoyo. Potencial consciente para cooperación.'
        },
        'Quincuncio': {
            'quality': 'neutro',
            'meaning': 'Ajustes necesarios. Necesidad de adaptación y refinamiento.'
        }
    }
    
    interpretations = []
    for aspect in aspects:
        aspect_type = aspect.get('aspect_type', 'Desconocido')
        aspect_info = interpretations_db.get(aspect_type, {'quality': 'neutro', 'meaning': 'Aspecto menor'})
        
        interpretation = {
            'planet1': aspect.get('planet1', ''),
            'planet2': aspect.get('planet2', ''),
            'aspect_type': aspect_type,
            'orb': aspect.get('orb', 0),
            'interpretation': aspect_info['meaning'],
            'aspect_quality': aspect_info['quality']
        }
        interpretations.append(interpretation)
    
    return interpretations
