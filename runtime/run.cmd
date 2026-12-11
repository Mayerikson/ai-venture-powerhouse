@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" call setup.cmd
if errorlevel 1 exit /b 1
if not defined AVC_API_KEY (
  for /f %%K in ('".venv\Scripts\python.exe" -c "import secrets; print(secrets.token_urlsafe(32))"') do set "AVC_API_KEY=%%K"
)
if not defined AVC_FOUNDER_ID set "AVC_FOUNDER_ID=Mayerikson"
if not defined AVC_DB_PATH set "AVC_DB_PATH=%CD%\data\avc.sqlite3"
echo.
echo AVC Runtime Foundation 001
echo API: http://127.0.0.1:8787
echo Swagger: http://127.0.0.1:8787/docs
echo Chave desta sessao (nao compartilhe):
echo %AVC_API_KEY%
echo.
echo CTRL+C para encerrar.
".venv\Scripts\python.exe" -m uvicorn avc.main:app --app-dir src --host 127.0.0.1 --port 8787
endlocal
