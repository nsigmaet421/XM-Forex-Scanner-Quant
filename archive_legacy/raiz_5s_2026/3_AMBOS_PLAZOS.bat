@echo off
chcp 65001 >nul
cd /d "%~dp0"
title XM Scanner - AMBOS PLAZOS (Corto + Mediano)
echo ============================================================
echo   XM FOREX SCANNER - MODO DUAL: CORTO + MEDIANO PLAZO
echo ============================================================
echo 1) Escaneo unico en ambos horizontes ahora mismo
echo 2) Monitor continuo dual (revisa cada 1 hora)
set /p op=Elige opcion (1 o 2): 
if "%op%"=="2" (
    py escaner_multi.py --modo ambos --monitor
) else (
    py escaner_multi.py --modo ambos --once
)
pause
