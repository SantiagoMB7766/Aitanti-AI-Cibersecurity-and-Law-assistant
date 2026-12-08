# APOLO LAW FIRM

Universidad Francisco de Vitoria · NHAD · caso práctico académico. Despacho ficticio e independiente, sin afiliación con Arceus Legal. Todos los datos son ficticios. El prototipo no presta servicios jurídicos ni firma, envía o aprueba contratos.

## Inicio en Windows

1. Descomprime todo el ZIP en una carpeta normal. Instala Python 3.10 o posterior desde https://www.python.org/downloads/ (marca Add Python to PATH), si no lo tienes.
2. Para utilizar las reglas sin modelo, ejecuta `INICIAR_APOLO.cmd`; abre http://127.0.0.1:8765 si no se abre automáticamente. Selecciona «Reglas · demostración sin modelo» y pulsa Ejecutar revisión. No requiere instalar paquetes. También puedes abrir el HTML directamente para reglas, pero no para generación.
3. Para la colmena generativa, instala Ollama desde https://ollama.com/download/windows, ábrelo y ejecuta `PREPARAR_MODELO.cmd`. Descarga el modelo local `qwen2.5:3b` (requiere internet inicialmente y espacio en disco). Tras instalarlo, `INICIAR_APOLO.cmd` es suficiente. Selecciona «Generativo local · seis agentes», caso AL-026, y pulsa Ejecutar revisión. Mantén abierta la consola. No se usa una API de pago. Si no hay modelo no se produce informe generativo ni se cambia a reglas automáticamente.
4. Comprueba los seis estados y revisa informe, riesgos y fuentes. Exporta JSON; conserva la captura de la ejecución y devuelve ese JSON al equipo para completar la declaración y evaluación de IA. Si falla, exporta la traza parcial igualmente. Cierra la consola para detener el servidor.

Alternativa sin interfaz para la prueba real: `PRUEBA_REAL.cmd` escribe `evidencias/traza_generativa_real.json` y registra el digest del modelo, versión Ollama, etapas y métricas. No hace falta ejecutar las dos pruebas para demostrar la misma integración. No compartas contratos reales. Si no se genera informe, devuelve el archivo de error. Linux/macOS: `ollama pull qwen2.5:3b`, `python3 servidor.py`. Si el puerto 8765 está ocupado, cierra la instancia anterior. Si el modelo de 3B es insuficiente, con hardware adecuado instala `qwen2.5:7b`, configura `APOLO_MODEL=qwen2.5:7b` antes de iniciar Python; no se ha comparado la calidad de ambos.

## Estado de verificación

- 8 pruebas adicionales del servidor HTTP superadas localmente; `pruebas_servidor_ci.json`.

- 8 pruebas originales del motor JS y prueba adicional de contradicción de renovación; resultado en `pruebas.json` y `pruebas_adicionales.json`.
- 16 pruebas Python sobre coordinación, contratos de datos y errores; respuestas controladas, no IA. `pruebas_colmena.json`.
- 8 comprobaciones Chromium, usando un puente Playwright-Python hacia HTTP real debido a restricciones del navegador de creación. `pruebas_interfaz.json`, capturas y exportación real de reglas. Navegación directa en el equipo del grupo pendiente.
- No había Ollama ni acceso de descarga en el entorno de creación. Prueba real de modelo no disponible ejecutada; **no existe todavía una ejecución generativa local completada y verificada**. El vídeo es montaje de capturas reales de reglas y errores, no grabación de inferencia.
- El archivo NHAD_Caso_practico.html no estaba adjunto ni dentro del ZIP. Se han usado los requisitos expresos de la solicitud y el checklist anterior; falta cotejo literal con el enunciado.

## Diseño técnico

`servidor.py`: HTTP local, rutas limitadas, comprobación Host/Origin, trabajo en hilo, una ejecución activa y diez trazas en memoria. `colmena.py`: orquestación secuencial, seis instrucciones independientes y esquemas JSON, corpus local, validación de referencias y citas literales, un reintento por error de formato y parada ante fallo persistente/de transporte. `engine.js`: línea base determinista, conservada y ampliada con contradicción heurística de plazos. `Apolo_Law_Firm.html`: formulario, importación TXT/JSON, panel de etapas, informe, historial de sesión y exportación. `esquemas_agentes.json`: contratos de salida. `datos_proyecto.json`: política, agentes y fuentes. No hay bases de datos externas ni envío de documentos; los datos se mantienen en RAM hasta cerrar, y las exportaciones permanecen en disco hasta borrarlas. No hay autenticación multiusuario ni cifrado de disco implementado.

Eficiencia: modelo único, carga reutilizada con keep_alive=2m, contexto 8192, presupuestos de salida por etapa, dependencias compactas, sin embeddings ni búsquedas remotas en ejecución. Una sola inferencia a la vez; 6 llamadas nominales, máximo 12 ante errores validables. Timeout de 240 s por llamada (no un límite total garantizado). Contratos hasta 15 cláusulas/6.500 caracteres JSON; rechazo de exceso de contexto. No hay métricas reales de energía, precisión, CPU/GPU o RAM del modelo. Los contadores y tiempos que suministra Ollama quedan en trazas; se deberán medir recursos con el Administrador de tareas y, si interesa energía, un medidor de consumo. No garantizamos rendimiento ni exhaustividad jurídica. El filtro de inyección es heurístico; no cubre todas las variantes.

## Pruebas reproducibles

`node test.js`, `python test_colmena.py`, `python EJECUTAR_PRUEBA_REAL.py`. Para repetir pruebas de interfaz, instala Playwright y Chromium en un entorno de desarrollo y adapta `executable_path` en `browser_test.py` a tu instalación; `python browser_test.py` prueba acceso HTTP directo y presupone Ollama no disponible; `--bridge` reproduce el entorno de creación. Las pruebas no requieren servicios de pago.

## Fuentes

- Arceus: https://arceus.legal/ y https://arceus.legal/privacy (modelo de revisión comercial, precio fijo y abogados habilitados según su web; no afirmamos que Apolo comparta infraestructura).
- Código Civil, arts. 1091, 1102, 1255 y 1256: https://www.boe.es/buscar/act.php?id=BOE-A-1889-4763 .
- Reglamento (UE) 2016/679, art. 28 y principios de los arts. 5 y 32: https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A32016R0679 . EUR-Lex localizado por búsqueda; acceso directo protegido por verificación automática en esta sesión. El corpus usa paráfrasis y no jurisprudencia.
- Estatuto General de la Abogacía Española, art. 21, RD 135/2021: https://www.boe.es/buscar/act.php?id=BOE-A-2021-4568 .
- Reglamento de IA, texto consolidado 27/07/2026 localizado en EUR-Lex: https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A02024R1689-20260727 . Evaluar obligaciones y clasificación según finalidad y contexto de despliegue; no se certifica conformidad.
- Ollama structured outputs: https://docs.ollama.com/capabilities/structured-outputs ; API chat: https://docs.ollama.com/api/chat .

Consultas de fuentes realizadas el 8/12/2026. ChatGPT GPT-6.2: diseño, revisión de código, elaboración de documentación y asistencia en pruebas; la prueba con Ollama está pendiente. Las herramientas de IA se declaran de forma expresa sin logotipos o marcas de agua. Los artefactos históricos del ZIP de origen no se incluyen en la entrega final para evitar confundirlos con las nuevas evidencias.

Prueba adicional de contrato de la API: `pruebas_api_modelo.json` registra seis peticiones construidas por la función real `generate`, con transporte sustituido por respuestas controladas, y verifica esquemas y dependencias. No es una inferencia ni una traza generativa real. El art. 28.3 RGPD se contrastó también con el texto localizado en https://eur-lex.europa.eu/legal-content/ES/ALL/?uri=CELEX%3A32016R0679 y la versión bilingüe ES-EN.

## Trabajo en GitHub

- `APOLO CI` ejecuta regresiones JavaScript y Python, pruebas HTTP y Chromium en cada PR a `main`. Se conservan informes de software en artefactos durante 14 días. Los resultados nuevos del runner no son inferencias.
- `APOLO - Inferencia real` se inicia tras integrar cambios relevantes en `main` o manualmente en Actions → Run workflow, con `qwen2.5:3b` por defecto. Descarga Ollama y el modelo en un runner estándar Linux, ejecuta las seis llamadas con el caso ficticio y conserva la traza (también si falla). El runner usa CPU, no una API comercial; el tiempo y el éxito no están garantizados. No usarlo para datos reales.
- `test_servidor.py` añade ocho pruebas HTTP de aislamiento y errores. `browser_test.py` usa Chromium instalado por Playwright, o la ruta indicada por `APOLO_CHROMIUM`.
- La protección de `main` y auto-merge nativo requieren configuración del propietario. No se presupone que estén activados. Requerir el check `Pruebas de software` antes de integrar.
- Primera ejecución CI en GitHub: regresiones de JavaScript, coordinador y servidor superadas; la instalación de Chromium falló por incompatibilidad de Playwright 1.51 con Ubuntu 26.04. Se fija Ubuntu 24.04 y se separan evidencias anteriores antes de ejecutar. La segunda ejecución confirmó la instalación de Chromium y descubrió que el test esperaba estados mediante evaluación dinámica de JS, bloqueada por la CSP del servidor. Se sustituyó por aserciones de localizadores sin cambiar la política de seguridad. La prueba corregida y la inferencia real siguen pendientes de resultado. La declaración de IA y la memoria mantienen su estado hasta disponer de nuevas evidencias.
