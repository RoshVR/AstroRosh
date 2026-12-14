"""
Script de diagnóstico para probar las funciones de cálculo directamente
"""
from datetime import datetime, time
from services.astro_calculator import calculate_natal_chart
import logging

logging.basicConfig(level=logging.DEBUG)

try:
    print("Probando calculate_natal_chart directamente...")
    
    result = calculate_natal_chart(
        nombre="Rosh",
        fecha=datetime(1986, 9, 16),
        hora=time(17, 55),
        lat=19.3889,
        lon=-99.2222,
        timezone_str="America/Mexico_City"
    )
    
    print("\nResultado:")
    print(f"Nombre: {result['name']}")
    print(f"Signo Solar: {result['sun_sign']}")
    print(f"Signo Lunar: {result['moon_sign']}")
    print(f"Ascendente: {result['rising_sign']}")
    print(f"Planetas: {len(result['planets'])}")
    print(f"Casas: {len(result['houses'])}")
    print(f"Aspectos: {len(result['aspects'])}")
    
    print("\nPrimeros 3 planetas:")
    for i, planet in enumerate(result['planets'][:3]):
        print(f"{i+1}. {planet}")
    
except Exception as e:
    print(f"\nError: {e}")
    import traceback
    traceback.print_exc()
