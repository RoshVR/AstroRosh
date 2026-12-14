# AstroRosh V3

Página web personal de Astrología y Tarot.

## Documentación del proyecto

- **`CLAUDE.md`** — Instrucciones para IA (Claude Code / VS Code). Leer antes de cualquier sesión de desarrollo.
- **`ASTROROSH_PROJECT.md`** — Estado actual del proyecto: qué funciona, qué falta, en qué orden trabajar.

## Inicio rápido

### Backend
```bash
cd backend
.\venv\Scripts\activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend
Abrir `frontend/index.html` con Live Server en VS Code (puerto 5500).

### URLs
- API: http://localhost:8000
- Docs: http://localhost:8000/docs
- Frontend: http://localhost:5500
