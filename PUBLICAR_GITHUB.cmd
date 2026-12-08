@echo off
setlocal
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0PUBLICAR_GITHUB.ps1"
set "result=%errorlevel%"
if not "%result%"=="0" echo No se ha completado la publicacion. Lee el mensaje anterior.
pause
exit /b %result%
