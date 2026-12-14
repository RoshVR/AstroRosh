# Roles

## Modelo freemium

AstroRosh usa tres niveles de acceso:

- Invitado
- Registrado gratis
- Consultante Premium

## Reglas por rol

### Invitado

- Puede consultar datos genéricos de la base.
- No requiere autenticación.
- No conserva historial persistente.

### Registrado

- Requiere autenticación con JWT.
- Tiene límites diarios controlados por fecha.
- Guarda parte del historial en tablas de usuario.

### Consultante

- Usa el mismo sistema de autenticación con flag premium.
- Tiene límites más amplios para astrología, tarot y chat.
- Puede reutilizar historial completo como contexto de IA.

## Objetivo del flujo

El diseño del producto debe empujar gradualmente al usuario hacia registro o suscripción, sin romper la utilidad de la experiencia gratuita.

## Relacionado

- [Overview](overview.md)
- [Backend](backend.md)
- [Frontend](frontend.md)
- [Data Model](data-model.md)
- [Roadmap](roadmap.md)