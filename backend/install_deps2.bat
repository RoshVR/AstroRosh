@echo off
REM Configurar variables de entorno para usar disco E:
set TMP=E:\tmp
set TEMP=E:\tmp
set PIP_CACHE_DIR=E:\pip_cache

REM Activar entorno virtual
call venv\Scripts\activate.bat

REM Instalar primero paquetes sin compilación
echo Instalando paquetes base...
python -m pip install --cache-dir E:\pip_cache ^
    fastapi ^
    uvicorn[standard] ^
    psycopg2-binary ^
    sqlalchemy ^
    alembic ^
    pydantic ^
    pydantic-settings ^
    python-dotenv ^
    python-multipart ^
    geopy ^
    pytz ^
    openai

echo.
echo Instalando kerykeion (puede requerir compilación)...
python -m pip install --cache-dir E:\pip_cache kerykeion

echo.
echo Intentando instalar pyswisseph y timezonefinder...
python -m pip install --cache-dir E:\pip_cache pyswisseph timezonefinder

echo.
echo === Instalación completada ===
pip list

pause
