# ASTROROSH — Documento Maestro del Proyecto

> Fuente única de verdad. Reemplaza todos los documentos de avance anteriores.
> Última actualización: 21 de febrero de 2026

---

## 📊 Estado general

**Progreso estimado:** ~70% hacia MVP funcional  
**Tiempo invertido:** ~9 horas de desarrollo activo  
**Última sesión:** 21 de febrero de 2026

| Fase | Nombre | Estado | Fecha |
|---|---|---|---|
| 1 | Infraestructura y BD | ✅ Completada | 3-4 Feb 2026 |
| 2 | Cálculos astrológicos reales | ✅ Completada | 5 Feb 2026 |
| 3 | Tarot con datos reales | ✅ Completada | 5 Feb 2026 |
| 4 | Chat IA | ✅ Completada | 5 Feb 2026 |
| 4.5 | Integración Frontend-Backend | ✅ Funcional | 5 + 18-19 Feb 2026 |
| 5 | Tarot + Astro con IA personalizada | 🔴 Pendiente | — |
| 6 | Sistema de autenticación | 🔴 Pendiente | — |
| 7 | Límites de acceso por rol | 🔴 Pendiente | — |
| 8 | Audio y multimedia | 🔴 Pendiente | — |
| 9 | Despliegue a producción | 🔴 Pendiente | — |

---

## ✅ Qué funciona hoy

### Backend (FastAPI + PostgreSQL)
- 21 endpoints activos: 6 astrología, 10 tarot, 5 chat IA
- Cálculos astronómicos reales con Kerykeion (efemérides NASA/JPL)
- Geocodificación con Nominatim (OpenStreetMap, sin API key)
- Base de datos poblada: 78 cartas tarot, 10 planetas, 12 signos, 12 casas, 7 aspectos
- Chat con OpenAI (GPT-4o-mini) con personalidad mística

### Frontend (HTML + JS + Tailwind)
- **Carta Natal:** formulario → backend → gráfico SVG profesional (600x600px)
  - 11 planetas (incluyendo Quirón), 12 casas reales, aspectos codificados por color
  - Sistema anti-colisión de planetas
  - Etiquetas ASC, IC, DESC, MC
  - Rotación dinámica (ASC en posición correcta)
- **Biblioteca Astrológica:** planetas, casas y aspectos cargados desde BD
- **Oráculo de Tarot:** 78 cartas Rider-Waite con imágenes reales, animaciones de barajeo
- **Biblioteca de Tarot:** filtros por tipo, modal con significados completos
- **Chat IA:** widget flotante, conectado a OpenAI vía backend

---

## 🔴 Pendientes — en orden de prioridad

### PRIORIDAD 1 — Completar integración astrológica (1-2 horas)
Los endpoints ya existen y funcionan. Solo falta conectar el frontend.

**Sinastría**
- Archivo: `frontend/js/sections/astrologia.js`
- Función destino: `showSinastriaResults()`
- Endpoint: `POST /api/astro/synastry`
- Acción: reemplazar datos dummy por `AstroAPI.calcularSinastria(datos1, datos2)`

**Revolución Solar**
- Función destino: `showRevolucionResults()`
- Endpoint: `POST /api/astro/solar-return`
- Acción: reemplazar datos dummy por `AstroAPI.calcularRevolucionSolar()`

**Tránsitos**
- Función destino: `showTransitosResults()`
- Endpoint: `POST /api/astro/transits`
- Acción: reemplazar datos dummy por `AstroAPI.calcularTransitos()`

También agregar los 3 métodos nuevos en `frontend/js/api-config.js`.

---

### PRIORIDAD 2 — Afinar gráfico de carta natal (1-2 horas)
El gráfico es funcional y profesional, pero los planetas no se visualizan correctamente.

- **Problema:** font size, stroke o posicionamiento impide visualizar los símbolos planetarios
- **Archivo:** `frontend/js/sections/astrologia.js` — función `drawNatalChart()`
- **Referencia visual:** `carta natal rosh.pdf` (en la raíz del proyecto)
- Ajustar `fontSize`, `strokeWidth` y radio de los círculos de fondo de planetas

---

### PRIORIDAD 3 — Popular tabla `astro_interpretations` (2-3 horas)
La tabla existe y tiene índices, pero no tiene datos. Sin esto, las interpretaciones personalizadas con IA no tienen base.

- **Archivo a crear:** `backend/migrations/seed_interpretations.py`
- **Estructura:**
```sql
tipo: 'planeta_signo' | 'planeta_casa' | 'aspecto'
clave: 'Sol_Aries' | 'Luna_Casa_1' | 'Sol_Conjuncion_Luna'
interpretacion: TEXT
```
- **Cantidad:** ~285 registros (120 planeta/signo + 120 planeta/casa + 45 aspectos principales)
- Se puede generar con IA y luego revisar

---

### PRIORIDAD 4 — Integrar IA en frontend para tarot y carta natal (3-4 horas)
El backend ya tiene los endpoints. Falta agregar los botones y llamadas en el frontend.

**Tarot con IA:**
- Agregar botón "Interpretación con IA" en el resultado del oráculo
- Llamar: `POST /api/chat/interpret-tarot` con las cartas sacadas y la pregunta del usuario
- Mostrar respuesta en sección expandible bajo la carta

**Carta Natal con IA:**
- Agregar botón "Análisis profundo con IA" en los resultados de la carta natal
- Llamar: `POST /api/chat/interpret-natal-chart` con los datos calculados
- Mostrar análisis personalizado

---

### PRIORIDAD 5 — Audio de meditación (2-3 horas)
La carpeta `frontend/sounds/meditation/` está vacía. La sección de meditación no tiene audio funcional.

**Archivos necesarios (Creative Commons / dominio público):**
- `bell.mp3` — campana/gong de inicio (3-5 segundos)
- `nature.mp3` — bosque/pájaros en loop (2-5 min)
- `ocean.mp3` — olas del mar en loop (2-5 min)
- `singing-bowl.mp3` — cuencos tibetanos en loop (2-5 min)
- `binaural.mp3` — ondas binaurales en loop (2-5 min)

**Fuentes gratuitas:** Freesound.org (CC0), Pixabay Music, YouTube Audio Library

**Implementación:** `frontend/js/sections/meditacion.js` — reproductor HTML5 con controles básicos

---

### PRIORIDAD 6 — Sistema de autenticación (Fase 6, ~10 horas)
Sin esto no hay historial, límites de acceso ni modelo freemium real.

**Backend:**
- Instalar: `passlib[bcrypt]`, `python-jose[cryptography]` (ya comentados en `requirements.txt`)
- Crear: `backend/routes/auth.py` con endpoints `register`, `login`, `me`, `logout`
- Implementar: JWT tokens, hash de passwords con bcrypt
- Crear tabla `users` en BD (esquema ya definido en `CLAUDE.md`)
- Crear middleware de autenticación para rutas protegidas

**Frontend:**
- Modal de registro/login
- Guardar JWT en localStorage
- Agregar header `Authorization: Bearer {token}` en `api-config.js`
- Mostrar/ocultar elementos según estado de sesión

---

### PRIORIDAD 7 — Límites de acceso por rol (Fase 7, ~5 horas)
Depende de que la autenticación (Fase 6) esté lista.

| Usuario | Tarot | Carta Natal | IA |
|---|---|---|---|
| Anónimo | 1 carta/día (estándar) | 1 gratis | ❌ |
| Registrado free | 1 carta/día (con IA) | 1/semana | ✅ limitado |
| Premium | ilimitado | ilimitado | ✅ ilimitado |

---

### PRIORIDAD 8 — Despliegue a producción (Fase 9, ~6-8 horas)

**Stack recomendado (gratuito para empezar):**
- Base de datos: [Neon.tech](https://neon.tech) — PostgreSQL serverless gratis (512MB)
- Backend: [Railway.app](https://railway.app) — $5 crédito/mes, deploy desde GitHub
- Frontend: [Vercel](https://vercel.com) — gratis, deploy automático

**Pasos:**
1. Crear BD en Neon, copiar connection string
2. Subir proyecto a GitHub (sin `.env`)
3. Conectar Railway al repo, configurar variables de entorno
4. Conectar Vercel al repo para el frontend
5. Actualizar CORS en `backend/config/settings.py` con la URL real del frontend
6. Ejecutar migrations + seeds en la BD de producción

---

### PRIORIDAD 9 — Blog (decisión pendiente)
La sección existe en el HTML pero no tiene contenido ni backend. **Recomendación: eliminar la sección del frontend por ahora** y enfocarse en las funcionalidades core. Puede reactivarse cuando haya material real para publicar.

---

## 🐛 Problemas conocidos

| Problema | Estado | Notas |
|---|---|---|
| Planetas no visibles en gráfico SVG | 🔴 Activo | Ver Prioridad 2 |
| `astro_interpretations` vacía | 🔴 Activo | Ver Prioridad 3 |
| Audio de meditación sin archivos | 🔴 Activo | Ver Prioridad 5 |
| Sinastría/Revolución/Tránsitos sin integrar | 🔴 Activo | Ver Prioridad 1 |

---

## 📝 Decisiones de diseño tomadas

- **Frontend sin build:** TailwindCSS se usa desde CDN. Para producción, migrar a build si el tamaño importa.
- **SVG nativo:** el gráfico de carta natal no usa D3 ni Chart.js para tener control total.
- **Kerykeion sobre pyswisseph directo:** wrapper de alto nivel simplifica los cálculos.
- **Nominatim gratis:** no requiere API key. Para mayor volumen, evaluar Google Geocoding.
- **Blog:** on hold por falta de contenido.
- **Sección de Meditación:** funciona como producto independiente dentro del sitio (temporizador + audio).

---

## 📦 Archivos a ignorar / no modificar

Estos archivos son de diagnóstico y no forman parte del producto:

```
backend/check_env.py
backend/check_kerykeion.py
backend/test_connection.py
backend/test_simple.py
backend/test_astro_api.py
backend/test_tarot_api.py
backend/test_chat_api.py
backend/test_panel.html
backend/test_api.ps1
backend/test_csv.py
backend/test_direct.py
frontend/test-integration.html
```

---

*Este documento reemplaza: AVANCE_19_FEB_2026.md, CAMBIOS_19_FEB_2026.md, FASE_2_COMPLETADA.md, FASE_3_COMPLETADA.md, FASE_4_COMPLETADA.md, INTEGRACION_FRONTEND_COMPLETADA.md, PENDIENTES_PROXIMAS_SESIONES.md, PLAN_DE_DESARROLLO.md*
