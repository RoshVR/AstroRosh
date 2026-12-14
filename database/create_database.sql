-- Script para crear la base de datos AstroRosh en PostgreSQL
-- Ejecutar desde pgAdmin o desde psql

-- 1. Crear la base de datos
CREATE DATABASE astrorosh
    WITH
    OWNER = postgres
    ENCODING = 'UTF8'
    LC_COLLATE = 'Spanish_Spain.1252'
    LC_CTYPE = 'Spanish_Spain.1252'
    TABLESPACE = pg_default
    CONNECTION LIMIT = -1;

COMMENT ON DATABASE astrorosh
    IS 'Base de datos para AstroRosh - Sistema de Astrología y Tarot';
