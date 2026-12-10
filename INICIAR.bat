@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist .venv (
  echo Falta instalar. Ejecuta primero INSTALAR.bat
  pause
  exit /b
)
call .venv\Scripts\activate.bat
:menu
cls
echo ==== XM FOREX SCANNER FINAL v6.0.0 (solo analisis y simulacion) ====
echo 1^) Escanear una vez
echo 2^) Monitor continuo (Ctrl+C para detener)
echo 3^) Panel visual (Streamlit)
echo 4^) Validacion Etapa 5 (backtest + Monte Carlo)
echo 5^) Pruebas de fontaneria
echo 6^) Salir
set /p op=Opcion:
if "%op%"=="1" python main.py --once & pause & goto menu
if "%op%"=="2" python main.py --monitor & pause & goto menu
if "%op%"=="3" streamlit run dashboard.py & pause & goto menu
if "%op%"=="4" python run_etapa5.py & pause & goto menu
if "%op%"=="5" python probar_etapa5.py & pause & goto menu
if "%op%"=="6" exit /b
goto menu
