@echo off
chcp 65001 >nul
cd /d "%~dp0"
title XM Scanner - SOLO MEDIANO PLAZO (4h / 1day)
echo ============================================================
echo   XM FOREX SCANNER - MODO: SOLO MEDIANO PLAZO (4h / 1day)
echo ============================================================
echo 1) Escaneo unico ahora mismo
echo 2) Monitor continuo (revisa cada 4 horas)
set /p op=Elige opcion (1 o 2): 
if "%op%"=="2" (
    py escaner_multi.py --modo mediano --monitor
) else (
    py escaner_multi.py --modo mediano --once
)
pause
