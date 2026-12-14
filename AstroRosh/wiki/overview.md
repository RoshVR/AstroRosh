# Overview

Resumen vivo del proyecto AstroRosh.

## Propósito

AstroRosh es una web personal de astrología y tarot con enfoque freemium. El objetivo es ofrecer lecturas útiles, una experiencia visual cuidada y un camino gradual hacia registro o suscripción.

## Estado actual

- Backend FastAPI activo con endpoints de astrología, tarot y chat IA.
- Frontend SPA conectado al backend mediante `api-config.js`.
- Base de datos PostgreSQL poblada con cartas, planetas, signos, casas y aspectos.
- Pendientes grandes: autenticación, límites por rol, historial persistente y contexto de IA.

## Objetivo de producto

- Diseño oscuro/místico, responsive y mobile-first.
- Navegación simple con secciones dentro de una sola SPA.
- Progresión de usuario: Invitado -> Registrado -> Consultante.
- Guardado de historial para que la IA use contexto acumulado.

## Estado del vault

- Índice: [index.md](../index.md)
- Log: [log.md](../log.md)
- Fuentes: [sources/](../sources/)
- Wiki: [wiki/](./)

## Temas relacionados

- [Architecture](architecture.md)
- [Roles](roles.md)
- [Backend](backend.md)
- [Frontend](frontend.md)
- [Data Model](data-model.md)
- [Roadmap](roadmap.md)
- [Decisions](decisions.md)
- [Bugs](bugs.md)