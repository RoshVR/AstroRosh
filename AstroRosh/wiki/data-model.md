# Data Model

## Alcance

Notas de base de datos, tablas, relaciones, seeds y datos de referencia.

## Tablas activas

- `tarot_cards` - 78 cartas Rider-Waite.
- `astro_planets` - planetas/significados base.
- `astro_signs` - signos zodiacales.
- `astro_houses` - casas astrológicas.
- `astro_aspects` - aspectos planetarios.
- `astro_interpretations` - tabla creada pero aún vacía.

## Tablas de roles

- `users` - autenticación, perfil y rol.
- `user_readings` - historial de lecturas de tarot.
- `user_charts` - historial de cartas natales.
- `user_questions` - preguntas al chat con límites diarios.
- `monthly_transits` - tránsitos mensuales de Consultante.
- `subscriptions` - estado de suscripción Premium.

## Reglas de datos

- Las interpretaciones con IA deben guardarse asociadas al usuario.
- El usuario Premium debe poder reutilizar historial como contexto.
- El backend necesita un resumen compacto del historial para no exceder tokens.
- Los datos semilla son parte del arranque operativo del proyecto.

## Temas a registrar

- Esquemas de tablas activas.
- Relación entre usuarios, lecturas y contexto.
- Datos semilla y archivos fuente.
- Cambios de estructura que afecten a backend o frontend.

## Pendientes relevantes

- Poblar `astro_interpretations` con significados generados o revisados.
- Definir migraciones de autenticación y roles.
- Registrar el esquema de resumen de historial del usuario.

## Relacionado

- [Architecture](architecture.md)
- [Backend](backend.md)
- [Decisions](decisions.md)
- [Roles](roles.md)