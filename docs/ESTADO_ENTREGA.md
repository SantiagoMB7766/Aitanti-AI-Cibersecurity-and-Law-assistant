# Estado de entrega y defensa — APOLO LAW FIRM

Actualización de evidencias del 8 de diciembre de 2026. Proyecto académico ficticio. No es un servicio jurídico ni autoriza firma o envío.

## Qué puede demostrarse

| Evidencia | Resultado verificable |
|---|---|
| AL-026, primera ejecución | 6/6 etapas, 510,132 s |
| AL-026, tercera ejecución (visor y vídeo) | 6/6, 450,562 s, 10.403 tokens, 9 ajustes |
| Comparación 3B/7B (misma revisión) | 470,840 / 739,722 s; 0/4 y 2/4 propuestas no retiradas |
| Primera validación adicional | 1/4 casos no hostiles completos, bloqueo de AL-030 |
| Segunda validación adicional | 4/4 casos no hostiles completos, 24 llamadas sin reintentos, bloqueo de AL-030 |
| Quinta ejecución AL-026 | 3/6 etapas; Research rechazado por referencias omitidas |
| Sexta y séptima AL-026 | 6/6 cada una, sin reintentos, 543,009 y 532,654 s; mismas salidas, 11.752 tokens y 16 ajustes en cada prueba |

Son observaciones de ejecuciones históricas en runners, no estimaciones de exactitud. No comparar tiempos de una ejecución interrumpida con una completa. Los modelos no han sido evaluados en una muestra ciega. RAM de proceso, GPU y energía no se han medido.

## Criterios jurídicos que el grupo debe poder explicar

- C1: el art. 1102 CC impide la renuncia a exigir responsabilidad por dolo. El precio anual y el tope de responsabilidad no tienen que coincidir. Las doce mensualidades de límite ordinario son una política ficticia.
- C2: distinguir renovación y preaviso. Los 30 días son política de negociación, no un mandato universal.
- C3: art. 28.3 RGPD, instrumento vinculante y contenido mínimo que rigen el tratamiento. No confundir la firma comercial con el inicio del tratamiento.
- C4: art. 1256 CC, examen del arbitrio de una parte; no establece por sí solo una exigencia de forma escrita. El acuerdo escrito bilateral es política ficticia.
- AL-027 demuestra que una cláusula aparentemente equilibrada puede generar falsos positivos; AL-029 permite mostrar una contradicción real de preavisos.

Fuentes oficiales: [Código Civil](https://www.boe.es/buscar/act.php?id=BOE-A-1889-4763) y [RGPD](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A32016R0679).

## Materiales y cierre

- Aplicación y código: servidor local, seis llamadas generativas y modo reglas separado.
- Demostración: `Demostracion_interactiva.html` y `Demo_APOLO.mp4` muestran una reproducción histórica, no una inferencia en vivo.
- Memoria y PowerPoint: ediciones finales con los cinco integrantes, 9 páginas y 14 diapositivas. Incluyen la décima inferencia real, con los resultados y límites históricos.
- Modelo: 3B como opción ligera provisional; 7B disponible. No se declara superioridad jurídica general de ninguno.
- Queda pendiente el cotejo del enunciado Word de Canvas (guía HTML ya cotejada) y la revisión jurídica humana de las propuestas; los cinco integrantes están confirmados.
- Declaración de IA: conservar la identificación de ChatGPT en el desarrollo y documentación y Ollama/Qwen en las pruebas; sin marcas de agua ni logotipos ajenos.

Evidencias: [comparativa](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/blob/9133dff29b1de0bdca97077b1ec8cb750a13a94c/evidencias/historico/COMPARATIVA_3B_7B.md), [validación inicial](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/blob/9133dff29b1de0bdca97077b1ec8cb750a13a94c/evidencias/historico/validacion_48093978482/REVISION.md), [segunda validación](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/blob/9133dff29b1de0bdca97077b1ec8cb750a13a94c/evidencias/historico/validacion_48100140345/REVISION.md), [sexta ejecución](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/blob/9133dff29b1de0bdca97077b1ec8cb750a13a94c/evidencias/historico/REVISION_48102518181.md), [séptima ejecución](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/blob/9133dff29b1de0bdca97077b1ec8cb750a13a94c/evidencias/historico/REVISION_48105206119.md).

## Actualización: octava y novena inferencias

6/6 etapas en ambas; 377,125 s y 345,318 s; 10.340 y 14.383 tokens, 0 y 2 reintentos, 7/9 y 8/9 observaciones. Se retiran todas las propuestas (4/4 y 3/3). No se demuestra una mejora general de coste o precisión. [Octava](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/blob/9133dff29b1de0bdca97077b1ec8cb750a13a94c/evidencias/historico/REVISION_48107198250.md), [novena](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/blob/9133dff29b1de0bdca97077b1ec8cb750a13a94c/evidencias/historico/REVISION_48108983439.md). La [resolución de referencia](RESOLUCION_REFERENCIA_AL026.md) permite estudiar los hechos y contrastar las propuestas, sin atribuirla al modelo ni contabilizarla como acierto.

## Tercera validación y materiales sincronizados

[Validación 48105206161](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/blob/9133dff29b1de0bdca97077b1ec8cb750a13a94c/evidencias/historico/validacion_48105206161/REVISION.md): 4/4 no hostiles completos (24 etapas, 25 llamadas, un reintento), AL-030 bloqueado. Ocho de doce propuestas retiradas; las cuatro restantes no están aprobadas. CI #15: 109 comprobaciones de software. Memoria, presentación, guiones y checklist actualizados hasta estas evidencias. La nueva inferencia de PR #15 sigue pendiente de revisión; la guía HTML del profesor se ha cotejado en [COTEJO_NHAD.md](COTEJO_NHAD.md). Falta el Word de Canvas.

## Cierre académico

Los archivos de [la entrega final](../README.md#descargas-e-instalación) sustituyen a los materiales previos. La décima inferencia, [48112277383](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/blob/9133dff29b1de0bdca97077b1ec8cb750a13a94c/evidencias/historico/REVISION_48112277383.md), completó las seis etapas en 680,041 s, 14.540 tokens, dos reintentos y 6/9 observaciones. Las tres propuestas fueron retiradas; persistió una falsa contradicción de importes. Se añade una regresión determinista específica sobre la evidencia original sin modificarla. No se afirma que exista una nueva inferencia de la revisión de cierre.

## Preparación de clase

La cuarta validación [48112277332](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/blob/9133dff29b1de0bdca97077b1ec8cb750a13a94c/evidencias/historico/REVISION_48112277332.md) completó tres de cuatro expedientes no hostiles. AL-031 se interrumpió en redacción por propuesta no vinculada al riesgo; AL-030 se bloqueó. El reintento ahora recibe el identificador de riesgo y las cláusulas esperadas y recibidas, sin relajar la validación. No se acredita una nueva mejora generativa hasta repetir la prueba. El visor, vídeo, guía y materiales académicos actualizados explican estas evidencias.

## Cierre de distribución

Presentación de 14 diapositivas, vídeo de 70 s, guía interna actualizada y paquetes de Windows x64 y Mac con los mismos archivos del coordinador y la interfaz. El lanzador Linux admite --check, --prepare y --no-browser. La compilación Windows y las pruebas Linux no sustituyen una ejecución nativa; macOS se canceló dos veces antes de iniciar. El workflow manual de plataformas conserva esa comprobación pendiente. La inferencia 48125022376 y validación 48125022271 terminaron con éxito; no se modifica retroactivamente la evidencia histórica de los documentos. Sigue pendiente el ensayo del grupo y el Word de Canvas.

## Edición azul y limpieza del repositorio

La PR #22 sincronizó la interfaz, el PowerPoint, el vídeo, la guía y los paquetes sin alterar las trazas. La CI de esa edición terminó correctamente. Las versiones sustituidas y los informes históricos se conservan en el [commit anterior a la limpieza](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/tree/9133dff29b1de0bdca97077b1ec8cb750a13a94c/). Se mantienen localmente las trazas imprescindibles para la demostración y las regresiones automáticas. Sigue pendiente el ensayo nativo del grupo, la revisión jurídica y el Word de Canvas.

## Corrección de la revisión de casos incompletos y contradictorios

Se complementan las omisiones verificables del bot de riesgos con observaciones del texto original, se señalan posibles plazos contradictorios y se utiliza un respaldo automático explícito tras dos respuestas inválidas. Los resultados rechazados quedan en la traza; no cuentan como salidas generadas válidas. Las propuestas de respaldo no son cláusulas utilizables. Los fallos de conexión, las entradas inválidas y las instrucciones hostiles conocidas mantienen el bloqueo. Las pruebas técnicas usan respuestas controladas, no demuestran precisión general del modelo. La presentación y el vídeo siguen mostrando la inferencia histórica, sin modificarla.
