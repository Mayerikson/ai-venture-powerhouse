@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" call setup.cmd
if errorlevel 1 exit /b 1
".venv\Scripts\python.exe" -m pytest
if errorlevel 1 (echo TESTES FALHARAM. Nao faca commit. & exit /b 1)
echo TESTES APROVADOS.
endlocal
