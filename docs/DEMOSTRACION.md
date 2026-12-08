# Demostración de APOLO LAW FIRM

## Materiales vigentes

- [Visor interactivo](../Demostracion_interactiva.html): ocho pantallas, seis agentes en español, entrada, salida, ajustes y resultado. Conserva íntegra la [traza histórica](../evidencias/historico/inferencia_48112277383.json) de la décima ejecución. No llama a Ollama ni necesita internet.
- [Vídeo](../Demo_APOLO.mp4): 70 segundos, H.264, sin audio. Reproduce esa misma ejecución histórica en la interfaz azul, con el tiempo comprimido. No es una inferencia nueva.
- [Guía del equipo](Guia_del_equipo.pdf) y [guía de clase](GUIA_CLASE.md): instalación, reparto, ejemplos y preparación de la defensa.
- [Entrega académica ZIP](../descargables/Entrega_Academica_APOLO.zip): incluye los materiales y las capturas actuales.

## Cómo presentarlo

Abrir el software e iniciar AL-032 con Ollama si se ha ensayado previamente. Para explicar todo el flujo en el tiempo disponible, usar el visor o el vídeo de AL-026. Identificar las reproducciones como históricas; el motor de reglas no es IA generativa. Mostrar una cláusula, su riesgo, la referencia y el borrador. El abogado debe revisar las propuestas: en la décima ejecución se retiraron las tres, y se mantuvo una falsa contradicción de importes.

La [ejecución original de Actions](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/48112277383) completó seis etapas en 680,041 segundos. El éxito técnico no acredita precisión jurídica. La declaración de IA y las limitaciones se conservan en los documentos.

## Regeneración para desarrollo

Con Python 3.10+, Go, LibreOffice, ffmpeg, Playwright, Chromium, python-pptx, reportlab y Pillow disponibles:

```bash
python test_demostracion.py
python reconstruir_entrega.py
python test_paquetes.py
```

El script captura la aplicación con la traza histórica, actualiza los documentos, genera el vídeo, reconstruye los paquetes y calcula el manifiesto. No realiza inferencia nueva. Para regenerar solo el ZIP académico a partir de los materiales publicados: `python reconstruir_entrega.py --solo-zip`. Se conservan las capturas vigentes del ZIP anterior si no se han generado nuevas.

Las capturas y las pruebas nuevas se conservan como artefactos de CI o archivos locales ignorados. Los vídeos anteriores, el primer visor, sus scripts y los resultados antiguos están en el [archivo histórico](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/tree/9133dff29b1de0bdca97077b1ec8cb750a13a94c/); no se usan para la distribución actual.
