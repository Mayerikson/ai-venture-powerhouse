@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (echo Python Launcher py nao encontrado. Instale Python 3.11+. & exit /b 1)
py -3 --version
if errorlevel 1 (echo Python 3.11+ nao encontrado. & exit /b 1)
if not exist ".venv\Scripts\python.exe" (
  py -3 -m venv .venv
  if errorlevel 1 exit /b 1
)
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 exit /b 1
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 exit /b 1
echo Instalacao concluida.
endlocal
