"""
Script para poblar la base de datos con datos iniciales
"""
import csv
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Agregar el directorio backend al path
backend_dir = Path(__file__).parent.parent
sys.path.append(str(backend_dir))

# Cargar variables de entorno explícitamente con override=True
load_dotenv(backend_dir / '.env', override=True)

from sqlalchemy.orm import Session
from config.database import SessionLocal, engine, Base
from models.tarot import TarotCard
from models.astro import Planet, Sign, House, Aspect, Interpretation

# Crear todas las tablas
Base.metadata.create_all(bind=engine)


def normalize_image_name(nombre: str, card_id: str) -> str:
    """
    Normaliza el nombre de la carta para obtener el nombre del archivo de imagen
    """
    # Mapeo especial para cartas de corte
    if "Paje" in nombre or "Page" in nombre or "PO" in card_id or "PB" in card_id or "PE" in card_id or "PC" in card_id:
        palo = nombre.split("de")[-1].strip().lower()
        return f"page_de_{palo}.jpg"
    elif "Caballero" in nombre or "CO" in card_id or "CB" in card_id or "CE" in card_id or "CC" in card_id:
        palo = nombre.split("de")[-1].strip().lower()
        return f"caballero_de_{palo}.jpg"
    elif "Reina" in nombre or "RO" in card_id or "RB" in card_id or "RE" in card_id or "RC" in card_id:
        palo = nombre.split("de")[-1].strip().lower()
        return f"reina_de_{palo}.jpg"
    elif "Rey" in nombre and "ReyO" in card_id:
        return "rey_de_oros.jpg"
    elif "Rey" in nombre and "ReyB" in card_id:
        return "rey_de_bastos.jpg"
    elif "Rey" in nombre and "ReyE" in card_id:
        return "rey_de_espadas.jpg"
    elif "Rey" in nombre and ("ReyC" in card_id or "RCyC" in card_id):
        return "rey_de_copas.jpg"
    
    # Normalización general
    normalized = nombre.lower()
    normalized = normalized.replace(" ", "_")
    normalized = normalized.replace("á", "a").replace("é", "e").replace("í", "i")
    normalized = normalized.replace("ó", "o").replace("ú", "u").replace("ñ", "n")
    return f"{normalized}.jpg"


def determine_card_type(card_id: str, nombre: str) -> str:
    """
    Determina el tipo de carta basado en el ID y nombre
    """
    # Arcanos Mayores (0, I, II, ..., XXI)
    mayores_ids = ["0", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", 
                   "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI"]
    if card_id in mayores_ids:
        return "mayores"
    
    # Arcanos Menores por palo
    if "O" in card_id or "Oro" in nombre:
        return "oros"
    elif "B" in card_id or "Basto" in nombre:
        return "bastos"
    elif "E" in card_id or "Espada" in nombre:
        return "espadas"
    elif "C" in card_id or "Copa" in nombre:
        return "copas"
    
    return "mayores"  # Por defecto


def seed_tarot_cards(db: Session):
    """
    Poblar tabla de cartas del tarot desde el CSV
    """
    csv_path = backend_dir.parent / "Rider_Waite_Cards.csv"
    
    if not csv_path.exists():
        print(f"❌ No se encontró el archivo CSV en: {csv_path}")
        return
    
    print(f"📖 Leyendo cartas desde: {csv_path}")
    
    # Verificar si ya existen cartas
    existing_count = db.query(TarotCard).count()
    if existing_count > 0:
        print(f"⚠️  Ya existen {existing_count} cartas en la base de datos. Saltando...")
        return
    
    cards_added = 0
    with open(csv_path, 'r', encoding='utf-8-sig') as file:
        csv_reader = csv.DictReader(file)
        
        for row in csv_reader:
            card = TarotCard(
                card_id=row['ID_Card'],
                nombre=row['Carta'],
                significado_general=row['Significado_General'],
                palabras_clave_positivas=row['Palabras_Clave_Positivas'],
                palabras_clave_negativas=row['Palabras_Clave_Negativas'],
                energia_dia=row['Energia_Dia'],
                mejor_actitud=row['Mejor_Actitud'],
                tipo=determine_card_type(row['ID_Card'], row['Carta']),
                imagen_url=normalize_image_name(row['Carta'], row['ID_Card'])
            )
            db.add(card)
            cards_added += 1
    
    db.commit()
    print(f"✅ {cards_added} cartas del tarot agregadas a la base de datos")


def seed_astro_planets(db: Session):
    """
    Poblar tabla de planetas astrológicos
    """
    # Verificar si ya existen planetas
    if db.query(Planet).count() > 0:
        print("⚠️  Planetas ya existen en la base de datos. Saltando...")
        return
    
    planets_data = [
        {
            "nombre": "Sol",
            "glifo": "☉",
            "significado_general": "Representa la identidad, el ego, la vitalidad y la expresión del yo. Es el núcleo de la personalidad.",
            "palabras_clave": "Identidad, Ego, Vitalidad, Creatividad, Voluntad",
            "elemento": "Fuego"
        },
        {
            "nombre": "Luna",
            "glifo": "☽",
            "significado_general": "Simboliza las emociones, el subconsciente, los instintos y el lado femenino. Rige las reacciones emocionales.",
            "palabras_clave": "Emociones, Instintos, Memoria, Nutrición, Receptividad",
            "elemento": "Agua"
        },
        {
            "nombre": "Mercurio",
            "glifo": "☿",
            "significado_general": "Rige la comunicación, el pensamiento, la lógica y el aprendizaje. Planeta de la mente y el intelecto.",
            "palabras_clave": "Comunicación, Intelecto, Adaptabilidad, Comercio, Juventud",
            "elemento": "Aire"
        },
        {
            "nombre": "Venus",
            "glifo": "♀",
            "significado_general": "Representa el amor, la belleza, la armonía, las relaciones y el placer. Planeta del afecto y los valores.",
            "palabras_clave": "Amor, Belleza, Armonía, Placer, Valores, Arte",
            "elemento": "Tierra/Aire"
        },
        {
            "nombre": "Marte",
            "glifo": "♂",
            "significado_general": "Simboliza la acción, la energía, el deseo y la agresión. Planeta de la voluntad y la pasión.",
            "palabras_clave": "Acción, Energía, Deseo, Coraje, Agresión, Impulso",
            "elemento": "Fuego"
        },
        {
            "nombre": "Júpiter",
            "glifo": "♃",
            "significado_general": "Representa la expansión, la abundancia, la sabiduría y la filosofía. Planeta de la suerte y el crecimiento.",
            "palabras_clave": "Expansión, Abundancia, Optimismo, Sabiduría, Fe, Generosidad",
            "elemento": "Fuego"
        },
        {
            "nombre": "Saturno",
            "glifo": "♄",
            "significado_general": "Simboliza la estructura, la disciplina, la responsabilidad y las limitaciones. Planeta del karma y las lecciones.",
            "palabras_clave": "Disciplina, Responsabilidad, Límites, Tiempo, Madurez, Karma",
            "elemento": "Tierra"
        },
        {
            "nombre": "Urano",
            "glifo": "♅",
            "significado_general": "Representa la originalidad, la innovación, los cambios repentinos y la libertad. Planeta de la revolución.",
            "palabras_clave": "Innovación, Libertad, Rebelión, Originalidad, Cambios, Tecnología",
            "elemento": "Aire"
        },
        {
            "nombre": "Neptuno",
            "glifo": "♆",
            "significado_general": "Simboliza la espiritualidad, la intuición, los sueños y la ilusión. Planeta de la disolución y lo místico.",
            "palabras_clave": "Espiritualidad, Intuición, Compasión, Ilusión, Mística, Inspiración",
            "elemento": "Agua"
        },
        {
            "nombre": "Plutón",
            "glifo": "♇",
            "significado_general": "Representa la transformación, el poder, la muerte y el renacimiento. Planeta de lo profundo y lo oculto.",
            "palabras_clave": "Transformación, Poder, Regeneración, Muerte, Renacimiento, Lo oculto",
            "elemento": "Agua"
        }
    ]
    
    for planet_data in planets_data:
        planet = Planet(**planet_data)
        db.add(planet)
    
    db.commit()
    print(f"✅ {len(planets_data)} planetas agregados a la base de datos")


def seed_astro_signs(db: Session):
    """
    Poblar tabla de signos zodiacales
    """
    # Verificar si ya existen signos
    if db.query(Sign).count() > 0:
        print("⚠️  Signos ya existen en la base de datos. Saltando...")
        return
    
    signs_data = [
        {"nombre": "Aries", "glifo": "♈", "elemento": "Fuego", "modalidad": "Cardinal", "planeta_regente": "Marte",
         "significado_general": "El pionero del zodíaco. Energía, iniciativa y valentía.",
         "palabras_clave": "Iniciativa, Coraje, Independencia, Impulsividad, Liderazgo"},
        
        {"nombre": "Tauro", "glifo": "♉", "elemento": "Tierra", "modalidad": "Fijo", "planeta_regente": "Venus",
         "significado_general": "Estabilidad y sensualidad. Conexión con lo material y la naturaleza.",
         "palabras_clave": "Estabilidad, Paciencia, Sensualidad, Posesividad, Persistencia"},
        
        {"nombre": "Géminis", "glifo": "♊", "elemento": "Aire", "modalidad": "Mutable", "planeta_regente": "Mercurio",
         "significado_general": "Comunicación y dualidad. Mente ágil y curiosidad insaciable.",
         "palabras_clave": "Comunicación, Curiosidad, Versatilidad, Dualidad, Intelectualidad"},
        
        {"nombre": "Cáncer", "glifo": "♋", "elemento": "Agua", "modalidad": "Cardinal", "planeta_regente": "Luna",
         "significado_general": "Emocionalidad y nutrición. Conexión profunda con el hogar y la familia.",
         "palabras_clave": "Sensibilidad, Protección, Familia, Emocionalidad, Intuición"},
        
        {"nombre": "Leo", "glifo": "♌", "elemento": "Fuego", "modalidad": "Fijo", "planeta_regente": "Sol",
         "significado_general": "Creatividad y expresión personal. Calidez y generosidad radiante.",
         "palabras_clave": "Creatividad, Generosidad, Orgullo, Liderazgo, Drama"},
        
        {"nombre": "Virgo", "glifo": "♍", "elemento": "Tierra", "modalidad": "Mutable", "planeta_regente": "Mercurio",
         "significado_general": "Análisis y perfeccionismo. Servicio y atención al detalle.",
         "palabras_clave": "Análisis, Perfeccionismo, Servicio, Crítica, Eficiencia"},
        
        {"nombre": "Libra", "glifo": "♎", "elemento": "Aire", "modalidad": "Cardinal", "planeta_regente": "Venus",
         "significado_general": "Equilibrio y armonía. Búsqueda de justicia y belleza.",
         "palabras_clave": "Equilibrio, Armonía, Justicia, Sociabilidad, Indecisión"},
        
        {"nombre": "Escorpio", "glifo": "♏", "elemento": "Agua", "modalidad": "Fijo", "planeta_regente": "Plutón",
         "significado_general": "Intensidad y transformación. Profundidad emocional y regeneración.",
         "palabras_clave": "Intensidad, Transformación, Pasión, Misterio, Poder"},
        
        {"nombre": "Sagitario", "glifo": "♐", "elemento": "Fuego", "modalidad": "Mutable", "planeta_regente": "Júpiter",
         "significado_general": "Expansión y filosofía. Búsqueda de verdad y aventura.",
         "palabras_clave": "Optimismo, Filosofía, Aventura, Expansión, Libertad"},
        
        {"nombre": "Capricornio", "glifo": "♑", "elemento": "Tierra", "modalidad": "Cardinal", "planeta_regente": "Saturno",
         "significado_general": "Ambición y estructura. Responsabilidad y logros a largo plazo.",
         "palabras_clave": "Ambición, Disciplina, Responsabilidad, Estructura, Tradición"},
        
        {"nombre": "Acuario", "glifo": "♒", "elemento": "Aire", "modalidad": "Fijo", "planeta_regente": "Urano",
         "significado_general": "Innovación y humanitarismo. Originalidad y visión de futuro.",
         "palabras_clave": "Originalidad, Humanitarismo, Independencia, Rebelión, Visión"},
        
        {"nombre": "Piscis", "glifo": "♓", "elemento": "Agua", "modalidad": "Mutable", "planeta_regente": "Neptuno",
         "significado_general": "Espiritualidad y compasión. Conexión con lo trascendente.",
         "palabras_clave": "Compasión, Intuición, Espiritualidad, Imaginación, Empatía"}
    ]
    
    for sign_data in signs_data:
        sign = Sign(**sign_data)
        db.add(sign)
    
    db.commit()
    print(f"✅ {len(signs_data)} signos zodiacales agregados a la base de datos")


def seed_astro_houses(db: Session):
    """
    Poblar tabla de casas astrológicas
    """
    # Verificar si ya existen casas
    if db.query(House).count() > 0:
        print("⚠️  Casas ya existen en la base de datos. Saltando...")
        return
    
    houses_data = [
        {"numero": 1, "nombre": "Casa del Yo", "area_vida": "Identidad, Personalidad, Apariencia Física",
         "significado_general": "El Ascendente. Representa cómo te presentas al mundo y tu enfoque hacia la vida."},
        {"numero": 2, "nombre": "Casa de los Recursos", "area_vida": "Finanzas, Valores, Posesiones Materiales",
         "significado_general": "Tus recursos personales, finanzas, autoestima y lo que valoras."},
        {"numero": 3, "nombre": "Casa de la Comunicación", "area_vida": "Comunicación, Hermanos, Entorno Cercano",
         "significado_general": "Comunicación, aprendizaje, hermanos, vecinos y viajes cortos."},
        {"numero": 4, "nombre": "Casa del Hogar", "area_vida": "Hogar, Familia, Raíces, Fin de la Vida",
         "significado_general": "El hogar, la familia, las raíces y la base emocional."},
        {"numero": 5, "nombre": "Casa del Placer", "area_vida": "Creatividad, Romance, Hijos, Diversión",
         "significado_general": "Creatividad, romance, hijos, diversión y autoexpresión."},
        {"numero": 6, "nombre": "Casa del Servicio", "area_vida": "Trabajo, Salud, Rutinas, Servicio",
         "significado_general": "Trabajo diario, salud, rutinas, servicio y cuidado personal."},
        {"numero": 7, "nombre": "Casa de las Relaciones", "area_vida": "Matrimonio, Socios, Contratos",
         "significado_general": "Relaciones de pareja, matrimonio, socios y contratos."},
        {"numero": 8, "nombre": "Casa de la Transformación", "area_vida": "Transformación, Sexualidad, Recursos Compartidos",
         "significado_general": "Transformación, muerte y renacimiento, sexualidad, recursos compartidos."},
        {"numero": 9, "nombre": "Casa de la Filosofía", "area_vida": "Filosofía, Viajes Largos, Educación Superior",
         "significado_general": "Filosofía, educación superior, viajes largos, espiritualidad."},
        {"numero": 10, "nombre": "Casa de la Carrera", "area_vida": "Carrera, Status, Reputación Pública",
         "significado_general": "El Medio Cielo. Carrera, vocación, status social y reputación."},
        {"numero": 11, "nombre": "Casa de la Comunidad", "area_vida": "Amistades, Grupos, Sueños, Ideales",
         "significado_general": "Amistades, grupos, organizaciones, sueños y aspiraciones."},
        {"numero": 12, "nombre": "Casa del Inconsciente", "area_vida": "Espiritualidad, Karma, Lo Oculto",
         "significado_general": "El inconsciente, karma, secretos, retiro espiritual y sanación."}
    ]
    
    for house_data in houses_data:
        house = House(**house_data)
        db.add(house)
    
    db.commit()
    print(f"✅ {len(houses_data)} casas astrológicas agregadas a la base de datos")


def seed_astro_aspects(db: Session):
    """
    Poblar tabla de aspectos astrológicos
    """
    # Verificar si ya existen aspectos
    if db.query(Aspect).count() > 0:
        print("⚠️  Aspectos ya existen en la base de datos. Saltando...")
        return
    
    aspects_data = [
        {"nombre": "Conjunción", "grados": 0, "orbe_maximo": 8, "tipo": "neutro",
         "significado_general": "Unión de energías. Fusión poderosa que intensifica las características de los planetas involucrados.",
         "palabras_clave": "Fusión, Intensidad, Unión, Inicio, Potencial"},
        
        {"nombre": "Sextil", "grados": 60, "orbe_maximo": 6, "tipo": "armonico",
         "significado_general": "Oportunidad y cooperación. Presenta oportunidades para el crecimiento y la manifestación.",
         "palabras_clave": "Oportunidad, Cooperación, Talento, Facilidad, Comunicación"},
        
        {"nombre": "Cuadratura", "grados": 90, "orbe_maximo": 8, "tipo": "tensional",
         "significado_general": "Desafío y acción. Aspecto de tensión que genera crisis pero impulsa al crecimiento.",
         "palabras_clave": "Desafío, Tensión, Acción, Crisis, Crecimiento"},
        
        {"nombre": "Trígono", "grados": 120, "orbe_maximo": 8, "tipo": "armonico",
         "significado_general": "Armonía y fluidez. Indica un flujo fácil de energía y talentos naturales.",
         "palabras_clave": "Armonía, Fluidez, Talento, Facilidad, Suerte"},
        
        {"nombre": "Oposición", "grados": 180, "orbe_maximo": 8, "tipo": "tensional",
         "significado_general": "Tensión y polaridad. Representa un conflicto que busca equilibrio y conciencia.",
         "palabras_clave": "Tensión, Polaridad, Equilibrio, Conciencia, Proyección"},
        
        {"nombre": "Quincuncio", "grados": 150, "orbe_maximo": 3, "tipo": "tensional",
         "significado_general": "Ajuste y adaptación. Requiere ajustes constantes entre energías incompatibles.",
         "palabras_clave": "Ajuste, Adaptación, Incomodidad, Crecimiento, Servicio"},
        
        {"nombre": "Semicuadratura", "grados": 45, "orbe_maximo": 2, "tipo": "tensional",
         "significado_general": "Fricción menor. Aspecto menor que crea irritación y necesidad de acción.",
         "palabras_clave": "Fricción, Irritación, Acción, Ajuste, Desarrollo"}
    ]
    
    for aspect_data in aspects_data:
        aspect = Aspect(**aspect_data)
        db.add(aspect)
    
    db.commit()
    print(f"✅ {len(aspects_data)} aspectos astrológicos agregados a la base de datos")


def main():
    """
    Función principal para ejecutar todos los seeds
    """
    print("\n" + "="*60)
    print("🌟 INICIALIZANDO BASE DE DATOS - ASTROROSH")
    print("="*60 + "\n")
    
    # Crear sesión de base de datos
    db = SessionLocal()
    
    try:
        # Poblar todas las tablas
        seed_tarot_cards(db)
        seed_astro_planets(db)
        seed_astro_signs(db)
        seed_astro_houses(db)
        seed_astro_aspects(db)
        
        print("\n" + "="*60)
        print("✅ BASE DE DATOS INICIALIZADA CORRECTAMENTE")
        print("="*60)
        print("\n📊 Resumen:")
        print(f"   - Cartas de Tarot: {db.query(TarotCard).count()}")
        print(f"   - Planetas: {db.query(Planet).count()}")
        print(f"   - Signos: {db.query(Sign).count()}")
        print(f"   - Casas: {db.query(House).count()}")
        print(f"   - Aspectos: {db.query(Aspect).count()}")
        print("\n")
        
    except Exception as e:
        print(f"\n❌ Error al inicializar la base de datos: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    main()
