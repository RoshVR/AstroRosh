# Backend

## Alcance

Notas del backend de AstroRosh: rutas, servicios, modelos, seeds, validaciones y comportamiento de la API.

## Superficie actual

- Astrología: carta natal, tránsitos, revolución solar, planetas, casas, aspectos y geocodificación.
- Tarot: listado de cartas, cartas por tipo, carta del día, búsqueda y lecturas diarias/de tres cartas.
- Chat IA: mensaje conversacional y endpoints de interpretación de tarot y carta natal.
- Health check para el servicio de chat.

## Servicios y datos

- `astro_calculator.py` centraliza los cálculos astronómicos.
- `geocoding.py` resuelve ubicaciones con OpenStreetMap/Nominatim.
- `tarot_reader.py` contiene la lógica de lecturas y extracción de cartas.
- `ai_service.py` encapsula la integración con OpenAI.
- `seed_data.py` puebla la base desde CSV y datos base.

## Reglas actuales

- El backend debe devolver datos listos para que el frontend genere la experiencia sin fetch directo en secciones.
- La IA debe poder recibir contexto de historial de usuario cuando el sistema de roles esté activo.
- Las interpretaciones generadas por IA deben almacenarse con relación al usuario.
- Cuando exista autenticación, el backend debe exponer el resumen de historial del usuario.

## Temas a registrar

- Endpoints nuevos o modificados.
- Cambios en modelos o esquemas.
- Problemas de integración o errores repetibles.
- Decisiones sobre autenticación, límites o contexto de IA.

## Pruebas y contrato de API

- Existen guías de prueba manual por PowerShell para astrología, tarot y chat IA.
- Se recomienda mantener una matriz de verificación por endpoint (health, payload mínimo, respuesta esperada y errores comunes).
- Hay una inconsistencia documental en rutas de interpretación IA que debe normalizarse para evitar fallos de integración:
	- Variante A documentada: `/api/chat/interpret-tarot` y `/api/chat/interpret-natal-chart`.
	- Variante B documentada: `/api/chat/interpret/tarot` y `/api/chat/interpret/natal-chart`.

La normalización de rutas y documentación es prioritaria antes de cerrar Fase 5.

## Pendientes relevantes

- Implementar `backend/routes/auth.py` con `register`, `login`, `logout`, `me`.
- Añadir middleware o decoradores para validar rol y límites.
- Incorporar `GET /api/user/me/resumen`.
- Guardar interpretaciones y preguntas en tablas de historial.

## Relacionado

- [Architecture](architecture.md)
- [Roles](roles.md)
- [Data Model](data-model.md)
- [Decisions](decisions.md)
- [Bugs](bugs.md)
- [Testing](testing.md)