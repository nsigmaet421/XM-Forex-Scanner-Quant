@echo off
chcp 65001 >nul
cd /d "%~dp0"
title XM Scanner - SOLO CORTO PLAZO (1h / 4h)
echo ============================================================
echo   XM FOREX SCANNER - MODO: SOLO CORTO PLAZO (1h / 4h)
echo ============================================================
echo 1) Escaneo unico ahora mismo
echo 2) Monitor continuo (revisa cada 1 hora)
set /p op=Elige opcion (1 o 2): 
if "%op%"=="2" (
    py escaner_multi.py --modo corto --monitor
) else (
    py escaner_multi.py --modo corto --once
)
pause
