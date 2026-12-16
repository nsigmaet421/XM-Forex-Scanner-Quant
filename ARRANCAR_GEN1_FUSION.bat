@echo off
title GEN-1 EVOLUTION v66.2 - SUPERVISOR WATCHDOG (NUBE / VPS)
cd /d "%~dp0"
:LOOP
echo [%date% %time%] Iniciando GEN-1 EVOLUTION v66.2...
py experimento_tiro_unico_500\bot_gen1_fusion_v61.py
if %errorlevel% equ 0 goto FIN
echo [%date% %time%] [WATCHDOG VPS] Cierre inesperado detectado (codigo %errorlevel%). Reiniciando en 10s...
timeout /t 10 /nobreak >nul
goto LOOP
:FIN
echo [%date% %time%] Bot finalizado limpiamente.
pause
