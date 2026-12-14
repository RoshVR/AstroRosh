#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script simple de prueba para la API de Astrologia - FASE 2
Ejecutar con: python test_simple.py
"""
import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000"

def print_separator():
    print("=" * 60)

def test_health():
    """Test 1: Verificar salud del servicio"""
    print("\n[1] Verificando salud del servicio...")
    try:
        response = requests.get(f"{BASE_URL}/api/astro/health")
        response.raise_for_status()
        data = response.json()
        print(f"   [OK] {data['message']}")
        print(f"       Status: {data.get('status', 'N/A')}")
        print(f"       Service: {data.get('service', 'N/A')}")
        return True
    except Exception as e:
        print(f"   [ERROR] {e}")
        return False

def test_geocode():
    """Test 2: Geocodificacion"""
    print("\n[2] Probando geocodificacion...")
    try:
        lugar = "Mexico City, Mexico"
        response = requests.get(f"{BASE_URL}/api/astro/geocode/{lugar}")
        response.raise_for_status()
        data = response.json()
        print(f"   [OK] Lugar: {data['display_name']}")
        print(f"       Coordenadas: ({data['latitude']}, {data['longitude']})")
        print(f"       Zona horaria: {data['timezone']}")
        return True
    except Exception as e:
        print(f"   [ERROR] {e}")
        return False

def test_natal_chart():
    """Test 3: Calcular carta natal"""
    print("\n[3] Calculando carta natal...")
    try:
        payload = {
            "nombre": "Rosh",
            "fecha": "1986-09-16",
            "hora": "17:55",
            "lugar": "Alvaro Obregon, Mexico"
        }
        
        print(f"   Enviando: {json.dumps(payload, indent=2)}")
        
        response = requests.post(
            f"{BASE_URL}/api/astro/natal-chart",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code != 200:
            print(f"   [ERROR] Status {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
        data = response.json()
        print(f"   [OK] Carta natal calculada!")
        print(f"       Nombre: {data['name']}")
        print(f"       Signo Solar: {data['sun_sign']}")
        print(f"       Signo Lunar: {data['moon_sign']}")
        print(f"       Ascendente: {data['rising_sign']}")
        print(f"       Fecha: {data['birth_data']['date']} {data['birth_data']['time']}")
        print(f"       Latitud: {data['birth_data']['latitude']}")
        print(f"       Longitud: {data['birth_data']['longitude']}")
        print(f"       Planetas: {len(data['planets'])} encontrados")
        print(f"       Casas: {len(data['houses'])} encontradas")
        print(f"       Aspectos: {len(data['aspects'])} encontrados")
        
        # Mostrar algunos planetas
        print("\n       Posiciones planetarias:")
        for planet in data['planets'][:5]:  # Primeros 5 planetas
            print(f"         {planet['name']}: {planet['degree']:.2f}° {planet['sign']}")
        
        return True
    except Exception as e:
        print(f"   [ERROR] {e}")
        import traceback
        traceback.print_exc()
        return False

def test_daily_horoscope():
    """Test 4: Horoscopo diario"""
    print("\n[4] Obteniendo horoscopo diario...")
    try:
        payload = {
            "signo_solar": "Virgo",
            "fecha": datetime.now().strftime("%Y-%m-%d")
        }
        
        response = requests.post(
            f"{BASE_URL}/api/astro/daily-horoscope",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code != 200:
            print(f"   [ERROR] Status {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
        data = response.json()
        print(f"   [OK] Horoscopo obtenido!")
        print(f"       Signo: {data['user_sun_sign']}")
        print(f"       Fecha: {data['date']}")
        print(f"       Fase Lunar: {data['moon_phase']}")
        print(f"       Luna en: {data['moon_sign']}")
        print(f"       Sol en: {data['current_positions']['sun']['sign']}")
        
        return True
    except Exception as e:
        print(f"   [ERROR] {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Ejecutar todas las pruebas"""
    print_separator()
    print("   PRUEBAS DE LA API DE ASTROLOGIA - FASE 2")
    print_separator()
    
    results = {
        "health": test_health(),
        "geocode": test_geocode(),
        "natal_chart": test_natal_chart(),
        "daily_horoscope": test_daily_horoscope()
    }
    
    print_separator()
    print("\n   RESUMEN DE PRUEBAS")
    print_separator()
    
    for test_name, success in results.items():
        status = "[OK]" if success else "[FAIL]"
        print(f"   {status} {test_name}")
    
    total = len(results)
    passed = sum(results.values())
    print(f"\n   Pruebas pasadas: {passed}/{total}")
    print_separator()
    
    print("\n   Para ver la documentacion interactiva, abre:")
    print("   http://localhost:8000/docs\n")

if __name__ == "__main__":
    main()
