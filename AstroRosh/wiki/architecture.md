# Architecture

## Capas

- Frontend SPA en HTML + TailwindCSS CDN + Vanilla JS.
- Animaciones con Anime.js e iconografía con Font Awesome 6.
- Backend en Python 3.11 con FastAPI 0.109, SQLAlchemy 2.0 y servicios propios.
- Base de datos PostgreSQL.
- Cálculos astrológicos con Kerykeion y pyswisseph.
- IA con OpenAI y geocodificación con Geopy/Nominatim.
- Fuentes y referencias guardadas aparte del contenido wiki.

## Convenciones

- No usar `fetch()` directo en secciones del frontend; todo pasa por `api-config.js`.
- La carta natal se dibuja con SVG nativo para tener control total sobre capas y posiciones.
- Las páginas wiki deben mantenerse pequeñas, enlazadas y con títulos estables.
- Las fuentes originales no se editan; el conocimiento vivo se consolida en la wiki.

## Reglas de mantenimiento

- Las fuentes originales no se editan.
- Las conclusiones útiles se consolidan en páginas wiki.
- Las contradicciones se documentan, no se esconden.
- Si una idea se repite, merece su propia página.

## Relacionado

- [Overview](overview.md)
- [Roles](roles.md)
- [Backend](backend.md)
- [Frontend](frontend.md)
- [Data Model](data-model.md)
- [Roadmap](roadmap.md)