# Frontend

## Alcance

Notas de la SPA, navegación, secciones, interacciones y cliente HTTP.

## Patrón de la SPA

- `index.html` es el único HTML y contiene secciones que se muestran u ocultan con JavaScript.
- La navegación está centralizada en `main.js` y no recarga la página.
- Secciones principales: `home-section`, `astrologia-section`, `tarot-section`, `meditacion-section`, `blog-section`.

## Cliente HTTP

- Todo acceso a backend debe pasar por `api-config.js`.
- No usar `fetch()` directo en archivos de sección.
- Los objetos globales principales son `AstroAPI`, `TarotAPI` y `ChatAPI`.

## Astrología visual

- `astrologia.js` traduce nombres de planetas, signos y aspectos desde los datos del backend.
- El gráfico SVG de carta natal usa coordenadas fijas y radios bien definidos.
- Las casas se calculan con posiciones reales del backend.
- Los planetas tienen sistema anti-colisión y los aspectos se codifican por color.

## Reglas visuales

- Mantener diseño oscuro/místico.
- Priorizar responsive design para mobile, tablet y desktop.
- No introducir dependencias pesadas si el SVG nativo ya resuelve el problema.

## Temas a registrar

- Flujo de navegación y secciones visibles.
- Integración con la API.
- Problemas visuales o de responsive design.
- Componentes o pantallas que se añadan más adelante.

## Pendientes relevantes

- Integrar sinastría, revolución solar y tránsitos en la UI.
- Afinar visualización de planetas en el SVG si reaparece el problema.
- Añadir entradas visuales para interpretación con IA cuando el backend esté listo.

## Relacionado

- [Architecture](architecture.md)
- [Backend](backend.md)
- [Roles](roles.md)
- [Overview](overview.md)
- [Bugs](bugs.md)