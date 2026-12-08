@echo off
cd /d "%~dp0"
where ollama >nul 2>nul
if errorlevel 1 (echo Instala Ollama desde https://ollama.com/download/windows y vuelve a ejecutar este archivo.& pause & exit /b 1)
echo Se descargara el modelo local qwen2.5:3b si no esta instalado.
ollama pull qwen2.5:3b
if errorlevel 1 (echo No se pudo preparar el modelo. Comprueba que Ollama esta abierto.& pause & exit /b 1)
call INICIAR_APOLO.cmd
