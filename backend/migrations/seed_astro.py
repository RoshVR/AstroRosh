"""
Script para poblar la base de datos con datos astrológicos base:
- 10 Planetas
- 12 Signos
- 12 Casas
- Aspectos principales
- Interpretaciones básicas
"""
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.database import SessionLocal, init_db
from models.astro import Planet, Sign, House, Aspect, Interpretation

# Datos de los planetas
PLANETS_DATA = [
    {"nombre": "Sol", "glifo": "☉", "elemento": "Fuego", "significado_general": "Representa la identidad, el ego, la vitalidad y la expresión del yo. Es el centro de la carta natal.", "palabras_clave": "Identidad, ego, vitalidad, autoexpresión, conciencia"},
    {"nombre": "Luna", "glifo": "☽", "elemento": "Agua", "significado_general": "Simboliza las emociones, el subconsciente, los instintos y el lado femenino. Representa las necesidades emocionales.", "palabras_clave": "Emociones, subconsciente, instintos, necesidades, nutrición"},
    {"nombre": "Mercurio", "glifo": "☿", "elemento": "Aire", "significado_general": "Rige la comunicación, el pensamiento, la lógica y el aprendizaje. Es el mensajero de los dioses.", "palabras_clave": "Comunicación, pensamiento, lógica, aprendizaje, intelecto"},
    {"nombre": "Venus", "glifo": "♀", "elemento": "Tierra", "significado_general": "Representa el amor, la belleza, la armonía, las relaciones y el placer. Muestra cómo damos y recibimos afecto.", "palabras_clave": "Amor, belleza, armonía, valores, placer"},
    {"nombre": "Marte", "glifo": "♂", "elemento": "Fuego", "significado_general": "Simboliza la acción, la energía, el deseo y la agresión. Representa cómo perseguimos lo que queremos.", "palabras_clave": "Acción, energía, deseo, agresión, voluntad"},
    {"nombre": "Júpiter", "glifo": "♃", "elemento": "Fuego", "significado_general": "Representa la expansión, la suerte, la filosofía y el crecimiento. Es el planeta de la abundancia y la sabiduría.", "palabras_clave": "Expansión, suerte, sabiduría, abundancia, optimismo"},
    {"nombre": "Saturno", "glifo": "♄", "elemento": "Tierra", "significado_general": "Simboliza la estructura, la disciplina, las limitaciones y el karma. Es el maestro y el constructor.", "palabras_clave": "Estructura, disciplina, responsabilidad, limitaciones, madurez"},
    {"nombre": "Urano", "glifo": "♅", "elemento": "Aire", "significado_general": "Representa la innovación, la originalidad, la libertad y los cambios repentinos. Es el planeta del despertar.", "palabras_clave": "Innovación, originalidad, libertad, cambios, rebelión"},
    {"nombre": "Neptuno", "glifo": "♆", "elemento": "Agua", "significado_general": "Simboliza la intuición, los sueños, la espiritualidad y la ilusión. Disuelve las fronteras entre lo real y lo imaginario.", "palabras_clave": "Intuición, sueños, espiritualidad, ilusión, compasión"},
    {"nombre": "Plutón", "glifo": "♇", "elemento": "Agua", "significado_general": "Representa la transformación, el poder, la muerte y el renacimiento. Es el planeta de las profundidades del alma.", "palabras_clave": "Transformación, poder, regeneración, profundidad, intensidad"}
]

# Datos de los signos
SIGNS_DATA = [
    {"nombre": "Aries", "glifo": "♈", "elemento": "Fuego", "modalidad": "Cardinal", "planeta_regente": "Marte", "significado_general": "Signo pionero y guerrero. Representa el inicio, la energía, la impulsividad y el liderazgo.", "palabras_clave": "Iniciativa, coraje, impulsividad, liderazgo, acción"},
    {"nombre": "Tauro", "glifo": "♉", "elemento": "Tierra", "modalidad": "Fijo", "planeta_regente": "Venus", "significado_general": "Signo de la estabilidad y los placeres sensoriales. Representa la paciencia, la persistencia y el amor por lo tangible.", "palabras_clave": "Estabilidad, sensualidad, paciencia, posesión, materialismo"},
    {"nombre": "Géminis", "glifo": "♊", "elemento": "Aire", "modalidad": "Mutable", "planeta_regente": "Mercurio", "significado_general": "Signo de la dualidad y la comunicación. Representa la curiosidad, la versatilidad y el intercambio de ideas.", "palabras_clave": "Comunicación, dualidad, curiosidad, versatilidad, intelecto"},
    {"nombre": "Cáncer", "glifo": "♋", "elemento": "Agua", "modalidad": "Cardinal", "planeta_regente": "Luna", "significado_general": "Signo protector y nutritivo. Representa las emociones, la familia, el hogar y la seguridad emocional.", "palabras_clave": "Emoción, nutrición, hogar, protección, sensibilidad"},
    {"nombre": "Leo", "glifo": "♌", "elemento": "Fuego", "modalidad": "Fijo", "planeta_regente": "Sol", "significado_general": "Signo del rey y la creatividad. Representa la autoexpresión, la generosidad, el orgullo y el drama.", "palabras_clave": "Creatividad, orgullo, generosidad, drama, liderazgo"},
    {"nombre": "Virgo", "glifo": "♍", "elemento": "Tierra", "modalidad": "Mutable", "planeta_regente": "Mercurio", "significado_general": "Signo del servicio y la perfección. Representa el análisis, la crítica, la salud y la dedicación.", "palabras_clave": "Análisis, servicio, perfección, salud, detalle"},
    {"nombre": "Libra", "glifo": "♎", "elemento": "Aire", "modalidad": "Cardinal", "planeta_regente": "Venus", "significado_general": "Signo del equilibrio y las relaciones. Representa la armonía, la justicia, la diplomacia y la estética.", "palabras_clave": "Equilibrio, armonía, relaciones, justicia, diplomacia"},
    {"nombre": "Escorpio", "glifo": "♏", "elemento": "Agua", "modalidad": "Fijo", "planeta_regente": "Plutón", "significado_general": "Signo de la intensidad y transformación. Representa el poder, la pasión, los secretos y la regeneración.", "palabras_clave": "Intensidad, transformación, poder, pasión, secretos"},
    {"nombre": "Sagitario", "glifo": "♐", "elemento": "Fuego", "modalidad": "Mutable", "planeta_regente": "Júpiter", "significado_general": "Signo del filósofo y el aventurero. Representa la expansión, la búsqueda de verdad, la libertad y el optimismo.", "palabras_clave": "Expansión, libertad, filosofía, aventura, optimismo"},
    {"nombre": "Capricornio", "glifo": "♑", "elemento": "Tierra", "modalidad": "Cardinal", "planeta_regente": "Saturno", "significado_general": "Signo del constructor y la ambición. Representa la disciplina, la responsabilidad, la tradición y el logro.", "palabras_clave": "Ambición, disciplina, responsabilidad, tradición, logro"},
    {"nombre": "Acuario", "glifo": "♒", "elemento": "Aire", "modalidad": "Fijo", "planeta_regente": "Urano", "significado_general": "Signo del innovador y humanitario. Representa la originalidad, la fraternidad, la rebeldía y el futuro.", "palabras_clave": "Innovación, originalidad, humanitarismo, rebeldía, futuro"},
    {"nombre": "Piscis", "glifo": "♓", "elemento": "Agua", "modalidad": "Mutable", "planeta_regente": "Neptuno", "significado_general": "Signo del místico y el soñador. Representa la compasión, la intuición, la imaginación y la trascendencia.", "palabras_clave": "Compasión, intuición, imaginación, trascendencia, misticismo"}
]

# Datos de las casas
HOUSES_DATA = [
    {"numero": 1, "nombre": "Casa de la Identidad", "area_vida": "Personalidad, apariencia física, enfoque vital", "significado_general": "Representa cómo te presentas al mundo, tu apariencia física y tu enfoque de la vida. Es el Ascendente."},
    {"numero": 2, "nombre": "Casa de los Recursos", "area_vida": "Finanzas personales, valores, talentos", "significado_general": "Simboliza tus recursos personales, tanto materiales como internos. Representa tus valores y cómo ganas dinero."},
    {"numero": 3, "nombre": "Casa de la Comunicación", "area_vida": "Comunicación, hermanos, entorno cercano, aprendizaje", "significado_general": "Rige la comunicación, el pensamiento, los hermanos, el entorno cercano y los viajes cortos."},
    {"numero": 4, "nombre": "Casa del Hogar", "area_vida": "Hogar, familia, raíces, vida privada", "significado_general": "Representa el hogar, la familia, las raíces, el padre/la madre y el final de la vida. Es el Fondo del Cielo (IC)."},
    {"numero": 5, "nombre": "Casa de la Creatividad", "area_vida": "Creatividad, romance, hijos, diversión", "significado_general": "Simboliza la creatividad, el romance, los hijos, el juego y la autoexpresión personal."},
    {"numero": 6, "nombre": "Casa del Servicio", "area_vida": "Trabajo diario, salud, rutinas, servicio", "significado_general": "Rige el trabajo cotidiano, la salud, las rutinas, el servicio a otros y las mascotas."},
    {"numero": 7, "nombre": "Casa de las Relaciones", "area_vida": "Pareja, asociaciones, contratos, otros", "significado_general": "Representa las relaciones de pareja, las asociaciones, los contratos y cómo te relacionas con los demás. Es el Descendente."},
    {"numero": 8, "nombre": "Casa de la Transformación", "area_vida": "Transformación, sexualidad, muerte, recursos compartidos", "significado_general": "Simboliza la transformación profunda, la sexualidad, la muerte, el renacimiento y los recursos compartidos."},
    {"numero": 9, "nombre": "Casa de la Filosofía", "area_vida": "Filosofía, viajes largos, educación superior, espiritualidad", "significado_general": "Rige la filosofía, los viajes largos, la educación superior, la religión y la búsqueda de significado."},
    {"numero": 10, "nombre": "Casa de la Carrera", "area_vida": "Carrera, reputación, vocación, logros públicos", "significado_general": "Representa la carrera, la vocación, la reputación pública y los logros. Es el Medio Cielo (MC)."},
    {"numero": 11, "nombre": "Casa de las Amistades", "area_vida": "Amistades, grupos, ideales, esperanzas", "significado_general": "Simboliza las amistades, los grupos, las esperanzas, los sueños y las causas humanitarias."},
    {"numero": 12, "nombre": "Casa del Inconsciente", "area_vida": "Subconsciente, secretos, karma, retiro", "significado_general": "Rige el subconsciente, los secretos, el karma, el retiro espiritual y lo que está oculto."}
]

# Datos de los aspectos
ASPECTS_DATA = [
    {"nombre": "Conjunción", "grados": 0, "orbe_maximo": 8, "tipo": "neutral", "significado_general": "Fusión de energías. Intensifica las características de los planetas involucrados.", "palabras_clave": "Fusión, intensidad, unión, inicio"},
    {"nombre": "Sextil", "grados": 60, "orbe_maximo": 6, "tipo": "armonico", "significado_general": "Oportunidad y cooperación. Presenta oportunidades para el crecimiento y la manifestación.", "palabras_clave": "Oportunidad, cooperación, talento, facilidad"},
    {"nombre": "Cuadratura", "grados": 90, "orbe_maximo": 8, "tipo": "tensional", "significado_general": "Tensión y desafío. Es un aspecto de tensión que genera crisis pero impulsa al crecimiento.", "palabras_clave": "Tensión, desafío, crisis, acción"},
    {"nombre": "Trígono", "grados": 120, "orbe_maximo": 8, "tipo": "armonico", "significado_general": "Armonía y fluidez. Indica un flujo fácil de energía y talentos naturales.", "palabras_clave": "Armonía, fluidez, talento, gracia"},
    {"nombre": "Oposición", "grados": 180, "orbe_maximo": 8, "tipo": "tensional", "significado_general": "Polaridad y tensión. Representa un conflicto que busca equilibrio y conciencia.", "palabras_clave": "Polaridad, tensión, equilibrio, conciencia"},
    {"nombre": "Quincuncio", "grados": 150, "orbe_maximo": 3, "tipo": "tensional", "significado_general": "Ajuste y adaptación. Requiere ajustes constantes y puede generar incomodidad.", "palabras_clave": "Ajuste, adaptación, incomodidad, crecimiento"}
]

def seed_planets(db):
    """Poblar tabla de planetas"""
    print("\n🪐 Poblando planetas...")
    added = 0
    for planet_data in PLANETS_DATA:
        existing = db.query(Planet).filter(Planet.nombre == planet_data["nombre"]).first()
        if not existing:
            planet = Planet(**planet_data)
            db.add(planet)
            added += 1
            print(f"  ✅ {planet.nombre} {planet.glifo}")
    db.commit()
    print(f"  📊 Total: {added} planetas agregados")

def seed_signs(db):
    """Poblar tabla de signos"""
    print("\n♈ Poblando signos zodiacales...")
    added = 0
    for sign_data in SIGNS_DATA:
        existing = db.query(Sign).filter(Sign.nombre == sign_data["nombre"]).first()
        if not existing:
            sign = Sign(**sign_data)
            db.add(sign)
            added += 1
            print(f"  ✅ {sign.nombre} {sign.glifo} - {sign.elemento}")
    db.commit()
    print(f"  📊 Total: {added} signos agregados")

def seed_houses(db):
    """Poblar tabla de casas"""
    print("\n🏠 Poblando casas astrológicas...")
    added = 0
    for house_data in HOUSES_DATA:
        existing = db.query(House).filter(House.numero == house_data["numero"]).first()
        if not existing:
            house = House(**house_data)
            db.add(house)
            added += 1
            print(f"  ✅ Casa {house.numero}: {house.nombre}")
    db.commit()
    print(f"  📊 Total: {added} casas agregadas")

def seed_aspects(db):
    """Poblar tabla de aspectos"""
    print("\n🔗 Poblando aspectos astrológicos...")
    added = 0
    for aspect_data in ASPECTS_DATA:
        existing = db.query(Aspect).filter(Aspect.nombre == aspect_data["nombre"]).first()
        if not existing:
            aspect = Aspect(**aspect_data)
            db.add(aspect)
            added += 1
            print(f"  ✅ {aspect.nombre} ({aspect.grados}°) - {aspect.tipo}")
    db.commit()
    print(f"  📊 Total: {added} aspectos agregados")

def seed_basic_interpretations(db):
    """Poblar interpretaciones básicas (Sol, Luna, Ascendente en cada signo)"""
    print("\n📖 Poblando interpretaciones básicas...")
    added = 0
    
    # Interpretaciones básicas del Sol en cada signo
    sol_interpretations = {
        "Aries": "Tu Sol en Aries te hace valiente, pionero y lleno de energía. Eres directo, impulsivo y un líder natural que no teme enfrentar desafíos.",
        "Tauro": "Tu Sol en Tauro te otorga estabilidad, paciencia y amor por los placeres sensoriales. Eres práctico, confiable y valoras la seguridad material.",
        "Géminis": "Tu Sol en Géminis te hace comunicativo, versátil y curioso. Eres adaptable, ingenioso y te encanta aprender y compartir información.",
        "Cáncer": "Tu Sol en Cáncer te da una naturaleza emocional, protectora y nutritiva. Eres sensible, intuitivo y valoras profundamente la familia y el hogar.",
        "Leo": "Tu Sol en Leo te otorga creatividad, generosidad y un espíritu dramático. Eres confiado, carismático y buscas brillar y ser reconocido.",
        "Virgo": "Tu Sol en Virgo te hace analítico, servicial y perfeccionista. Eres práctico, detallista y buscas la perfección en todo lo que haces.",
        "Libra": "Tu Sol en Libra te da un sentido innato de equilibrio, armonía y justicia. Eres diplomático, sociable y valoras las relaciones equilibradas.",
        "Escorpio": "Tu Sol en Escorpio te otorga intensidad, pasión y poder transformador. Eres profundo, magnético y buscas la verdad bajo la superficie.",
        "Sagitario": "Tu Sol en Sagitario te hace optimista, aventurero y filosófico. Eres expansivo, honesto y buscas el significado y la libertad.",
        "Capricornio": "Tu Sol en Capricornio te da ambición, disciplina y un sentido de responsabilidad. Eres trabajador, práctico y buscas el logro y el reconocimiento.",
        "Acuario": "Tu Sol en Acuario te hace original, independiente y humanitario. Eres innovador, progresista y valoras la libertad y la individualidad.",
        "Piscis": "Tu Sol en Piscis te otorga compasión, intuición e imaginación. Eres sensible, empático y conectas fácilmente con lo espiritual y lo artístico."
    }
    
    # Agregar interpretaciones del Sol
    for signo, interpretacion in sol_interpretations.items():
        existing = db.query(Interpretation).filter(
            Interpretation.planeta == "Sol",
            Interpretation.signo == signo
        ).first()
        if not existing:
            interp = Interpretation(
                tipo="planeta_en_signo",
                planeta="Sol",
                signo=signo,
                interpretacion=interpretacion
            )
            db.add(interp)
            added += 1
    
    db.commit()
    print(f"  📊 Total: {added} interpretaciones agregadas")

def seed_astro_data():
    """Función principal para poblar todos los datos astrológicos"""
    db = SessionLocal()
    
    try:
        seed_planets(db)
        seed_signs(db)
        seed_houses(db)
        seed_aspects(db)
        seed_basic_interpretations(db)
        
        print("\n✨ Datos astrológicos poblados exitosamente")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("🌟 Iniciando seed de datos astrológicos...")
    print("=" * 60)
    
    print("\n1️⃣ Verificando tablas...")
    init_db()
    
    print("\n2️⃣ Poblando datos astrológicos...")
    seed_astro_data()
    
    print("\n" + "=" * 60)
    print("✨ Proceso de seed astrológico completado")
