"""
Script de prueba para los endpoints de Chat IA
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
    
    if response.status_code in [200, 503]:  # 503 es válido si no hay API key
        try:
            data = response.json()
            print(f"✅ Respuesta:")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:500] + "...")
        except:
            print(response.text[:500])
    else:
        print(f"❌ Error:")
        print(response.text)

def test_health_check():
    """Test 1: Health Check del servicio de IA"""
    response = requests.get(f"{BASE_URL}/api/chat/health")
    print_result("Health Check del servicio de IA", response)
    
    if response.status_code == 200:
        data = response.json()
        if data['status'] == 'not_configured':
            print("\n⚠️  IMPORTANTE: OPENAI_API_KEY no está configurada")
            print("   Para habilitar el servicio de IA:")
            print("   1. Obtén tu API key en https://platform.openai.com/api-keys")
            print("   2. Añádela al archivo .env como OPENAI_API_KEY=tu_clave")
            print("   3. Reinicia el servidor")
            return False
        return True
    return False

def test_simple_message():
    """Test 2: Enviar un mensaje simple"""
    payload = {
        "message": "¿Qué significa tener Sol en Virgo?",
        "conversation_history": [],
        "include_user_context": False
    }
    
    response = requests.post(
        f"{BASE_URL}/api/chat/message",
        json=payload
    )
    print_result("Mensaje simple de chat", response)
    
    if response.status_code == 200:
        data = response.json()
        print(f"\n💬 Respuesta de IA:")
        print(f"{data['message'][:300]}...")
        return True
    elif response.status_code == 503:
        print("\n⚠️  Servicio no disponible (API key no configurada)")
        return False
    return False

def test_chat_with_history():
    """Test 3: Chat con historial de conversación"""
    payload = {
        "message": "¿Y qué casa astrológica es mejor para el Sol?",
        "conversation_history": [
            {
                "role": "user",
                "content": "¿Qué significa tener Sol en Virgo?"
            },
            {
                "role": "assistant",
                "content": "Tener el Sol en Virgo significa que naciste con una energía meticulosa y analítica..."
            }
        ],
        "include_user_context": False
    }
    
    response = requests.post(
        f"{BASE_URL}/api/chat/message",
        json=payload
    )
    print_result("Chat con historial", response)
    return response.status_code == 200

def test_tarot_interpretation():
    """Test 4: Interpretación de tarot con IA"""
    # Primero obtener una carta real
    cards_response = requests.get(f"{BASE_URL}/api/tarot/reading/daily")
    
    if cards_response.status_code != 200:
        print("❌ Error al obtener carta de tarot")
        return False
    
    reading_data = cards_response.json()
    
    payload = {
        "cartas": reading_data["cartas"],
        "pregunta": "¿Qué me depara el día de hoy?",
        "tipo_lectura": "diaria"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/chat/interpret/tarot",
        json=payload
    )
    print_result("Interpretación de tarot con IA", response)
    
    if response.status_code == 200:
        data = response.json()
        print(f"\n🃏 Carta: {data['cartas'][0]['nombre']}")
        print(f"💫 Interpretación IA:")
        print(f"{data['interpretacion'][:400]}...")
        return True
    return response.status_code == 200

def test_three_cards_interpretation():
    """Test 5: Interpretación de 3 cartas con IA"""
    # Obtener lectura de 3 cartas
    reading_response = requests.post(
        f"{BASE_URL}/api/tarot/reading/three-cards",
        json={"pregunta": "¿Cómo mejorar mi vida amorosa?"}
    )
    
    if reading_response.status_code != 200:
        print("❌ Error al obtener lectura de 3 cartas")
        return False
    
    reading_data = reading_response.json()
    
    payload = {
        "cartas": reading_data["cartas"],
        "pregunta": "¿Cómo mejorar mi vida amorosa?",
        "tipo_lectura": "tres_cartas"
    }
    
    response = requests.post(
        f"{BASE_URL}/api/chat/interpret/tarot",
        json=payload
    )
    print_result("Interpretación de 3 cartas con IA", response)
    
    if response.status_code == 200:
        data = response.json()
        print(f"\n🃏 Pregunta: {data['pregunta']}")
        print(f"💫 Interpretación IA:")
        print(f"{data['interpretacion'][:400]}...")
        return True
    return response.status_code == 200

def test_natal_chart_interpretation():
    """Test 6: Interpretación de carta natal con IA"""
    # Obtener carta natal real
    natal_chart_response = requests.post(
        f"{BASE_URL}/api/astro/natal-chart",
        json={
            "nombre": "Rosh",
            "fecha": "1986-09-16",
            "hora": "17:55",
            "lugar": "Alvaro Obregon, Mexico"
        }
    )
    
    if natal_chart_response.status_code != 200:
        print("❌ Error al obtener carta natal")
        return False
    
    chart_data = natal_chart_response.json()
    
    payload = {
        "chart_data": chart_data,
        "focus_areas": ["personalidad", "carrera"]
    }
    
    response = requests.post(
        f"{BASE_URL}/api/chat/interpret/natal-chart",
        json=payload
    )
    print_result("Interpretación de carta natal con IA", response)
    
    if response.status_code == 200:
        data = response.json()
        print(f"\n🌟 Resumen de Carta:")
        print(f"   Sol: {data['chart_summary']['sol']['sign']}")
        print(f"   Luna: {data['chart_summary']['luna']['sign']}")
        print(f"   Ascendente: {data['chart_summary']['ascendente']['sign']}")
        print(f"\n💫 Interpretación IA:")
        print(f"{data['interpretacion'][:400]}...")
        return True
    return response.status_code == 200

def test_ai_connection():
    """Test 7: Conexión con OpenAI"""
    response = requests.get(f"{BASE_URL}/api/chat/test")
    print_result("Test de conexión con OpenAI", response)
    
    if response.status_code == 200:
        data = response.json()
        if data['status'] == 'success':
            print(f"\n✅ Conexión exitosa!")
            print(f"🤖 Modelo: {data.get('model', 'N/A')}")
            print(f"💬 Respuesta de prueba: {data.get('test_response', 'N/A')}")
            return True
    return False

def main():
    """Ejecutar todas las pruebas"""
    print("\n" + "="*60)
    print("🤖 PRUEBAS DE API DE CHAT IA - AstroRosh V3")
    print("="*60)
    print(f"📅 Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"🌐 Base URL: {BASE_URL}")
    
    # Primero verificar si está configurado
    api_configured = test_health_check()
    
    if not api_configured:
        print("\n" + "="*60)
        print("⚠️  ADVERTENCIA")
        print("="*60)
        print("El servicio de IA no está configurado.")
        print("Las siguientes pruebas fallarán sin una API key de OpenAI.")
        print("="*60)
        
        # Preguntar si continuar
        response = input("\n¿Deseas continuar con las pruebas de todos modos? (s/n): ")
        if response.lower() != 's':
            print("\nPruebas canceladas.")
            return
    
    tests = [
        ("Mensaje simple", test_simple_message),
        ("Chat con historial", test_chat_with_history),
        ("Interpretación tarot diaria", test_tarot_interpretation),
        ("Interpretación 3 cartas", test_three_cards_interpretation),
        ("Interpretación carta natal", test_natal_chart_interpretation),
        ("Conexión OpenAI", test_ai_connection),
    ]
    
    passed = 0
    failed = 0
    
    for name, test_func in tests:
        try:
            if test_func():
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"\n❌ Error en test '{name}': {e}")
            failed += 1
    
    print("\n" + "="*60)
    print("📊 RESUMEN DE PRUEBAS")
    print("="*60)
    print(f"✅ Pruebas exitosas: {passed}")
    print(f"❌ Pruebas fallidas: {failed}")
    print(f"📈 Total: {len(tests) + 1}")  # +1 por health check
    print("="*60)
    
    if not api_configured:
        print("\n💡 NOTA: Para habilitar todas las funciones:")
        print("   1. Obtén tu API key en https://platform.openai.com/api-keys")
        print("   2. Añádela al archivo .env: OPENAI_API_KEY=tu_clave")
        print("   3. Reinicia el servidor FastAPI")

if __name__ == "__main__":
    main()
