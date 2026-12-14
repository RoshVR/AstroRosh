# Testing

## Alcance

Matriz operativa de pruebas manuales para validar astrologia, tarot y chat IA desde backend y su contrato esperado hacia frontend.

## Cobertura actual documentada

- Health check de chat IA: disponibilidad de servicio y modelo configurado.
- Chat conversacional: tono, estructura y longitud de respuesta.
- Interpretacion IA de tarot: payload con cartas + pregunta + tipo de lectura.
- Interpretacion IA de carta natal: payload con datos personales, planetas, aspectos y elementos.
- Carta natal astrológica completa: datos personales, planetas, casas y aspectos.

## Riesgos de contrato detectados

- Hay dos variantes documentadas para endpoints de interpretacion IA:
  - `/api/chat/interpret-tarot` y `/api/chat/interpret-natal-chart`
  - `/api/chat/interpret/tarot` y `/api/chat/interpret/natal-chart`
- Debe definirse una sola convención y actualizar documentación y cliente HTTP en conjunto.

## Checklist sugerido por endpoint

- URL y metodo correctos.
- Esquema minimo de request.
- Campos obligatorios de response.
- Caso de error esperado (4xx/5xx) y mensaje legible.
- Compatibilidad con consumo desde `api-config.js`.

## Relacionado

- [Backend](backend.md)
- [Frontend](frontend.md)
- [Bugs](bugs.md)
- [Project Status](project-status.md)
