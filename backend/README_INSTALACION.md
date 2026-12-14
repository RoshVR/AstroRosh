# 🚀 Guía de Instalación y Configuración - FASE 1

## 📋 Pasos para ejecutar la FASE 1

### 1. Instalar PostgreSQL (si no lo tienes)

**Opción A: Instalación Local en Windows**
```powershell
# Descargar e instalar desde: https://www.postgresql.org/download/windows/
# Durante la instalación, recuerda tu contraseña de postgres
```

**Opción B: Usar PostgreSQL en la nube (Neon.tech - Gratis)**
```
1. Ir a https://neon.tech
2. Crear cuenta gratis
3. Crear nuevo proyecto "AstroRosh"
4. Copiar el connection string
5. Pegar en el archivo .env en DATABASE_URL
```

### 2. Crear la base de datos (si usas PostgreSQL local)

```powershell
# Abrir PowerShell y conectar a PostgreSQL
psql -U postgres

# Dentro de psql, crear la base de datos
CREATE DATABASE astrorosh;

# Salir de psql
\q
```

### 3. Configurar el archivo .env

Editar el archivo `backend/.env` con tus datos:

```env
# Si usas PostgreSQL local:
DATABASE_URL=postgresql://postgres:TU_PASSWORD@localhost:5432/astrorosh

# Si usas Neon.tech:
# DATABASE_URL=postgresql://usuario:password@host.neon.tech:5432/dbname?sslmode=require

SECRET_KEY=desarrollo_secret_key_cambiar_en_produccion
ENVIRONMENT=development
FRONTEND_URL=http://localhost:5500
```

### 4. Instalar dependencias de Python

```powershell
# Navegar al directorio backend
cd backend

# Crear entorno virtual (recomendado)
python -m venv venv

# Activar el entorno virtual
.\venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

### 5. Crear las tablas en la base de datos

```powershell
# Asegúrate de estar en el directorio backend con el venv activado

# Opción 1: Las tablas se crean automáticamente al iniciar el servidor
python -m uvicorn main:app --reload

# Opción 2: Crear manualmente desde Python
python -c "from config.database import init_db; init_db()"
```

### 6. Poblar la base de datos con datos iniciales

```powershell
# Poblar las 78 cartas del Tarot desde el CSV
python migrations/seed_tarot.py

# Poblar datos astrológicos (planetas, signos, casas, aspectos)
python migrations/seed_astro.py
```

### 7. Verificar que todo funciona

```powershell
# Iniciar el servidor
python -m uvicorn main:app --reload

# El servidor debería estar corriendo en http://localhost:8000

# Abrir en el navegador:
# - http://localhost:8000 (mensaje de bienvenida)
# - http://localhost:8000/docs (documentación interactiva de la API)
# - http://localhost:8000/api/test/db (verificar conexión a BD)
```

### 8. Verificar los datos

La respuesta en `/api/test/db` debería mostrar:
```json
{
  "status": "connected",
  "counts": {
    "tarot_cards": 78,
    "planets": 10,
    "signs": 12
  }
}
```

## ✅ Checklist de Verificación

- [ ] PostgreSQL instalado y corriendo (local o Neon.tech)
- [ ] Base de datos `astrorosh` creada
- [ ] Archivo `.env` configurado con DATABASE_URL correcto
- [ ] Entorno virtual creado y activado
- [ ] Dependencias instaladas (`pip install -r requirements.txt`)
- [ ] Tablas creadas en la base de datos
- [ ] 78 cartas de tarot pobladas (seed_tarot.py ejecutado)
- [ ] 10 planetas, 12 signos, 12 casas poblados (seed_astro.py ejecutado)
- [ ] Servidor FastAPI corriendo en http://localhost:8000
- [ ] Endpoint `/api/test/db` muestra conteos correctos

## 🐛 Solución de Problemas Comunes

### Error: "No module named 'config'"
```powershell
# Asegúrate de ejecutar los scripts desde el directorio backend
cd backend
python migrations/seed_tarot.py
```

### Error: "could not connect to server"
```powershell
# Verificar que PostgreSQL está corriendo
# En Windows, revisar Servicios (services.msc)
# Buscar "PostgreSQL" y asegurarse que está "En ejecución"
```

### Error: "database does not exist"
```powershell
# Crear la base de datos manualmente
psql -U postgres -c "CREATE DATABASE astrorosh;"
```

### Error en seed_tarot.py: "No se encontró el archivo CSV"
```powershell
# Verificar que Rider_Waite_Cards.csv existe en la raíz del proyecto
# La ruta debería ser: e:\AstroRoshV3\Rider_Waite_Cards.csv
```

## 📝 Próximos Pasos (FASE 2)

Una vez completada la FASE 1, el siguiente paso será:
- Instalar librerías para cálculos astrológicos (pyswisseph, kerykeion)
- Implementar servicio de geocodificación
- Crear endpoints para cálculos astrológicos reales
- Conectar frontend con backend real

## 🎉 ¡FASE 1 Completada!

Si todos los checkboxes están marcados, **¡felicitaciones!** Has completado exitosamente la FASE 1.

La infraestructura de base de datos está lista y poblada con:
- ✅ 78 cartas del Tarot Rider-Waite
- ✅ 10 planetas con significados
- ✅ 12 signos zodiacales
- ✅ 12 casas astrológicas
- ✅ 6 aspectos principales
- ✅ Interpretaciones básicas del Sol en cada signo

🚀 **Listos para la FASE 2: Cálculos Astrológicos Reales**
