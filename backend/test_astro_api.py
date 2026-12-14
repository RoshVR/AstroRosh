"""
Script de prueba para verificar los cálculos astrológicos
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_geocode():
    """Probar geocodificacion"""
    print("\n[GEOCODE] Probando geocodificacion...")
    response = requests.get(f"{BASE_URL}/api/astro/geocode/Alvaro%20Obregon,%20Mexico")
    if response.status_code == 200:
        data = response.json()
        print(f"[OK] Geocodificacion exitosa:")
        print(f"   Ciudad: {data['city']}, {data['country']}")
        print(f"   Coordenadas: {data['latitude']}, {data['longitude']}")
        print(f"   Zona horaria: {data['timezone']}")
        return data
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.text)
        return None


def test_natal_chart():
    """Probar calculo de carta natal"""
    print("\n[NATAL] Probando calculo de carta natal...")
    payload = {
        "nombre": "Rosh",
        "fecha": "1986-09-16",
        "hora": "17:55",
        "lugar": "Alvaro Obregon, Mexico"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/astro/natal-chart",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code == 200:
        data = response.json()
        print(f"[OK] Carta natal calculada exitosamente:")
        print(f"   Nombre: {data['name']}")
        print(f"   Signo Solar: {data['sun_sign']}")
        print(f"   Signo Lunar: {data['moon_sign']}")
        print(f"   Ascendente: {data['rising_sign']}")
        print(f"\n   📍 Datos de nacimiento:")
        print(f"      Fecha: {data['birth_data']['date']}")
        print(f"      Hora: {data['birth_data']['time']}")
        print(f"      Lugar: ({data['birth_data']['latitude']}, {data['birth_data']['longitude']})")
        print(f"      Zona horaria: {data['birth_data']['timezone']}")
        
        print(f"\n   🪐 Planetas:")
        for planet_name, planet_data in list(data['planets'].items())[:5]:
            print(f"      {planet_data.get('name', planet_name)}: {planet_data.get('sign', 'N/A')} ({planet_data.get('position', 0):.2f}°)")
        
        print(f"\n   🏠 Casas (primeras 4):")
        for house in data['houses'][:4]:
            print(f"      Casa {house['number']}: {house['sign']} ({house['position']:.2f}°)")
        
        print(f"\n   ⚡ Aspectos (primeros 5):")
        for aspect in data['aspects'][:5]:
            print(f"      {aspect['planet1']} {aspect['aspect_type']} {aspect['planet2']} (orbe: {aspect['orb']}°)")
        
        return data
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.text)
        return None


def test_daily_horoscope():
    """Probar horoscopo diario"""
    print("\n[LUNA] Probando horoscopo diario...")
    payload = {
        "signo_solar": "Virgo",
        "fecha": "2026-02-04"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/astro/daily-horoscope",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    
    if response.status_code == 200:
        data = response.json()
        print(f"[OK] Horoscopo diario obtenido:")
        print(f"   Fecha: {data['date']}")
        print(f"   Signo: {data['user_sun_sign']}")
        print(f"   Fase Lunar: {data['moon_phase']}")
        print(f"   Luna en: {data['moon_sign']}")
        print(f"\n   Posiciones planetarias del dia:")
        for planet_name in ['sun', 'moon', 'mercury']:
            planet = data['planetary_positions'].get(planet_name, {})
            if planet:
                print(f"      {planet.get('name', planet_name)}: {planet.get('sign', 'N/A')}")
        return data
    else:
        print(f"[ERROR] Error: {response.status_code}")
        print(response.text)
        return None


def test_health():
    """Verificar que el endpoint de salud funciona"""
    print("\n[HEALTH] Verificando salud del servicio...")
    response = requests.get(f"{BASE_URL}/api/astro/health")
    if response.status_code == 200:
        data = response.json()
        print(f"[OK] {data['message']}")
        return True
    else:
        print(f"❌ Servicio no disponible")
        return False


if __name__ == "__main__":
    print("=" * 60)
    print("*** PRUEBAS DE LA API DE ASTROLOGIA - FASE 2 ***")
    print("=" * 60)
    
    # Verificar salud
    if not test_health():
        print("\n❌ El servidor no está disponible. Asegúrate de que esté ejecutándose.")
        exit(1)
    
    # Probar geocodificación
    test_geocode()
    
    # Probar carta natal
    test_natal_chart()
    
    # Probar horóscopo diario
    test_daily_horoscope()
    
    print("\n" + "=" * 60)
    print("✅ TODAS LAS PRUEBAS COMPLETADAS")
    print("=" * 60)
