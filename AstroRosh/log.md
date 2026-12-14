# AstroRosh Vault Log

## [2026-04-27] init | Base del vault creada
- Se creó la estructura inicial del vault para AstroRosh.
- Se añadieron páginas núcleo para índice, log y temas principales.
- Se reservó una carpeta para fuentes sin modificar.

## [2026-04-27] ingest | CLAUDE.md importado al vault
- Se extrajo conocimiento operativo de CLAUDE.md y se convirtió en páginas del vault.
- Se añadió una regla explícita de mantenimiento del vault en CLAUDE.md.
- Se ampliaron las páginas núcleo para reflejar roles, roadmap, backend, frontend, datos y decisiones.

## [2026-04-27] ingest | ASTROROSH_PROJECT.md convertido en Project Status
- Se sintetizó el documento maestro del proyecto en [wiki/project-status.md](wiki/project-status.md).
- Se registraron fases completadas, pendientes, prioridades, problemas conocidos y decisiones.
- La nota quedó preparada para seguimiento continuo de avances e ideas futuras.

## [2026-04-27] bug-audit | Audios de meditación
- Se revisó el bug "Carpeta frontend/sounds/meditation/ sin archivos".
- Estado actual: `bell.mp3` (~100 KB) y `metronome.mp3` (~1 MB) están presentes y son válidos.
- Faltan 4 archivos referenciados en `index.html`: `nature.mp3`, `ocean.mp3`, `singing-bowl.mp3`, `binaural.mp3`.
- Se actualizó [wiki/bugs.md](wiki/bugs.md) con el estado preciso.

## [2026-05-05] ingest | Consolidación documental y limpieza planificada
- Se revisaron documentos de avance fuera del vault para extraer conocimiento útil antes de depurar archivos.
- Se añadió [wiki/testing.md](wiki/testing.md) como matriz de pruebas y contrato API esperado.
- Se registró inconsistencia documental de rutas IA (interpretación tarot/carta natal) en [wiki/backend.md](wiki/backend.md) y [wiki/bugs.md](wiki/bugs.md).
- Se dejó lista la eliminación de archivos redundantes ya consolidados en `ASTROROSH_PROJECT.md` para reducir ruido.
- Limpieza ejecutada:
	- Eliminados documentos redundantes en raíz: `AVANCE_19_FEB_2026.md`, `CAMBIOS_19_FEB_2026.md`, `FASE_2_COMPLETADA.md`, `FASE_3_COMPLETADA.md`, `FASE_4_COMPLETADA.md`, `INTEGRACION_FRONTEND_COMPLETADA.md`, `PENDIENTES_PROXIMAS_SESIONES.md`, `PLAN_DE_DESARROLLO.md`.
	- Eliminadas carpetas de caché/temporales no canónicas: `backend/pip_cache/`, `backend/Epip_cache/`, `backend/Etmp/`.
	- Eliminada nota plantilla de Obsidian: `AstroRosh/Bienvenido.md`.

## [2026-05-05] research | Paridad de carta natal con sitio de referencia
- Se investigó `https://carta-natal.es/carta.php` y su FAQ técnica para identificar capacidades de cálculo y visualización.
- Se confirmó que la referencia permite configurar sistema de casas, aspectos, orbes y planetas/puntos opcionales, además de modos horarios HL/UT/LMT.
- Se comparó con la implementación actual en AstroRosh y se documentó la brecha de paridad en [wiki/astrologia-paridad.md](wiki/astrologia-paridad.md).
- Conclusión registrada: sí es viable alcanzar ese nivel con el stack actual, priorizando API natal avanzada, panel de opciones, renderer SVG v2 y persistencia por rol.

## [2026-05-06] feature | Astro API v2 - Configuración Avanzada COMPLETADA ✅
- **Implementación exitosa** de `/api/astro/natal-chart-v2` con soporte para parámetros astrológicos avanzados.
- **Archivos modificados**:
  - `backend/schemas/astro.py`: Nuevas clases Pydantic (NatalChartRequestV2, NatalChartResponseV2, AspectInterpretation, ConfigurationUsed)
  - `backend/services/astro_calculator.py`: Funciones v2 (calculate_natal_chart_v2, _filter_planets_by_selection, _filter_aspects_by_config, _generate_aspect_interpretations)
  - `backend/routes/astro.py`: Endpoint v2 con validaciones y manejo de errores
  - `frontend/js/api-config.js`: Método cliente AstroAPI.calcularCartaNatalV2()
- **Características implementadas**:
  - ✅ Selección de sistema de casas (placidus, koch, campanus, regiomontanus, topocentric, whole, equal, porphyrius)
  - ✅ Modos de tiempo (HL, UT, LMT)
  - ✅ Filtro de planetas (sun, moon, mercury, venus, mars, jupiter, saturn, uranus, neptune, pluto, north_node, chiron)
  - ✅ Selección de aspectos (conjunction, opposition, trine, square, sextile, quincunx, sesquisquare, semi_sextile)
  - ✅ Perfiles de órbitas (default, tight, wide, custom)
  - ✅ Interpretaciones de aspectos (armónico, tenso, neutro)
  - ✅ Rastreo de configuración aplicada (configuration_used)
- **Validaciones**: House system, time_mode, planetas válidos, órbitas en rango 0-30°
- **Testing**: ✅ Prueba exitosa con Rosh (1986-09-16 17:55 Mexico City) - endpoint responde con todos los campos v2
- **Documentación**: [ASTRO_API_V2_COMPLETADA.md](ASTRO_API_V2_COMPLETADA.md) con ejemplos de uso y comparativa v1 vs v2
- **Backend status**: ✅ Servidor operacional en http://localhost:8000

## [2026-12-14] deployment | Version V3 publicada en GitHub
- Se inicializó Git en el workspace y se añadió `https://github.com/RoshVR/AstroRosh.git` como remoto.
- El repositorio remoto contenía una versión previa distinta; se conservó su historial en la rama `legacy-master`.
- Se integró la versión actual V3 en `master` mediante un merge con historiales no relacionados.
- Commits publicados: `6d57dfd` (snapshot V3) y `3fa42db` (integración con la versión anterior).
- Se añadió `.gitignore` y se excluyó `backend/.env`; el archivo de ejemplo quedó sin credenciales reales.
- Seguridad pendiente: rotar la API key que estaba almacenada localmente en `backend/.env` antes de reutilizarla.

## Formato sugerido para nuevas entradas
- ## [YYYY-MM-DD] ingest | Título de la fuente
- ## [YYYY-MM-DD] query | Tema o pregunta
- ## [YYYY-MM-DD] lint | Revisión del vault

Mantén este archivo append-only siempre que sea posible.