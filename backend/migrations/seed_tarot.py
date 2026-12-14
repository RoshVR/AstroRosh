"""
Script para poblar la base de datos con las 78 cartas del Tarot Rider-Waite
desde el archivo CSV
"""
import sys
import os
import csv
from pathlib import Path

# Agregar el directorio backend al path para importar los módulos
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.database import SessionLocal, init_db
from models.tarot import TarotCard

# Mapeo de nombres de cartas a nombres de archivos de imagen
IMAGEN_MAPPING = {
    "El Loco": "el_loco.jpg",
    "El Mago": "el_mago.jpg",
    "La Sacerdotisa": "la_sacerdotisa.jpg",
    "La Emperatriz": "la_emperatriz.jpg",
    "El Emperador": "el_emperador.jpg",
    "El Sumo Sacerdote": "el_sumo_sacerdote.jpg",
    "Los Enamorados": "los_enamorados.jpg",
    "El Carro": "el_carro.jpg",
    "La Justicia": "la_justicia.jpg",
    "El Ermitaño": "el_ermitano.jpg",
    "La Rueda de la Fortuna": "la_rueda_de_la_fortuna.jpg",
    "La Fuerza": "la_fuerza.jpg",
    "El Colgado": "el_colgado.jpg",
    "La Muerte": "la_muerte.jpg",
    "La Templanza": "la_templanza.jpg",
    "El Diablo": "el_diablo.jpg",
    "La Torre": "la_torre.jpg",
    "La Estrella": "la_estrella.jpg",
    "La Luna": "la_luna.jpg",
    "El Sol": "el_sol.jpg",
    "El Juicio": "el_juicio.jpg",
    "El Mundo": "el_mundo.jpg",
}

def normalizar_nombre_imagen(nombre: str, card_id: str) -> str:
    """
    Convierte el nombre de la carta al nombre del archivo de imagen
    """
    # Primero revisar si está en el mapeo manual
    if nombre in IMAGEN_MAPPING:
        return IMAGEN_MAPPING[nombre]
    
    # Para los arcanos menores
    # Normalizar el nombre: quitar tildes, convertir a minúsculas, reemplazar espacios
    nombre_normalizado = nombre.lower()
    nombre_normalizado = nombre_normalizado.replace("á", "a").replace("é", "e").replace("í", "i")
    nombre_normalizado = nombre_normalizado.replace("ó", "o").replace("ú", "u")
    nombre_normalizado = nombre_normalizado.replace(" ", "_")
    
    # Casos especiales para figuras de la corte
    if "paje" in nombre_normalizado:
        nombre_normalizado = nombre_normalizado.replace("paje", "page")
    
    return f"{nombre_normalizado}.jpg"

def determinar_tipo(card_id: str) -> str:
    """
    Determina el tipo de carta basándose en el card_id
    """
    # Arcanos Mayores (números romanos o dígitos 0-21)
    mayores_ids = ["0", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
                   "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI"]
    
    if card_id in mayores_ids:
        return "mayores"
    
    # Arcanos Menores
    if "O" in card_id or card_id in ["PO", "CO", "RO", "ReyO"]:
        return "oros"
    elif "B" in card_id or card_id in ["PB", "CB", "RB", "ReyB"]:
        return "bastos"
    elif "E" in card_id or card_id in ["PE", "CE", "RE", "ReyE"]:
        return "espadas"
    elif "C" in card_id or card_id in ["PC", "CC", "RC", "RCyC"]:
        return "copas"
    
    return "mayores"  # Default

def seed_tarot_cards():
    """
    Lee el CSV y puebla la tabla tarot_cards
    """
    # Ruta al archivo CSV (ajustar según la ubicación)
    csv_path = Path(__file__).parent.parent.parent / "Rider_Waite_Cards.csv"
    
    if not csv_path.exists():
        print(f"❌ Error: No se encontró el archivo CSV en {csv_path}")
        return
    
    print(f"📖 Leyendo CSV desde: {csv_path}")
    
    # Crear sesión de base de datos
    db = SessionLocal()
    
    try:
        # Leer el CSV (utf-8-sig para manejar el BOM de Windows)
        with open(csv_path, 'r', encoding='utf-8-sig') as file:
            csv_reader = csv.DictReader(file)
            cards_added = 0
            
            for row in csv_reader:
                # Verificar si la carta ya existe
                existing_card = db.query(TarotCard).filter(
                    TarotCard.card_id == row['ID_Card']
                ).first()
                
                if existing_card:
                    print(f"⏭️  Carta '{row['Carta']}' ya existe, saltando...")
                    continue
                
                # Crear nueva carta
                card = TarotCard(
                    card_id=row['ID_Card'],
                    nombre=row['Carta'],
                    significado_general=row['Significado_General'],
                    palabras_clave_positivas=row['Palabras_Clave_Positivas'],
                    palabras_clave_negativas=row['Palabras_Clave_Negativas'],
                    energia_dia=row['Energia_Dia'],
                    mejor_actitud=row['Mejor_Actitud'],
                    tipo=determinar_tipo(row['ID_Card']),
                    imagen_url=normalizar_nombre_imagen(row['Carta'], row['ID_Card'])
                )
                
                db.add(card)
                cards_added += 1
                print(f"✅ Agregada: {card.nombre} ({card.card_id}) - Tipo: {card.tipo} - Imagen: {card.imagen_url}")
            
            # Confirmar los cambios
            db.commit()
            print(f"\n🎉 ¡Proceso completado! {cards_added} cartas agregadas a la base de datos.")
            
            # Verificar total
            total = db.query(TarotCard).count()
            print(f"📊 Total de cartas en la base de datos: {total}/78")
            
    except Exception as e:
        print(f"❌ Error durante el proceso: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("🃏 Iniciando seed de cartas del Tarot...")
    print("=" * 60)
    
    # Primero inicializar las tablas si no existen
    print("\n1️⃣ Verificando tablas...")
    init_db()
    
    print("\n2️⃣ Poblando tabla tarot_cards...")
    seed_tarot_cards()
    
    print("\n" + "=" * 60)
    print("✨ Proceso de seed completado")
