# Demostración para la defensa oral

## Material audiovisual actualizado

- [Demostracion_interactiva.html](../Demostracion_interactiva.html): ocho pantallas con el caso, los seis agentes y el resultado. Contiene la traza íntegra de la décima ejecución en JSON, con explicaciones separadas y originales desplegables. Navegación sin red ni dependencias. Se comprobó en Chromium con contenido cargado en modo offline; no se pudo abrir file:// en el entorno de creación por restricciones del navegador. La prueba de doble clic queda para el portátil del grupo.
- [Demo_APOLO.mp4](../Demo_APOLO.mp4): 70 segundos, 1920 × 1080, H.264, sin audio. Capturas de la aplicación actual reproduciendo la décima inferencia histórica, con tiempo comprimido; no grabación de una inferencia nueva. Se comprobó la decodificación completa.
- [Guía del equipo](Guia_del_equipo.pdf): 9 páginas: instalación Mac, campos, casos AL-026 y AL-032, seis agentes, ensayo, ocho requisitos docentes, evidencias y preguntas. No asigna agentes a personas.

## Material anterior (tercera ejecución)

- `Demostracion_AL026.html`: visor navegable y autónomo de la tercera ejecución generativa real de AL-026. Puede abrirse sin Ollama ni conexión. Permite mostrar el expediente, los seis agentes, sus tiempos, salidas de trabajo, entradas, respuestas originales y ajustes registrados. Los enlaces a fuentes oficiales requieren internet si se pulsan. El visor no llama al modelo, no aprueba contratos y no modifica la evidencia.
- `Demo_Generativa_AL026.mp4`: montaje de siete capturas reales de ese visor, 60 segundos, 1440 × 1000, sin audio. El rótulo permanente identifica que se trata de una reproducción histórica, no de una inferencia en directo. La versión anterior `Demo_Apolo_Law_Firm.mp4` conserva la demostración del motor de reglas y no se debe confundir con esta.
- `evidencias/demo/`: las siete capturas utilizadas y el registro de pruebas.

## Procedencia y límites

La fuente es [GitHub Actions 48088222904](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/48088222904), ejecutada con Qwen2.5:3b y Ollama 0.40.21. La traza original está archivada en `evidencias/historico/inferencia_48088222904.json`. El generador comprueba su SHA-256 antes de mostrarla. Se añaden por separado las observaciones de la revisión posterior recogidas en `REVISION_48088222904.md`; no se altera ninguna salida del modelo. El visor corresponde a la versión probada, no necesariamente a la revisión más reciente del coordinador.

La inferencia duró 450,562 segundos y registró 10.403 tokens, seis llamadas y nueve ajustes deterministas. Las tres referencias requeridas están vinculadas a los riesgos; las nueve comprobaciones observables de la rúbrica no son una medida de precisión jurídica. Se detectaron errores de fondo. Dos propuestas se retiraron durante la ejecución; las otras dos no se ajustaban a la política ficticia del cliente. El visor expone estas limitaciones de forma expresa.

## Uso en clase (aprox. 1 min y 30 s)

1. Abrir la vista de resumen e identificar que es una ejecución real registrada, no una simulación ni una ejecución en vivo. Explicar por qué no se espera siete minutos durante una exposición de quince.
2. Mostrar Análisis contractual para localizar C1 y diferenciar el precio anual del límite de responsabilidad; abrir la respuesta original si preguntan por los ajustes.
3. Mostrar Consulta jurídica y explicar el art. 1102 CC. El corpus usa fuentes oficiales, pero una cita presente no garantiza interpretación correcta.
4. Mostrar Redacción contractual y las propuestas retiradas. Explicar la diferencia entre un texto generado y una cláusula que puede utilizarse tras revisión jurídica.
5. Terminar en Control de calidad: firma y envío no autorizados. Si es necesario, reproducir el vídeo en lugar de la navegación (no ambos dentro del mismo tramo de exposición).

La ejecución en directo sigue disponible en la aplicación principal mediante Ollama; el vídeo y el visor son respaldo para la exposición. El grupo no debe afirmar que ha ejecutado personalmente una prueba que se realizó en un runner ni que todos los borradores son correctos.

## Reproducción técnica

`python generar_demostracion.py` regenera el HTML a partir de la traza archivada. `python test_demostracion.py` comprueba la igualdad del HTML, la integridad del origen, escape de texto y rótulos. Con Playwright, Chromium y ffmpeg instalados, `python grabar_demostracion.py` regenera las capturas, el registro de pruebas y el vídeo. Se comprobó localmente con Chromium 144.0.7559.96: siete vistas, acceso a las seis salidas originales, cero errores JS y cero solicitudes de red durante la navegación; ffprobe confirmó 60 segundos. No se realizó una nueva inferencia para crear este material. La declaración de IA académica se mantiene.
