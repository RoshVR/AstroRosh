"""
Script de prueba para los endpoints de Tarot
Verifica que todos los endpoints funcionen correctamente
"""
import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000"

def print_result(test_name, response):
    """Imprime el resultado de una prueba"""
    print(f"\n{'='*60}")
    print(f"🧪 {test_name}")
    print(f"{'='*60}")
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        try:
            data = response.json()
            print(f"✅ Respuesta exitosa:")
            print(json.dumps(data, indent=2, ensure_ascii=False))
        except:
            print(response.text)
    else:
        print(f"❌ Error:")
        print(response.text)

def test_health_check():
    """Test 1: Health Check"""
    response = requests.get(f"{BASE_URL}/api/tarot/health")
    print_result("Health Check", response)
    return response.status_code == 200

def test_get_all_cards():
    """Test 2: Obtener todas las cartas"""
    response = requests.get(f"{BASE_URL}/api/tarot/cards")
    print_result("Obtener todas las cartas (78 total)", response)
    
    if response.status_code == 200:
        data = response.json()
        print(f"\n📊 Total de cartas: {data['total']}")
        if data['cartas']:
            print(f"📝 Primera carta: {data['cartas'][0]['nombre']}")
            print(f"📝 Última carta: {data['cartas'][-1]['nombre']}")
    
    return response.status_code == 200

def test_get_cards_by_type():
    """Test 3: Obtener cartas por tipo"""
    tipos = ['mayores', 'copas', 'bastos', 'espadas', 'oros']
    
    for tipo in tipos:
        response = requests.get(f"{BASE_URL}/api/tarot/cards/type/{tipo}")
        print_result(f"Obtener cartas de tipo '{tipo}'", response)
        
        if response.status_code == 200:
            data = response.json()
            print(f"📊 Total de cartas de {tipo}: {data['total']}")

def test_get_card_by_id():
    """Test 4: Obtener carta específica por ID"""
    card_ids = ['0', 'I', 'XXI', '1O', '7C', 'ReyE']
    
    for card_id in card_ids:
        response = requests.get(f"{BASE_URL}/api/tarot/cards/{card_id}")
        if response.status_code == 200:
            data = response.json()
            print(f"\n✅ Carta {card_id}: {data['nombre']}")
            print(f"   Tipo: {data['tipo']}")
        else:
            print(f"\n❌ Error al obtener carta {card_id}")

def test_daily_reading():
    """Test 5: Lectura diaria"""
    response = requests.get(f"{BASE_URL}/api/tarot/reading/daily")
    print_result("Lectura diaria (GET)", response)
    
    if response.status_code == 200:
        data = response.json()
        carta = data['cartas'][0]
        print(f"\n🃏 Carta del día: {carta['nombre']}")
        print(f"⚡ Energía del día: {data['interpretacion']['energia_dia'][:100]}...")

def test_daily_reading_post():
    """Test 6: Lectura diaria (POST)"""
    response = requests.post(f"{BASE_URL}/api/tarot/reading/daily")
    print_result("Lectura diaria (POST)", response)

def test_three_card_reading():
    """Test 7: Lectura de 3 cartas"""
    payload = {
        "pregunta": "¿Qué me depara el futuro en el amor?"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/tarot/reading/three-cards",
        json=payload
    )
    print_result("Lectura de 3 cartas", response)
    
    if response.status_code == 200:
        data = response.json()
        print(f"\n❓ Pregunta: {data['pregunta']}")
        for carta in data['cartas']:
            print(f"\n🃏 {carta['posicion']}: {carta['nombre']}")
            print(f"   Tipo: {carta['tipo']}")

def test_celtic_cross_reading():
    """Test 8: Lectura de Cruz Celta"""
    payload = {
        "pregunta": "¿Cuál es mi camino espiritual?"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/tarot/reading/celtic-cross",
        json=payload
    )
    print_result("Lectura de Cruz Celta (10 cartas)", response)
    
    if response.status_code == 200:
        data = response.json()
        print(f"\n❓ Pregunta: {data['pregunta']}")
        print(f"\n🃏 Cartas seleccionadas:")
        for carta in data['cartas']:
            print(f"   {carta['numero_posicion']}. {carta['posicion']}: {carta['nombre']}")

def test_card_of_the_day():
    """Test 9: Carta del día por tipo"""
    tipos = ['mayores', 'copas', 'todos']
    
    for tipo in tipos:
        response = requests.get(f"{BASE_URL}/api/tarot/card-of-the-day?tipo={tipo}")
        if response.status_code == 200:
            data = response.json()
            print(f"\n🃏 Carta del día ({tipo}): {data['nombre']} - Tipo: {data['tipo']}")

def test_search_cards():
    """Test 10: Buscar cartas"""
    queries = ['Loco', 'Sol', 'Espadas', 'Rey']
    
    for query in queries:
        response = requests.get(f"{BASE_URL}/api/tarot/search?q={query}")
        if response.status_code == 200:
            data = response.json()
            print(f"\n🔍 Búsqueda '{query}': {len(data)} resultados")
            for card in data[:3]:  # Mostrar solo los primeros 3
                print(f"   - {card['nombre']}")

def main():
    """Ejecutar todas las pruebas"""
    print("\n" + "="*60)
    print("🃏 PRUEBAS DE API DE TAROT - AstroRosh V3")
    print("="*60)
    print(f"📅 Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"🌐 Base URL: {BASE_URL}")
    
    tests = [
        ("Health Check", test_health_check),
        ("Todas las cartas", test_get_all_cards),
        ("Cartas por tipo", test_get_cards_by_type),
        ("Carta por ID", test_get_card_by_id),
        ("Lectura diaria (GET)", test_daily_reading),
        ("Lectura diaria (POST)", test_daily_reading_post),
        ("Lectura de 3 cartas", test_three_card_reading),
        ("Cruz Celta", test_celtic_cross_reading),
        ("Carta del día", test_card_of_the_day),
        ("Búsqueda", test_search_cards),
    ]
    
    passed = 0
    failed = 0
    
    for name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"\n❌ Error en test '{name}': {e}")
            failed += 1
    
    print("\n" + "="*60)
    print("📊 RESUMEN DE PRUEBAS")
    print("="*60)
    print(f"✅ Pruebas exitosas: {passed}")
    print(f"❌ Pruebas fallidas: {failed}")
    print(f"📈 Total: {len(tests)}")
    print("="*60)

if __name__ == "__main__":
    main()
