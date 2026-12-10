@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo === INSTALADOR XM FOREX SCANNER FINAL v6.0.0 ===
where py >nul 2>nul
if %errorlevel%==0 (set PY=py) else (set PY=python)
%PY% -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
if not exist .env copy .env.example .env
echo.
echo LISTO. Edita .env y pega tu clave de Twelve Data.
echo Despues usa INICIAR.bat (doble clic).
pause
