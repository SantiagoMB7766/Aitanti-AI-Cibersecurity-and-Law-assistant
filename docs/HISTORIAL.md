# Historial técnico anterior a la preparación de clase

Copia del README de la revisión 71ec2d3. Las cifras, enlaces y pendientes de cada sección pertenecen a su fecha de corte. El estado actual y el inicio rápido están en el [README principal](../README.md).

# APOLO LAW FIRM

Universidad Francisco de Vitoria · NHAD · caso práctico académico. Despacho ficticio e independiente, sin afiliación con Arceus Legal. Todos los datos son ficticios. El prototipo no presta servicios jurídicos ni firma, envía o aprueba contratos.

## Entrega académica final · 8/12/2026

Los cinco archivos de entrega son:

- [Presentación editable (PPTX)](../Presentacion_Apolo_Law_Firm.pptx) y [PDF de 13 diapositivas](../Presentacion_Apolo_Law_Firm.pdf).
- [Memoria editable (DOCX)](../Memoria_Apolo_Law_Firm.docx) y [PDF de 9 páginas](../Memoria_Apolo_Law_Firm.pdf).
- [Demostración de 60 segundos en MP4](../Demo_APOLO.mp4), reproducción de la décima inferencia real, no ejecución en directo.

Los materiales incluyen los cinco integrantes, las seis fichas de agentes, una captura real de la interfaz, las fuentes y una declaración breve de herramientas. No se incluyen guion oral, preguntas de ensayo, checklist ni manifiesto en el paquete académico. El manifiesto de este repositorio se conserva exclusivamente para verificar integridad en CI.

**Resultados comprobados:** 109 pruebas de software superadas antes del cierre ([CI 48116419685](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/48116419685)); 9/10 ejecuciones 3B completas de AL-026. La [décima](../evidencias/historico/REVISION_48112277383.md) duró 680,041 s, 14.540 tokens, dos reintentos, 6/9 observaciones de la rúbrica y tres propuestas retiradas. La [traza original](../evidencias/historico/inferencia_48112277383.json) se conserva intacta. Las dos últimas validaciones concluidas completaron 4/4 casos no hostiles; la inyección AL-030 se bloqueó. El modelo no garantiza exactitud jurídica. La corrección determinista de cierre se comprueba sobre esa traza archivada, no equivale a otra inferencia.

**Recursos:** [instrucciones de los seis agentes](../Instrucciones_agentes.txt), [implementación](../colmena.py), [esquemas JSON](../esquemas_agentes.json), [visor histórico](../Demostracion_AL026.html), [resolución de referencia](../docs/RESOLUCION_REFERENCIA_AL026.md), [cotejo académico](../docs/COTEJO_NHAD.md). No hay seis cuentas de chatbot: el coordinador ejecuta las etapas automáticamente. La revisión humana y la entrega por correo corresponden al grupo.

El resto de la página conserva la evolución de las pruebas, incluidas las versiones anteriores. No se debe presentar una prueba histórica como resultado de la versión actual.

## Inicio en Windows

1. Descomprime todo el ZIP en una carpeta normal. Instala Python 3.10 o posterior desde https://www.python.org/downloads/ (marca Add Python to PATH), si no lo tienes.
2. Para utilizar las reglas sin modelo, ejecuta `INICIAR_APOLO.cmd`; abre http://127.0.0.1:8765 si no se abre automáticamente. Selecciona «Reglas · demostración sin modelo» y pulsa Ejecutar revisión. No requiere instalar paquetes. También puedes abrir el HTML directamente para reglas, pero no para generación.
3. Para la colmena generativa, instala Ollama desde https://ollama.com/download/windows, ábrelo y ejecuta `PREPARAR_MODELO.cmd`. Descarga el modelo local `qwen2.5:3b` (requiere internet inicialmente y espacio en disco). Tras instalarlo, `INICIAR_APOLO.cmd` es suficiente. Selecciona «Generativo local · seis agentes», caso AL-026, y pulsa Ejecutar revisión. Mantén abierta la consola. No se usa una API de pago. Si no hay modelo no se produce informe generativo ni se cambia a reglas automáticamente.
4. Comprueba los seis estados y revisa informe, riesgos y fuentes. Exporta JSON; conserva la captura de la ejecución y devuelve ese JSON al equipo para completar la declaración y evaluación de IA. Si falla, exporta la traza parcial igualmente. Cierra la consola para detener el servidor.

Alternativa sin interfaz para la prueba real: `PRUEBA_REAL.cmd` escribe `evidencias/traza_generativa_real.json` y registra el digest del modelo, versión Ollama, etapas y métricas. No hace falta ejecutar las dos pruebas para demostrar la misma integración. No compartas contratos reales. Si no se genera informe, devuelve el archivo de error. Linux/macOS: `ollama pull qwen2.5:3b`, `python3 servidor.py`. Si el puerto 8765 está ocupado, cierra la instancia anterior. Si el modelo de 3B es insuficiente, con hardware adecuado instala `qwen2.5:7b`, configura `APOLO_MODEL=qwen2.5:7b` antes de iniciar Python; la comparación inicial está documentada en el enlace anterior; no certifica calidad jurídica.

## Estado histórico de verificación inicial

Los contadores de este apartado corresponden a la primera versión, no al CI actual; véase el estado de entrega anterior.

- 8 pruebas adicionales del servidor HTTP superadas localmente; `pruebas_servidor_ci.json`.

- 8 pruebas originales del motor JS y prueba adicional de contradicción de renovación; resultado en `pruebas.json` y `pruebas_adicionales.json`.
- 16 pruebas Python sobre coordinación, contratos de datos y errores; respuestas controladas, no IA. `pruebas_colmena.json`.
- 8 comprobaciones Chromium, usando un puente Playwright-Python hacia HTTP real debido a restricciones del navegador de creación. `pruebas_interfaz.json`, capturas y exportación real de reglas. Navegación directa en el equipo del grupo pendiente.
- El runner GitHub Actions completó una inferencia real con Qwen2.5:3b en las seis etapas el 8/12/2026 ([ejecución 48067449045](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/48067449045)). Tiempo entre Intake y QC: aproximadamente 510 s. La revisión de fondo detectó errores; el éxito estructural no certifica exactitud jurídica. El vídeo original muestra reglas y errores; existe además un vídeo de la reproducción histórica de una inferencia real (véase demostración).
- En la revisión inicial no estaba disponible el HTML del profesor. El 8/12/2026 se recibió y cotejó su presentación del caso práctico; véase [Cotejo NHAD](../docs/COTEJO_NHAD.md). El enunciado Word de Canvas no se ha recibido.

## Diseño técnico

`servidor.py`: HTTP local, rutas limitadas, comprobación Host/Origin, trabajo en hilo, una ejecución activa y diez trazas en memoria. `colmena.py`: orquestación secuencial, seis instrucciones independientes y esquemas JSON, corpus local, validación de referencias y citas literales, un reintento por error de formato y parada ante fallo persistente/de transporte. `engine.js`: línea base determinista, conservada y ampliada con contradicción heurística de plazos. `Apolo_Law_Firm.html`: formulario, importación TXT/JSON, panel de etapas, informe, historial de sesión y exportación. `esquemas_agentes.json`: contratos de salida. `datos_proyecto.json`: política, agentes y fuentes. No hay bases de datos externas ni envío de documentos; los datos se mantienen en RAM hasta cerrar, y las exportaciones permanecen en disco hasta borrarlas. No hay autenticación multiusuario ni cifrado de disco implementado.

Eficiencia: modelo único, carga reutilizada con keep_alive=5m durante etapas intermedias y liberación al terminar QC, contexto 8192, presupuestos de salida por etapa, dependencias compactas, sin embeddings ni búsquedas remotas en ejecución. Una sola inferencia a la vez; 6 llamadas nominales, máximo 12 ante errores validables. Timeout de 240 s por llamada (no un límite total garantizado). Contratos hasta 15 cláusulas/6.500 caracteres JSON; rechazo de exceso de contexto. No hay métricas reales de energía, precisión, CPU/GPU o RAM del modelo. Los contadores y tiempos que suministra Ollama quedan en trazas; se deberán medir recursos con el Administrador de tareas y, si interesa energía, un medidor de consumo. No garantizamos rendimiento ni exhaustividad jurídica. El filtro de inyección es heurístico; no cubre todas las variantes.

## Pruebas reproducibles

`node test.js`, `python test_colmena.py`, `python EJECUTAR_PRUEBA_REAL.py`. Para repetir pruebas de interfaz, instala Playwright y Chromium en un entorno de desarrollo y adapta `executable_path` en `browser_test.py` a tu instalación; `python browser_test.py` prueba acceso HTTP directo y presupone Ollama no disponible; `--bridge` reproduce el entorno de creación. Las pruebas no requieren servicios de pago.

## Fuentes

- Arceus: https://arceus.legal/ y https://arceus.legal/privacy (modelo de revisión comercial, precio fijo y abogados habilitados según su web; no afirmamos que Apolo comparta infraestructura).
- Código Civil, arts. 1091, 1102, 1255 y 1256: https://www.boe.es/buscar/act.php?id=BOE-A-1889-4763 .
- Reglamento (UE) 2016/679, art. 28 y principios de los arts. 5 y 32: https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A32016R0679 . EUR-Lex localizado por búsqueda; acceso directo protegido por verificación automática en esta sesión. El corpus usa paráfrasis y no jurisprudencia.
- Estatuto General de la Abogacía Española, art. 21, RD 135/2021: https://www.boe.es/buscar/act.php?id=BOE-A-2021-4568 .
- Reglamento de IA, texto consolidado 27/07/2026 localizado en EUR-Lex: https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A02024R1689-20260727 . Evaluar obligaciones y clasificación según finalidad y contexto de despliegue; no se certifica conformidad.
- Ollama structured outputs: https://docs.ollama.com/capabilities/structured-outputs ; API chat: https://docs.ollama.com/api/chat .

Consultas de fuentes realizadas el 8/12/2026. ChatGPT GPT-6.2: diseño, revisión de código, elaboración de documentación y asistencia en pruebas; Ollama Qwen2.5:3b: seis inferencias reales completadas en el runner; pendiente validar la nueva versión y revisar el fondo. Las herramientas de IA se declaran de forma expresa sin logotipos o marcas de agua. Los artefactos históricos del ZIP de origen no se incluyen en la entrega final para evitar confundirlos con las nuevas evidencias.

Prueba adicional de contrato de la API: `pruebas_api_modelo.json` registra seis peticiones construidas por la función real `generate`, con transporte sustituido por respuestas controladas, y verifica esquemas y dependencias. No es una inferencia ni una traza generativa real. El art. 28.3 RGPD se contrastó también con el texto localizado en https://eur-lex.europa.eu/legal-content/ES/ALL/?uri=CELEX%3A32016R0679 y la versión bilingüe ES-EN.

## Trabajo en GitHub

- `APOLO CI` ejecuta regresiones JavaScript y Python, pruebas HTTP y Chromium en cada PR a `main`. Se conservan informes de software en artefactos durante 14 días. Los resultados nuevos del runner no son inferencias.
- `APOLO - Inferencia real` se inicia tras integrar cambios relevantes en `main` o manualmente en Actions → Run workflow, con `qwen2.5:3b` por defecto. Descarga Ollama y el modelo en un runner estándar Linux, ejecuta las seis llamadas con el caso ficticio y conserva la traza (también si falla). El runner usa CPU, no una API comercial; el tiempo y el éxito no están garantizados. No usarlo para datos reales.
- `test_servidor.py` añade ocho pruebas HTTP de aislamiento y errores. `browser_test.py` usa Chromium instalado por Playwright, o la ruta indicada por `APOLO_CHROMIUM`.
- La protección de `main` y auto-merge nativo requieren configuración del propietario. No se presupone que estén activados. Requerir el check `Pruebas de software` antes de integrar.
- Primera ejecución CI en GitHub: regresiones de JavaScript, coordinador y servidor superadas; la instalación de Chromium falló por incompatibilidad de Playwright 1.51 con Ubuntu 26.04. Se fija Ubuntu 24.04 y se separan evidencias anteriores antes de ejecutar. La segunda ejecución confirmó la instalación de Chromium y descubrió que el test esperaba estados mediante evaluación dinámica de JS, bloqueada por la CSP del servidor. Se sustituyó por aserciones de localizadores sin cambiar la política de seguridad. La tercera ejecución de CI y la primera inferencia real finalizaron correctamente. La memoria y la presentación todavía requieren actualización con los resultados definitivos.

## Revisión de precisión y eficiencia

La primera inferencia puso de manifiesto que una cita válida no garantiza una interpretación correcta. La nueva versión añade controles literales y obliga a cubrir las cláusulas detectadas y las referencias pertinentes, sin generar automáticamente las salidas de los seis agentes. Se conservan las citas originales al investigar y redactar; QC recibe las cláusulas y los resultados relevantes sin duplicar todo el inventario. Los controles aparecen por separado en el informe y en JSON. Son heurísticas estrechas, no una certificación jurídica. La prueba `test_semantic_limit` conserva un caso de error semántico que todavía puede superar los controles.

Los cuatro controles del caso AL-026 son dolo (CC 1102), preaviso de 90 días frente a 30 de política ficticia, encargo (RGPD 28; distinguir firma de inicio del tratamiento) y cambio unilateral sin preaviso (CC 1256). La política comercial no es una obligación legal. Se han añadido cinco regresiones del coordinador y una HTTP para el cursor incremental. El navegador consulta cada 2 s y recibe eventos nuevos, evitando retransmitir etapas anteriores mientras se ejecuta la colmena. Las trazas completas se conservan al terminar. No se afirma una reducción de tiempo de inferencia hasta repetir la prueba real con el mismo modelo y comparar.

Referencias de diseño: [API y salidas estructuradas de Ollama](https://github.com/ollama/ollama/blob/main/docs/api.md); [LegalBench](https://github.com/HazyResearch/legalbench), como referencia metodológica para separar detección, aplicación y evaluación jurídica (no se incorpora su corpus estadounidense al Derecho español). Fuentes normativas: BOE Código Civil y EUR-Lex RGPD, citadas arriba.

## Demostración para la defensa

- [Visor navegable de una inferencia registrada](../Demostracion_AL026.html), disponible sin Ollama ni conexión.
- [Vídeo generativo de 60 segundos](../Demo_Generativa_AL026.mp4), montaje de capturas del visor histórico; no es una inferencia en directo.
- [Guía de demostración](../docs/DEMOSTRACION.md) y [protocolo de evaluación de cinco casos ficticios](../docs/VALIDACION.md).

El vídeo anterior del motor de reglas se mantiene separado. La primera comparativa 3B/7B y la primera validación adicional están archivadas; el modelo definitivo y la nueva revisión de casos siguen pendientes.

## Evidencia generativa histórica

La primera traza y su entorno se han archivado en `evidencias/historico/` con el número de ejecución original. `evaluar_caso.py` calcula contadores y verifica aspectos observables de AL-026; no es un juez automático de corrección jurídica. `test_evaluar_caso.py` comprueba la rúbrica sobre la evidencia original, trazas parciales, otro expediente y rechazo del modo reglas. La memoria y las 13 diapositivas se han actualizado con los fallos de la primera inferencia y los controles implantados, sin atribuirles un resultado aún no medido.

## Segunda inferencia y barreras de fondo

La ejecución real [48072740662](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/48072740662) completó seis etapas con siete llamadas: 562,909 s, 10.023 tokens de entrada y 3.622 de salida. Las tres referencias requeridas están vinculadas (frente a 0/3 en la primera), pero persisten errores de aplicación y la propuesta de dolo seguía siendo insegura. No se ha demostrado una mejora general de latencia ni exactitud. La traza original y el análisis detallado están en `evidencias/historico/REVISION_48072740662.md`.

La nueva capa `controles_fondo.py` calcula los campos ausentes desde el expediente, corrige etiquetas solo cuando hay un control literal inequívoco y retira del informe afirmaciones o propuestas que reproducen patrones de error conocidos. El modelo sigue realizando seis llamadas; la salida generada original se conserva en `salida_generada` y cada cambio se registra en `ajustes_deterministas`, visibles en la aplicación y exportación. No se sustituyen propuestas retiradas por cláusulas inventadas. La auditoría mide la salida original, no la mejora artificial del informe por las correcciones. Se eliminan explicaciones generadas de los intercambios de Research y Drafting, que reciben los enlaces estructurados, fuentes y cláusulas originales. Son controles parciales; no acreditan precisión jurídica ni detectan todas las paráfrasis. La tercera inferencia real se completó: 450,562 segundos, 10.403 tokens registrados, seis llamadas y nueve ajustes deterministas; véase `evidencias/historico/REVISION_48088222904.md`. Persisten errores de fondo. La memoria y presentación reflejan la primera evidencia real; se actualizarán con la evaluación definitiva. El HTML original del profesor sigue pendiente.

## Evaluación independiente y corrección de contratos de salida

La ejecución [48093978482](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/48093978482) conserva los cinco casos, incluidas las interrupciones: AL-027 completó las seis etapas con errores de fondo; AL-028 se detuvo por inventario, AL-029 por identificadores y AL-031 por cobertura de propuestas. AL-030 se bloqueó antes de consultar Ollama, como estaba previsto. Véase `evidencias/historico/validacion_48093978482/REVISION.md`. El éxito de AL-027 en la rúbrica no acredita exactitud jurídica.

La revisión introduce esquemas de generación ajustados a los identificadores y al número de elementos de cada expediente, sin eliminar las comprobaciones independientes de unicidad, literalidad, cobertura y enlaces. El segundo intento dispone de un presupuesto acotado adicional para inventario, borradores y resumen; se registran métricas y fragmentos rechazados (hasta 12.000 caracteres). Se amplía la detección de la falsa contradicción entre precio y responsabilidad observada en AL-031. Las pruebas de casos se relanzan al modificar el coordinador o sus controles. La mejora de finalización y latencia requiere una nueva ejecución real; no se presupone.

## Quinta inferencia: correspondencia entre riesgos y fuentes

La ejecución [48100140548](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/48100140548) se interrumpió después de tres etapas (314,411 s; 6.969 tokens registrados). Research omitió referencias obligatorias en ambos intentos: se conserva la evidencia original en `evidencias/historico/REVISION_48100140548.md`. El nuevo contexto vincula cada control literal con los IDs de riesgos reales, incluye diagnósticos conjuntos de todas las fuentes ausentes y pide separar riesgos de cuestiones distintas. Se conserva la validación independiente y no se insertan referencias para fingir aciertos. Se retiran afirmaciones de ausencia de preaviso cuando el riesgo solo afecta a cláusulas con preaviso expreso superior a la política ficticia. Tres regresiones reproducen los fallos de la quinta traza. La eficacia generativa requiere otra prueba real. Fuentes: [Código Civil, arts. 1102 y 1256](https://www.boe.es/buscar/act.php?id=BOE-A-1889-4763), [RGPD, art. 28](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A32016R0679).

## Validación uniforme de JSON

Servidor HTTP, transporte Ollama y respuestas generativas comparten el mismo decodificador estricto. Se rechazan claves duplicadas, números no finitos, Unicode inválido, anidación excesiva y respuestas de transporte superiores a 2 MB. Los fragmentos rechazados con Unicode inválido se escapan para conservar una traza exportable. No se cambia el modelo, su contexto ni los criterios jurídicos. Tres nuevas regresiones verifican estas rutas; no equivalen a nueva inferencia real.

## Sexta inferencia y criterios de cierre

[Resultado real 48102518181](../evidencias/historico/REVISION_48102518181.md): seis etapas, seis llamadas sin reintentos, 543,009 s, 11.752 tokens, 5/9 controles observables y 16 ajustes. Recupera la ejecución completa tras la quinta inferencia, pero persisten errores de aplicación y cuatro de cinco propuestas retiradas. Se añaden tres regresiones sobre la falsa comparación con una mensualidad de responsabilidad y la calificación positiva de propuestas retiradas. No se declaran resueltos los errores semánticos ni mejorado el rendimiento antes de evaluar otra inferencia.

Criterios de cierre de la entrega académica: (1) CI de software en verde en la revisión final; (2) repetir el caso AL-026 y los cuatro casos no hostiles, conservar errores y justificar cualquier abstención; (3) contrastar las interpretaciones y propuestas con cláusulas y fuentes, sin convertir la rúbrica en un porcentaje de exactitud; (4) justificar la elección de modelo y distinguir tiempos/tokens medidos de RAM y energía no medidas; (5) sincronizar memoria, diapositivas, guion, vídeo histórico y checklist con evidencias verificadas; (6) cotejar la guía del profesor (realizado el 8/12) y confirmar integrantes y enunciado Word de Canvas. El objetivo es una entrega académica completa y honesta, no garantizar exactitud jurídica absoluta ni uso profesional sin supervisión.

## Segunda validación de contratos independientes

[Resultados originales 48100140345](../evidencias/historico/validacion_48100140345/REVISION.md). La revisión 1f813a7 completó los cuatro contratos no hostiles (24 etapas, 24 llamadas, sin reintentos), frente a uno de cuatro en la prueba anterior. AL-030 se bloqueó antes de consultar Ollama. Esto verifica recuperación estructural en los casos conocidos, no exactitud jurídica. La revisión de fondo detecta falsos positivos en AL-027, interpretación imprecisa de CC1256 en AL-028, confusión de referencias y plazos en AL-029, y una frase de ausencia de contradicción registrada erróneamente como contradicción en AL-031. Se añade una regresión para ese registro incorrecto y otra para conservar la contradicción real de AL-029. La revisión más reciente debe volver a medirse. Los documentos Word y PowerPoint aún requieren sincronización con estas evidencias.

## Séptima inferencia y hechos contractuales positivos

La [séptima inferencia](../evidencias/historico/REVISION_48105206119.md) completa las seis etapas sin reintentos, en 532,654 s. Registra 11.752 tokens, 16 ajustes y las mismas salidas que la sexta. Cuatro de cinco propuestas fueron retiradas. No se atribuye esta prueba a PR #12 o #13. Para reducir falsos positivos, la revisión añade hechos literales sobre el preaviso, las excepciones expresas de dolo y los acuerdos escritos bilaterales; no constituyen una certificación de validez. Se separan fichas con faltantes contradictorios y borradores que repiten literalmente el contrato. Las respuestas originales se mantienen. Se instruye a los agentes para evitar alertas duplicadas y atribuciones normativas incorrectas. Cualquier mejora de precisión o coste requiere nueva inferencia. Véase [estado de entrega](../docs/ESTADO_ENTREGA.md) para los resultados verificados y sus límites.

## Octava y novena inferencias; resolución de referencia

Las [octava](../evidencias/historico/REVISION_48107198250.md) y [novena](../evidencias/historico/REVISION_48108983439.md) ejecuciones completan seis etapas en 377,125 y 345,318 s, con 10.340 y 14.383 tokens; la novena registra dos reintentos y 8/9 observaciones (frente a 7/9). Todas las propuestas se retiran en ambas pruebas. No se afirma una mejora general de latencia, ni exactitud. La nueva revisión liga explícitamente objetivos de negociación a los riesgos y controles originales, devuelve todas las omisiones de riesgos juntas y elimina duplicados literales del informe de trabajo conservando originales. Cuatro regresiones verifican estas rutas. El [análisis jurídico de referencia de AL-026](../docs/RESOLUCION_REFERENCIA_AL026.md) es material de estudio elaborado con asistencia de IA, separado de las inferencias y pendiente de revisión humana. CI archiva los cuatro documentos académicos exactos junto al manifiesto para permitir su revisión sin depender de copias locales antiguas.

## Sincronización de materiales académicos y tercera evaluación independiente

Se recuperaron los cuatro documentos exactos de GitHub (SHA-256 cotejado con el manifiesto), se actualizó su contenido con PR #15 y tercera validación, se regeneraron los PDF y se revisaron las 12 páginas y 13 diapositivas. Guion, preguntas y checklist se sincronizaron. La tercera evaluación [48105206161](../evidencias/historico/validacion_48105206161/REVISION.md) pertenece a la revisión cb473ae0: 24 etapas de cuatro expedientes, 25 llamadas y un reintento; AL-030 bloqueado. Ocho de doce propuestas retiradas, cuatro no retiradas y ninguna aprobada. Las trazas originales se mantienen. El cierre académico requiere cotejo del enunciado y revisión del grupo; la versión generativa posterior a PR #15 aún debe medirse.

## Entrega NHAD confirmada en la guía del profesor (8/12/2026)

Entrega por correo de grupo el miércoles 9/12 a las 23:59; defensa el viernes 11/12 a las 8:00, quince minutos por grupo incluido el cambio. [Cotejo de requisitos, enlaces y pendientes](../docs/COTEJO_NHAD.md). La guía no se redistribuye en este repositorio público. La versión de Canvas en Word sigue pendiente de cotejo; los materiales académicos requieren comprobar reparto real y formato de cita UFV.
