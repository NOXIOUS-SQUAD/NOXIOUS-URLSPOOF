@echo off
setlocal
cd /d "%~dp0"

echo ========================================
echo        Instalando dependencias
echo ========================================

if not exist ".venv\Scripts\python.exe" (
    where py >nul 2>&1
    if not errorlevel 1 (
        echo Creando entorno virtual...
        py -3 -m venv .venv
    ) else (
        where python >nul 2>&1
        if errorlevel 1 (
            echo ERROR: Python 3 no esta instalado o no esta en PATH.
            echo Instala Python desde https://www.python.org/downloads/
            pause
            exit /b 1
        )
        echo Creando entorno virtual...
        python -m venv .venv
    )
    if errorlevel 1 (
        echo ERROR: No se pudo crear el entorno virtual.
        pause
        exit /b 1
    )
)

echo Instalando dependencias...
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: No se pudieron instalar las dependencias.
    pause
    exit /b 1
)

echo Iniciando NOXIOUS URLSPOOF...
.venv\Scripts\python.exe main.py
pause