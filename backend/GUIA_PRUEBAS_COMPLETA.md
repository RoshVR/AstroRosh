# 🧪 Guía Completa de Pruebas - AstroRosh V3

## 📋 Índice
1. [Pruebas de Chat IA](#1-pruebas-de-chat-ia)
2. [Pruebas de Astrología](#2-pruebas-de-astrología)
3. [Pruebas de Tarot](#3-pruebas-de-tarot)
4. [Verificación en Frontend](#4-verificación-en-frontend)

---

## 1. Pruebas de Chat IA

### 🔧 1.1 Verificar Estado del Servicio

**Endpoint:** `GET /api/chat/health`

**Cómo probar:**
```bash
# PowerShell
Invoke-RestMethod -Uri "http://localhost:8000/api/chat/health" -Method GET
```

**Qué esperar:**
```json
{
  "status": "healthy",
  "api_configured": true,
  "model": "gpt-4o-mini"
}
```

✅ **Si `api_configured: true`** → API configurada correctamente
❌ **Si `api_configured: false`** → Revisar archivo `.env`

---

### 💬 1.2 Chat Simple

**Endpoint:** `POST /api/chat/message`

**Cómo probar:**
```powershell
$body = @{
    message = "Hola, ¿qué puedes hacer?"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/chat/message" `
    -Method POST `
    -Body $body `
    -ContentType "application/json"
```

**Qué esperar:**
- Respuesta amigable explicando las capacidades del sistema
- Mención de interpretación de tarot, astrología y carta natal
- Tono místico pero informativo
- Longitud: 2-4 párrafos

**Ejemplo de respuesta esperada:**
```
"¡Hola! Soy tu guía espiritual de AstroRosh. Puedo ayudarte con:
- 🌟 Interpretaciones personalizadas de cartas del Tarot
- ⭐ Análisis de tu Carta Natal astrológica
- 🔮 Explicaciones sobre planetas, casas y aspectos
- 💫 Preguntas generales sobre espiritualidad y autodescubrimiento

¿En qué puedo guiarte hoy?"
```

---

### 🃏 1.3 Interpretación de Lectura de Tarot

**Endpoint:** `POST /api/chat/interpret/tarot`

**Cómo probar:**
```powershell
$lectura = @{
    cartas = @(
        @{
            nombre = "El Loco"
            significado_general = "Nuevos comienzos, espontaneidad, fe en el universo"
            posicion = "Situación Actual"
        },
        @{
            nombre = "La Estrella"
            significado_general = "Esperanza, renovación, inspiración"
            posicion = "Futuro Cercano"
        },
        @{
            nombre = "El Sol"
            significado_general = "Alegría, éxito, vitalidad"
            posicion = "Resultado Final"
        }
    )
    pregunta = "¿Cómo será mi camino profesional este año?"
    tipo_lectura = "tres_cartas"
} | ConvertTo-Json -Depth 10

Invoke-RestMethod -Uri "http://localhost:8000/api/chat/interpret/tarot" `
    -Method POST `
    -Body $lectura `
    -ContentType "application/json"
```

**Qué esperar:**
- **Estructura clara** con análisis de cada carta en su posición
- **Interpretación personalizada** considerando la pregunta específica
- **Conexión entre cartas** mostrando la narrativa completa
- **Consejo práctico** al final
- **Longitud:** 4-6 párrafos
- **Tono:** Místico, empático, motivador

**Ejemplo de respuesta esperada:**
```
🌟 Interpretación de tu Lectura de Tarot 🌟

📍 Situación Actual - El Loco:
Te encuentras en un momento de nuevos comienzos. Esta carta te invita a dar 
un salto de fe en tu carrera, confiando en tu intuición aunque el camino no 
esté completamente claro. Es momento de ser valiente y atreverte a explorar 
territorios desconocidos.

🔮 Futuro Cercano - La Estrella:
Pronto experimentarás una renovación de esperanza y claridad. Tus esfuerzos 
serán recompensados con inspiración y guía divina. Este arcano sugiere que 
mantengas la fe, pues el universo está preparando oportunidades brillantes 
para ti.

✨ Resultado Final - El Sol:
El desenlace de este ciclo será radiante. Alcanzarás el éxito y la 
satisfacción que buscas en tu vida profesional. La alegría y el 
reconocimiento llegarán como resultado de tu valentía inicial.

💫 Mensaje final:
Esta lectura te muestra un camino luminoso. Atrévete a comenzar, mantén la 
fe durante el proceso y celebrarás tus logros. El universo apoya tu evolución 
profesional.
```

---

### ⭐ 1.4 Interpretación de Carta Natal

**Endpoint:** `POST /api/chat/interpret/natal-chart`

**Cómo probar:**
```powershell
$cartaNatal = @{
    datos_personales = @{
        nombre = "María"
        fecha_nacimiento = "1995-06-15"
        hora_nacimiento = "14:30"
        lugar_nacimiento = "Ciudad de México, México"
    }
    planetas = @{
        Sol = @{
            signo = "Géminis"
            casa = 10
            grado = "24°32'"
        }
        Luna = @{
            signo = "Piscis"
            casa = 7
            grado = "12°45'"
        }
        Ascendente = @{
            signo = "Virgo"
            casa = 1
            grado = "15°20'"
        }
    }
    aspectos = @(
        @{
            planeta1 = "Sol"
            planeta2 = "Luna"
            tipo = "cuadratura"
            orbe = "2.5°"
        },
        @{
            planeta1 = "Venus"
            planeta2 = "Marte"
            tipo = "conjunción"
            orbe = "1.2°"
        }
    )
    elementos = @{
        Fuego = 2
        Tierra = 4
        Aire = 3
        Agua = 2
    }
    pregunta = "¿Cuáles son mis fortalezas naturales?"
} | ConvertTo-Json -Depth 10

Invoke-RestMethod -Uri "http://localhost:8000/api/chat/interpret/natal-chart" `
    -Method POST `
    -Body $cartaNatal `
    -ContentType "application/json"
```

**Qué esperar:**
- **Análisis del Sol:** Tu esencia, propósito vital
- **Análisis de la Luna:** Emociones, necesidades internas
- **Análisis del Ascendente:** Forma de presentarte al mundo
- **Interpretación de Aspectos:** Cómo interactúan las energías
- **Balance de Elementos:** Predominancias y carencias
- **Síntesis personalizada:** Respondiendo la pregunta específica
- **Longitud:** 6-10 párrafos
- **Tono:** Profesional pero accesible, profundo

**Ejemplo de respuesta esperada:**
```
🌟 Interpretación de tu Carta Natal 🌟

☀️ Sol en Géminis (Casa 10):
Tu esencia está marcada por la comunicación y la versatilidad. Al estar en 
la Casa 10 (carrera y reputación), tu propósito vital se expresa a través de 
profesiones que requieren habilidades comunicativas, adaptabilidad e 
inteligencia social. Brillas cuando compartes conocimiento.

🌙 Luna en Piscis (Casa 7):
Emocionalmente, eres profundamente empática e intuitiva. Tu Luna en la Casa 
7 indica que encuentras seguridad emocional a través de las relaciones. 
Necesitas conexiones profundas y significativas para sentirte completa.

⬆️ Ascendente en Virgo:
Te presentas al mundo como alguien detallista, práctica y servicialmente 
orientada. Aunque tu Sol es aire y tu Luna es agua, el mundo te percibe como 
tierra: confiable, metódica y analítica.

⚡ Sol cuadratura Luna:
Este aspecto desafiante indica cierta tensión entre tu mente racional 
(Géminis) y tus emociones intuitivas (Piscis). Puedes experimentar conflicto 
interno entre lo que piensas y lo que sientes. Tu crecimiento viene de 
integrar ambas facetas.

❤️ Venus conjunción Marte:
Esta es una de tus fortalezas más poderosas. Combinas la receptividad de 
Venus con la acción de Marte, lo que te da magnetismo personal y capacidad 
para actuar en tus deseos sin miedo.

🌍 Balance Elemental:
Con predominancia de Tierra (4), tienes una base sólida y práctica. El Aire 
(3) te da versatilidad mental. Tu desafío es equilibrar el exceso de 
pragmatismo con más espontaneidad (Fuego) y fluir emocional (Agua).

💫 Tus Fortalezas Naturales:
1. Comunicación versátil y adaptable (Sol en Géminis)
2. Empatía profunda y comprensión intuitiva (Luna en Piscis)
3. Capacidad de análisis y organización (Ascendente en Virgo)
4. Magnetismo y poder de manifestación (Venus-Marte)
5. Balance entre ideas y acción práctica

Tu carta revela a alguien capaz de comunicar con profundidad emocional, 
organizar ideas complejas y manifestar sus visiones con gracia y 
determinación.
```

---

## 2. Pruebas de Astrología

### 🌍 2.1 Cálculo de Carta Natal Completa

**Endpoint:** `POST /api/astro/natal-chart`

**Cómo probar:**
```powershell
$datos = @{
    nombre = "Juan Pérez"
    fecha_nacimiento = "1990-03-21"
    hora_nacimiento = "15:30"
    lugar_nacimiento = "Ciudad de México, México"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/astro/natal-chart" `
    -Method POST `
    -Body $datos `
    -ContentType "application/json"
```

**Qué esperar:**
```json
{
  "datos_personales": {
    "nombre": "Juan Pérez",
    "fecha_nacimiento": "1990-03-21",
    "hora_nacimiento": "15:30",
    "lugar_nacimiento": "Ciudad de México, México",
    "coordenadas": {
      "latitud": 19.4326,
      "longitud": -99.1332
    }
  },
  "planetas": {
    "Sol": {
      "signo": "Aries",
      "casa": 10,
      "grado": 0.52,
      "grado_formateado": "0°31'",
      "retrogrado": false,
      "elemento": "Fuego",
      "modalidad": "Cardinal"
    },
    "Luna": {...},
    "Mercurio": {...}
    // ... todos los planetas
  },
  "casas": {
    "1": {
      "signo": "Cáncer",
      "grado": 15.23,
      "grado_formateado": "15°14'"
    }
    // ... 12 casas
  },
  "aspectos": [
    {
      "planeta1": "Sol",
      "planeta2": "Luna",
      "tipo": "trígono",
      "orbe": 2.34,
      "es_exacto": true
    }
    // ... todos los aspectos
  ],
  "elementos": {
    "Fuego": 3,
    "Tierra": 2,
    "Aire": 4,
    "Agua": 1
  },
  "modalidades": {
    "Cardinal": 4,
    "Fijo": 3,
    "Mutable": 3
  }
}
```

**Verificaciones:**
- ✅ Todos los planetas tienen signo, casa y grado
- ✅ 12 casas con sus signos y grados
- ✅ Aspectos calculados con orbes
- ✅ Balance de elementos suma 10 (10 cuerpos celestes)
- ✅ Coordenadas correctas del lugar

---

### 📍 2.2 Significados de Casas

**Endpoint:** `GET /api/astro/casa/{numero}`

**Cómo probar:**
```powershell
# Obtener significado de la Casa 1
Invoke-RestMethod -Uri "http://localhost:8000/api/astro/casa/1" -Method GET

# Obtener todas las casas
Invoke-RestMethod -Uri "http://localhost:8000/api/astro/casas" -Method GET
```

**Qué esperar (Casa 1):**
```json
{
  "numero": 1,
  "nombre": "Casa del Ascendente",
  "significado": "Representa la personalidad externa, la forma en que te presentas al mundo, tu apariencia física y tu enfoque general de la vida. Es la máscara que usas ante los demás.",
  "areas_vida": [
    "Identidad personal",
    "Apariencia física",
    "Primera impresión",
    "Inicio de proyectos",
    "Temperamento"
  ],
  "planeta_regente_natural": "Marte",
  "signo_natural": "Aries"
}
```

**Verificaciones:**
- ✅ Casas 1-12 disponibles
- ✅ Cada casa tiene nombre, significado y áreas de vida
- ✅ Planeta regente y signo natural correctos

---

### 🪐 2.3 Significados de Planetas

**Endpoint:** `GET /api/astro/planeta/{nombre}`

**Cómo probar:**
```powershell
# Obtener significado del Sol
Invoke-RestMethod -Uri "http://localhost:8000/api/astro/planeta/Sol" -Method GET

# Obtener todos los planetas
Invoke-RestMethod -Uri "http://localhost:8000/api/astro/planetas" -Method GET
```

**Qué esperar (Sol):**
```json
{
  "nombre": "Sol",
  "simbolo": "☉",
  "significado": "Representa tu esencia vital, tu ego, tu identidad central y tu propósito de vida. Es la fuerza que te impulsa a brillar y expresar tu individualidad.",
  "representa": [
    "Identidad",
    "Ego",
    "Vitalidad",
    "Propósito",
    "Confianza",
    "Creatividad"
  ],
  "rige_signo": "Leo",
  "rige_casa": 5,
  "ciclo_zodiacal": "1 año",
  "elemento": "Fuego"
}
```

**Verificaciones:**
- ✅ 10 cuerpos celestes (Sol, Luna, Mercurio, Venus, Marte, Júpiter, Saturno, Urano, Neptuno, Plutón)
- ✅ Cada uno tiene símbolo, significado y atributos
- ✅ Información correcta sobre regencias

---

### 🔗 2.4 Significados de Aspectos

**Endpoint:** `GET /api/astro/aspecto/{tipo}`

**Cómo probar:**
```powershell
# Obtener significado de la conjunción
Invoke-RestMethod -Uri "http://localhost:8000/api/astro/aspecto/conjuncion" -Method GET

# Obtener todos los aspectos
Invoke-RestMethod -Uri "http://localhost:8000/api/astro/aspectos" -Method GET
```

**Qué esperar (Conjunción):**
```json
{
  "tipo": "conjunción",
  "simbolo": "☌",
  "angulo": 0,
  "orbe_permitido": 8,
  "significado": "Fusión de energías planetarias. Los planetas actúan como uno solo, intensificando su influencia combinada.",
  "naturaleza": "Neutral (puede ser armónico o desafiante)",
  "efectos": [
    "Intensificación de energías",
    "Fusión de cualidades",
    "Inicio de nuevos ciclos",
    "Concentración de poder"
  ],
  "interpretacion": "Dos planetas se unen para crear una nueva fuerza combinada. Puede ser muy poderoso para bien o para mal, dependiendo de los planetas involucrados."
}
```

**Verificaciones:**
- ✅ 5 aspectos mayores (conjunción, oposición, trígono, cuadratura, sextil)
- ✅ Ángulos correctos (0°, 180°, 120°, 90°, 60°)
- ✅ Orbes apropiados
- ✅ Naturaleza armónica/desafiante/neutral

---

## 3. Pruebas de Tarot

### 🎴 3.1 Lectura Diaria

**Endpoint:** `POST /api/tarot/reading/daily`

**Cómo probar:**
```powershell
$body = @{
    tipo_carta = "todos"  # o "mayores" o "copas" o "espadas" o "bastos" o "oros"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/tarot/reading/daily" `
    -Method POST `
    -Body $body `
    -ContentType "application/json"
```

**Qué esperar:**
```json
{
  "carta": {
    "id": 5,
    "card_id": "IV",
    "nombre": "El Emperador",
    "significado_general": "Autoridad, estructura, liderazgo...",
    "palabras_clave_positivas": "Autoridad, Estabilidad, Liderazgo",
    "palabras_clave_negativas": "Rigidez, Dominación, Control",
    "energia_dia": "Hoy es un día para tomar el control y establecer orden...",
    "mejor_actitud": "Sé firme pero justo. Establece límites claros...",
    "tipo": "mayores",
    "imagen_url": "el_emperador.jpg"
  },
  "mensaje": "Tu carta del día te invita a ser el arquitecto de tu destino..."
}
```

**Verificaciones:**
- ✅ Carta aleatoria del tipo seleccionado
- ✅ Todos los campos presentes
- ✅ `imagen_url` corresponde al nombre de archivo en `frontend/images/Rider/`
- ✅ Mensaje personalizado incluido

---

### 🔮 3.2 Lectura de Tres Cartas

**Endpoint:** `POST /api/tarot/reading/three-cards`

**Cómo probar:**
```powershell
$body = @{
    pregunta = "¿Cómo puedo mejorar mi relación con mi familia?"
    tipo_carta = "todos"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/tarot/reading/three-cards" `
    -Method POST `
    -Body $body `
    -ContentType "application/json"
```

**Qué esperar:**
```json
{
  "pregunta": "¿Cómo puedo mejorar mi relación con mi familia?",
  "cartas": [
    {
      "nombre": "El Loco",
      "posicion": "Pasado",
      "numero_posicion": 1,
      // ... datos completos de la carta
    },
    {
      "nombre": "La Sacerdotisa",
      "posicion": "Presente",
      "numero_posicion": 2,
      // ...
    },
    {
      "nombre": "El Sol",
      "posicion": "Futuro",
      "numero_posicion": 3,
      // ...
    }
  ],
  "interpretacion": {
    "pasado": {
      "nombre_posicion": "Pasado",
      "carta": "El Loco",
      "significado": "..."
    },
    "presente": {...},
    "futuro": {...}
  }
}
```

**Verificaciones:**
- ✅ Exactamente 3 cartas diferentes
- ✅ Posiciones: Pasado, Presente, Futuro
- ✅ Interpretación incluye la pregunta
- ✅ Todas las cartas tienen imagen_url

---

### 🌟 3.3 Lectura de Cruz Celta

**Endpoint:** `POST /api/tarot/reading/celtic-cross`

**Cómo probar:**
```powershell
$body = @{
    pregunta = "¿Cuál es mi camino espiritual?"
    tipo_carta = "todos"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/tarot/reading/celtic-cross" `
    -Method POST `
    -Body $body `
    -ContentType "application/json"
```

**Qué esperar:**
```json
{
  "pregunta": "¿Cuál es mi camino espiritual?",
  "cartas": [
    {
      "nombre": "El Mago",
      "posicion": "Situación Actual",
      "numero_posicion": 1,
      // ...
    }
    // ... 9 cartas más (total 10)
  ],
  "interpretacion": {
    "posicion_1": {
      "nombre_posicion": "Situación Actual",
      "carta": "El Mago",
      "significado": "..."
    }
    // ... 10 posiciones
  }
}
```

**Posiciones de la Cruz Celta:**
1. Situación Actual
2. Obstáculo/Desafío
3. Raíz del Asunto
4. Pasado Reciente
5. Corona/Mejor Resultado
6. Futuro Cercano
7. Tu Posición/Actitud
8. Influencias Externas
9. Esperanzas y Miedos
10. Resultado Final

**Verificaciones:**
- ✅ Exactamente 10 cartas diferentes
- ✅ Todas las posiciones presentes
- ✅ Interpretación completa
- ✅ Pregunta incluida en respuesta

---

### 🔍 3.4 Búsqueda de Cartas

**Endpoint:** `GET /api/tarot/search?q={termino}`

**Cómo probar:**
```powershell
# Buscar por nombre
Invoke-RestMethod -Uri "http://localhost:8000/api/tarot/search?q=emperador" -Method GET

# Buscar por palabra clave
Invoke-RestMethod -Uri "http://localhost:8000/api/tarot/search?q=amor" -Method GET

# Buscar por tipo
Invoke-RestMethod -Uri "http://localhost:8000/api/tarot/search?q=espadas" -Method GET
```

**Qué esperar:**
```json
{
  "termino_busqueda": "emperador",
  "total_resultados": 1,
  "cartas": [
    {
      "id": 5,
      "nombre": "El Emperador",
      "tipo": "mayores",
      // ... datos completos
    }
  ]
}
```

---

## 4. Verificación en Frontend

### 🌐 4.1 Abrir el Frontend

```powershell
# Abrir index.html en tu navegador
Start-Process "E:\AstroRoshV3\frontend\index.html"
```

O simplemente abre el archivo desde el explorador.

---

### ⭐ 4.2 Verificar Sección de Astrología

**Qué verificar:**
1. **Formulario de Carta Natal:**
   - ✅ Campos: Nombre, Fecha, Hora, Lugar
   - ✅ Al hacer clic en "Calcular", aparece la carta natal completa

2. **Resultados mostrados:**
   - ✅ **Sol, Luna, Ascendente** con signo, casa y grado
   - ✅ **Todos los planetas** (10 en total)
   - ✅ **12 Casas** con signo y grado
   - ✅ **Aspectos** con tipo y orbe
   - ✅ **Gráfico de elementos** (Fuego, Tierra, Aire, Agua)

3. **Sección de Información:**
   - ✅ Botón "Significado de las Casas" → Modal con 12 casas
   - ✅ Botón "Significado de Planetas" → Modal con 10 planetas
   - ✅ Botón "Tipos de Aspectos" → Modal con 5 aspectos

**Cómo interactuar:**
```javascript
// En consola del navegador
console.log("Datos de la carta natal:", window.cartaNatalData);
```

---

### 🃏 4.3 Verificar Sección de Tarot

**Qué verificar:**
1. **Botones de Lectura:**
   - ✅ "Carta del Día"
   - ✅ "Lectura de 3 Cartas"
   - ✅ "Cruz Celta"

2. **Carta del Día:**
   - ✅ Aparece 1 carta
   - ✅ Se ve la **imagen** (de la carpeta `frontend/images/Rider/`)
   - ✅ Se ve el **nombre** de la carta
   - ✅ Se ven los **significados** de la BD:
     - Significado general
     - Palabras clave positivas/negativas
     - Energía del día
     - Mejor actitud
   - ✅ Diseño agradable con efectos visuales

3. **Lectura de 3 Cartas:**
   - ✅ Formulario para hacer una pregunta
   - ✅ Aparecen 3 cartas: Pasado, Presente, Futuro
   - ✅ Cada carta muestra:
     - Imagen
     - Nombre
     - Posición
     - Significado en contexto
   - ✅ Interpretación integrada

4. **Cruz Celta:**
   - ✅ Formulario para hacer una pregunta
   - ✅ Aparecen 10 cartas en disposición de cruz
   - ✅ Cada carta está en su posición específica
   - ✅ Al hacer clic en una carta, se expande la información
   - ✅ Interpretación completa de la lectura

**Verificar imágenes:**
```
Directorio: E:\AstroRoshV3\frontend\images\Rider\

Debe contener 78 archivos .jpg:
- el_loco.jpg
- el_mago.jpg
- la_sacerdotisa.jpg
... (todos los arcanos mayores y menores)
```

**Si las imágenes no aparecen:**
1. Verifica que los archivos estén en `frontend/images/Rider/`
2. Verifica que `imagen_url` en la BD coincida con el nombre del archivo
3. Abre la consola del navegador (F12) y busca errores 404

---

### 💬 4.4 Verificar Sección de Chat

**Qué verificar:**
1. **Interfaz de Chat:**
   - ✅ Área de mensajes
   - ✅ Campo de texto para escribir
   - ✅ Botón "Enviar"

2. **Funcionalidades:**
   - ✅ Puedes escribir y enviar mensajes
   - ✅ Recibes respuestas de la IA
   - ✅ Los mensajes se muestran en orden
   - ✅ Loading indicator mientras espera respuesta

3. **Respuestas de la IA:**
   - ✅ Son coherentes y personalizadas
   - ✅ Tono místico y amigable
   - ✅ Responden al contexto de tus preguntas
   - ✅ Pueden interpretar lecturas de tarot en el contexto del chat

**Preguntas de prueba:**
```
1. "Hola, ¿cómo estás?"
   → Saludo amigable, explicación breve de funciones

2. "¿Qué significa el arcano El Mago?"
   → Explicación detallada del arcano

3. "Tengo el Sol en Aries en casa 10, ¿qué significa?"
   → Interpretación astrológica personalizada

4. "Saqué El Loco y La Estrella en mi lectura, ¿qué me dice esto?"
   → Interpretación combinada de cartas

5. "¿Cómo puedo mejorar mi vida amorosa?"
   → Consejo espiritual general
```

**Verificar en consola:**
```javascript
// Ver configuración de la IA
fetch('http://localhost:8000/api/chat/health')
  .then(r => r.json())
  .then(d => console.log('Estado IA:', d));
```

---

## 📊 Resumen de Endpoints (21 Total)

### Astrología (6)
1. `POST /api/astro/natal-chart` - Calcular carta natal
2. `GET /api/astro/casas` - Listar todas las casas
3. `GET /api/astro/casa/{numero}` - Obtener una casa
4. `GET /api/astro/planetas` - Listar todos los planetas
5. `GET /api/astro/planeta/{nombre}` - Obtener un planeta
6. `GET /api/astro/aspectos` - Listar todos los aspectos (incluye GET individual)

### Tarot (10)
7. `GET /api/tarot/cards` - Listar todas las cartas (78)
8. `GET /api/tarot/cards/{card_id}` - Obtener una carta específica
9. `GET /api/tarot/cards/tipo/{tipo}` - Filtrar por tipo
10. `GET /api/tarot/search?q={termino}` - Buscar cartas
11. `GET /api/tarot/reading/daily` - Carta del día (GET)
12. `POST /api/tarot/reading/daily` - Carta del día con filtro
13. `POST /api/tarot/reading/three-cards` - Lectura de 3 cartas
14. `POST /api/tarot/reading/celtic-cross` - Cruz Celta
15. `GET /api/tarot/stats` - Estadísticas de la BD
16. `GET /api/tarot/types` - Tipos de cartas disponibles

### Chat IA (5)
17. `GET /api/chat/health` - Estado del servicio
18. `POST /api/chat/message` - Chat simple
19. `POST /api/chat/interpret/tarot` - Interpretar lectura de tarot
20. `POST /api/chat/interpret/natal-chart` - Interpretar carta natal
21. `GET /api/chat/test` - Mensaje de prueba

---

## 🎯 Checklist Final de Verificación

### Backend
- [ ] Servidor corriendo en `http://localhost:8000`
- [ ] Base de datos con 197 registros (78 tarot + 119 astro)
- [ ] API key de OpenAI configurada en `.env`
- [ ] Swagger docs accesibles en `http://localhost:8000/docs`

### Astrología
- [ ] Cálculos de carta natal funcionan
- [ ] 119 registros en tabla astro_data
- [ ] Significados de casas se muestran
- [ ] Significados de planetas se muestran
- [ ] Significados de aspectos se muestran

### Tarot
- [ ] 78 cartas en la base de datos
- [ ] Imágenes en `frontend/images/Rider/`
- [ ] Lecturas diarias funcionan
- [ ] Lecturas de 3 cartas funcionan
- [ ] Cruz Celta funciona
- [ ] Búsqueda funciona
- [ ] Imágenes se muestran en frontend

### Chat IA
- [ ] Health check retorna `api_configured: true`
- [ ] Chat simple responde coherentemente
- [ ] Interpretación de tarot es personalizada
- [ ] Interpretación de carta natal es detallada
- [ ] Tono místico y empático en respuestas

### Frontend
- [ ] `index.html` se abre correctamente
- [ ] CSS carga sin errores
- [ ] JavaScript sin errores en consola
- [ ] Formularios funcionan
- [ ] Llamadas a la API se completan
- [ ] Imágenes de tarot se muestran
- [ ] Chat IA responde en la interfaz

---

## 🐛 Solución de Problemas

### La API key no funciona
```powershell
# Verificar .env
Get-Content E:\AstroRoshV3\backend\.env | Select-String "OPENAI"

# Debe mostrar:
# OPENAI_API_KEY=tu-api-key-aqui
# OPENAI_MODEL=gpt-4o-mini

# Si no está, agrégala:
Add-Content -Path "E:\AstroRoshV3\backend\.env" -Value "`nOPENAI_API_KEY=tu-api-key-aqui"
```

### Imágenes del tarot no aparecen
```powershell
# Verificar que existan las imágenes
Get-ChildItem E:\AstroRoshV3\frontend\images\Rider\ -Filter *.jpg | Measure-Object

# Debe mostrar Count: 78
```

### El chat no responde
1. Verifica el health check: `GET /api/chat/health`
2. Si `api_configured: false`, revisa tu `.env`
3. Verifica que tengas créditos en tu cuenta de OpenAI
4. Revisa la consola del navegador (F12) para errores

### La carta natal no calcula
1. Verifica que el servidor esté corriendo
2. Abre `http://localhost:8000/docs` y prueba desde Swagger
3. Verifica que las coordenadas del lugar sean correctas
4. Revisa la consola del navegador para errores de CORS

---

## 📌 Próximos Pasos (FASE 5)

Una vez que verifiques que todo funciona:

1. **Integración IA en Frontend:**
   - Botón "Interpretar con IA" en lecturas de tarot
   - Botón "Análisis profundo" en carta natal
   - Chat contextual que recuerda las lecturas

2. **Mejoras en Prompts:**
   - Ejemplos curados de lecturas
   - Plantillas especializadas por tipo de pregunta
   - Integración de numerología y astrología en tarot

3. **Streaming de Respuestas:**
   - Ver la respuesta de la IA en tiempo real
   - Mejor experiencia de usuario
   - Reducción de tiempo de espera percibido

---

¡Disfruta probando tu sistema completo! 🌟✨
