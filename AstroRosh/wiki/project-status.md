# Project Status

## Fuente

Esta nota sintetiza [ASTROROSH_PROJECT.md](../ASTROROSH_PROJECT.md) y funciona como el seguimiento vivo del proyecto dentro del vault.

## Estado general

- Progreso estimado: ~70% hacia MVP funcional.
- Tiempo invertido: ~9 horas de desarrollo activo.
- Última sesión registrada en el documento maestro: 21 de febrero de 2026.

## Fases

### Completadas

- Fase 1: Infraestructura y BD.
- Fase 2: Cálculos astrológicos reales.
- Fase 3: Tarot con datos reales.
- Fase 4: Chat IA.
- Fase 4.5: Integración Frontend-Backend.

### Pendientes

- Fase 5: Tarot + Astro con IA personalizada.
- Fase 6: Sistema de autenticación.
- Fase 7: Límites de acceso por rol.
- Fase 8: Audio y multimedia.
- Fase 9: Despliegue a producción.

## Qué funciona hoy

### Backend

- 21 endpoints activos.
- Cálculos astronómicos reales con Kerykeion.
- Geocodificación con Nominatim.
- Base de datos poblada con tarot y capas astrológicas base.
- Chat con OpenAI con personalidad mística.

### Frontend

- Carta natal con gráfico SVG profesional.
- Biblioteca astrológica.
- Oráculo de tarot con 78 cartas.
- Biblioteca de tarot con filtros y modales.
- Chat IA flotante.

## Prioridades actuales

1. Completar la integración astrológica en frontend.
2. Afinar la visualización del gráfico SVG.
3. Poblar `astro_interpretations`.
4. Integrar IA en tarot y carta natal desde el frontend.
5. Añadir audio de meditación.
6. Construir autenticación, límites y contexto persistente.
7. Preparar despliegue a producción.

## Problemas conocidos

- Planetas no visibles correctamente en el gráfico SVG.
- `astro_interpretations` vacía.
- Audio de meditación sin archivos.
- Sinastría, revolución solar y tránsitos sin integrar en frontend.
- Sistema de autenticación aún no implementado.

## Decisiones ya fijadas

- Frontend sin build, usando TailwindCSS por CDN.
- SVG nativo para la carta natal.
- Kerykeion sobre pyswisseph directo.
- Nominatim gratis para geocodificación.
- Blog en pausa hasta que haya contenido real.
- El historial de IA debe guardarse para contexto futuro.

## Cómo usar esta nota

- Actualiza esta página cuando cambie el estado de fases, prioridades, bugs o decisiones.
- Si una conversación aporta un avance, un bloqueo o una nueva idea importante, refléjalo aquí y en [log.md](../log.md).
- Mantén esta nota como el resumen maestro, y deriva los detalles a páginas temáticas cuando crezcan.

## Repositorio

- Remoto: `https://github.com/RoshVR/AstroRosh.git`
- Rama principal: `master`, integrada con la versión actual V3.
- Rama `legacy-master`: conserva el estado histórico previo del repositorio.
- Configuración privada: `backend/.env` excluido por Git; usar `backend/.env.example` como plantilla.

## Relacionado

- [Overview](overview.md)
- [Architecture](architecture.md)
- [Roles](roles.md)
- [Backend](backend.md)
- [Frontend](frontend.md)
- [Data Model](data-model.md)
- [Roadmap](roadmap.md)
- [Decisions](decisions.md)
- [Bugs](bugs.md)