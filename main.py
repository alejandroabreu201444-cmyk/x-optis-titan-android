@echo off
title X OPTIS TITAN ANDROID - Panel Rapido
:MENU
cls
echo ========================================================
echo   X OPTIS TITAN ANDROID - PRUEBA Y EDICION RAPIDA
echo ========================================================
echo.
echo   [1] Probar la App ahora mismo en pantalla
echo   [2] Abrir main.py en el Bloc de notas para modificarlo
echo   [3] Instalar / Actualizar librerias (Flet y Psutil)
echo   [4] Compilar APK instalable para celular Android
echo.
set /p op="Elige una opcion (1, 2, 3 o 4) y dale a Enter: "

if "%op%"=="1" (
    python "%~dp0main.py"
    pause
    goto MENU
)
if "%op%"=="2" (
    start notepad "%~dp0main.py"
    goto MENU
)
if "%op%"=="3" (
    python -m pip install --upgrade flet flet-cli psutil
    pause
    goto MENU
)
if "%op%"=="4" (
    python -m pip install --upgrade flet-cli
    python -m flet.cli build apk "%~dp0" --android-permissions android.permission.SYSTEM_ALERT_WINDOW
    pause
    goto MENU
)
goto MENU
