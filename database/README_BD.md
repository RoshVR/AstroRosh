# 🔧 INSTRUCCIONES PARA CONFIGURAR LA BASE DE DATOS

## Opción 1: Desde pgAdmin (RECOMENDADO)

1. Abre **pgAdmin 4**
2. Conéctate a tu servidor PostgreSQL local
3. Clic derecho en "Databases" → "Create" → "Database..."
4. Configuración:
   - Database name: `astrorosh`
   - Owner: `postgres`
   - Encoding: `UTF8`
5. Clic en "Save"

## Opción 2: Desde la línea de comandos

Si tienes psql en el PATH, ejecuta:

```bash
psql -U postgres
```

Luego dentro de psql:

```sql
CREATE DATABASE astrorosh;
\q
```

## Opción 3: Ejecutar el script SQL

1. Abre pgAdmin 4
2. Conéctate a PostgreSQL
3. Click derecho en el servidor → "Query Tool"
4. Abre el archivo `database/create_database.sql`
5. Ejecuta (F5 o botón Play)

---

## Verificar la base de datos

Para verificar que la base de datos se creó correctamente:

1. Abre pgAdmin
2. Busca "astrorosh" en la lista de databases
3. ✅ Si aparece, está listo para continuar

---

## Configurar credenciales

Edita el archivo `backend/.env` con tus credenciales:

```env
DATABASE_URL=postgresql://TU_USUARIO:TU_PASSWORD@localhost:5432/astrorosh
```

Por defecto es:
```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/astrorosh
```

Cambia `postgres:postgres` por `TU_USUARIO:TU_PASSWORD`
