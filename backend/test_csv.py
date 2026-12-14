"""
Script para probar la lectura del CSV
"""
import csv
from pathlib import Path

csv_path = Path(__file__).parent.parent / "Rider_Waite_Cards.csv"

print(f"📖 Leyendo CSV desde: {csv_path}")
print(f"¿Existe? {csv_path.exists()}")

with open(csv_path, 'r', encoding='utf-8') as file:
    csv_reader = csv.DictReader(file)
    
    print(f"\n🔑 Encabezados detectados: {csv_reader.fieldnames}")
    
    # Leer primera fila
    first_row = next(csv_reader)
    print(f"\n📝 Primera fila:")
    for key, value in first_row.items():
        print(f"  {key}: {value[:50] if len(value) > 50 else value}")
