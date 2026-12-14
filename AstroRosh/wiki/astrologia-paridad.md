# Astrologia Paridad

## Objetivo

Determinar si AstroRosh puede alcanzar un resultado de calculo y visualizacion equivalente al de `carta-natal.es/carta.php` (referencia: rueda en `carta natal rosh.pdf`).

## Hallazgos de investigacion

### Lo observado en carta-natal.es

- Permite ingreso de datos natales con fecha, hora, pais/ciudad y coordenadas manuales.
- Soporta modos de hora HL, UT y LMT.
- Expone configuracion de:
  - sistema de casas,
  - planetas/puntos a mostrar,
  - aspectos seleccionables,
  - orbes configurables por aspecto/planeta.
- Ajusta conversion horaria con contexto historico de husos y cambios de horario de verano.
- El grafico incluye:
  - rueda zodiacal detallada,
  - casas y cusps,
  - aspectos con codificacion por color,
  - tablas auxiliares (planetas en signos/casas, casas, aspectos con orbe).

### Lo que ya tiene AstroRosh

- Backend con calculo natal real usando Kerykeion + pyswisseph.
- Geocodificacion y zona horaria por lugar.
- Frontend con rueda SVG, signos, casas, planetas y lineas de aspectos.
- Integracion operacional del endpoint `POST /api/astro/natal-chart`.

## Brecha actual (lo que falta para paridad real)

1. Opciones avanzadas de calculo en backend y frontend:
- Seleccion de sistema de casas por usuario.
- Seleccion de planetas/puntos a incluir (Quiron, Nodo, Lilith, etc.).
- Seleccion de aspectos y control de orbes por tipo de aspecto y por planeta.

2. Precisión temporal y modos de hora:
- Soporte explicito de HL/UT/LMT en request.
- Manejo historico robusto de timezone/DST por fecha y lugar.
- Validadores de entrada mas estrictos para formatos horarios y rangos.

3. Datos tecnicos y tablas de salida:
- Incluir estado aplicativo/separativo/partil en aspectos.
- Exponer tabla de cusps con longitud ecliptica formateada.
- Exponer tabla de planetas con marcadores R/E y metadatos completos.

4. Grafico de carta (paridad visual):
- Marcas de grados/minutos mas finas y consistentes con carta tradicional.
- Etiquetado tecnico adicional (AC, MC, DC, IC, nodos y puntos opcionales).
- Mejor control de colisiones de glifos y posicion de lineas de aspecto.
- Panel de filtros para ocultar/mostrar aspectos en vivo.

5. Persistencia para registrados y premium:
- Autenticacion no implementada aun (Fase 6).
- Falta guardar historico de cartas natales por usuario en tablas operativas.
- Falta guardar configuracion de calculo (casa, orbes, aspectos, puntos) por usuario.
- Falta control de limites por rol (Fase 7).

## Conclusión

Si, es posible lograr un grafico y calculo al nivel de referencia con la arquitectura actual.

No requiere cambiar de stack: FastAPI + Kerykeion/pyswisseph + SVG nativo es suficiente.

Lo critico es cerrar la brecha de opciones de calculo, precision temporal, tablas tecnicas y persistencia por usuario/rol.

## Plan minimo recomendado (Astrologia)

1. API natal v2 con configuracion avanzada:
- house_system
- time_mode (HL/UT/LMT)
- selected_points
- selected_aspects
- orb_profile

2. UI de opciones antes del calculo:
- panel avanzado plegable
- presets: basico / clasico / avanzado

3. Renderer SVG v2:
- escalas de grados refinadas
- filtros de aspecto en tiempo real
- exportar PNG/PDF del grafico

4. Persistencia:
- guardar carta y configuracion cuando el usuario este autenticado
- habilitar historico y re-calculo con los mismos parametros

## Relacionado

- [Backend](backend.md)
- [Frontend](frontend.md)
- [Data Model](data-model.md)
- [Roadmap](roadmap.md)
- [Project Status](project-status.md)
