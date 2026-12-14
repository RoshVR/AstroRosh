@echo off
REM Configurar variables de entorno para usar disco E:
set TMP=E:\tmp
set TEMP=E:\tmp
set PIP_CACHE_DIR=E:\pip_cache

REM Activar entorno virtual
call venv\Scripts\activate.bat

REM Instalar dependencias
echo Instalando dependencias desde requirements.txt...
echo Usando TMP=%TMP%
echo Usando TEMP=%TEMP%
echo Usando PIP_CACHE_DIR=%PIP_CACHE_DIR%

python -m pip install -r requirements.txt --cache-dir E:\pip_cache

pause
