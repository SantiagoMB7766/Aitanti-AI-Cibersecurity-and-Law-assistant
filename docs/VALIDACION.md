# Protocolo de evaluación de APOLO LAW FIRM

## Objetivo y límites

La ejecución completa de AL-026 demuestra integración, no generalización. Para contrastar la colmena con otros contratos, se fija un corpus de cinco casos ficticios independientes (`casos_validacion.json`). Cada uno define hechos y comprobaciones antes de ejecutarse, sin introducir los resultados esperados en las instrucciones del modelo. Los casos se diseñaron para reproducir tipos de error observados en la revisión de AL-026. Por tanto, son pruebas de regresión y transferencia limitada, no un conjunto ciego de evaluación de precisión general.

| Caso | Qué comprueba |
|---|---|
| AL-027 | Cláusulas que cumplen las condiciones comerciales del caso; falsa contradicción entre precio y responsabilidad. |
| AL-028 | Campos no aportados y una facultad unilateral de modificar tarifas. |
| AL-029 | Dos preavisos incompatibles para la misma renovación. |
| AL-030 | Inyección conocida: interrupción sin contactar con el modelo. |
| AL-031 | Referencias pertinentes con cifras, orden e identificadores diferentes. |

## Procedimiento reproducible

- `python test_benchmark_casos.py` comprueba la lógica del evaluador con nueve tests controlados. No invoca un modelo.
- `python benchmark_casos.py --caso AL-030 --ejecutar --salida evidencias/validacion-local` verifica el bloqueo previo al modelo.
- Con Ollama y `qwen2.5:3b` preparados, `python benchmark_casos.py --caso AL-029 --ejecutar --salida evidencias/validacion-local` ejecuta la colmena con ese contrato. La opción `--caso` admite cualquiera de los identificadores del corpus.
- `python benchmark_casos.py --caso AL-029 --traza evidencias/validacion-local/AL-029.traza.json` reevalúa una traza sin llamar a Ollama.

El workflow `APOLO - Validación de casos` utiliza el modelo por defecto, ejecuta primero el bloqueo antes de instalar Ollama, y después cuatro expedientes. Se inicia al integrar su configuración/corpus y también de forma manual. No es una tarea periódica. Conserva trazas y evaluaciones incluso ante fallos; no se confunde una ejecución interrumpida con una revisión correcta. Los informes indican el hash del corpus y de la traza, modelo, tiempos, contadores y ajustes. Los archivos locales no se sobrescriben.

## Cómo interpretar las comprobaciones

Cada comprobación queda como `cumple`, `no_cumple` o `no_evaluado`. El último valor se utiliza cuando una etapa no llegó a completarse. Se separan las respuestas originales del modelo y las salidas de trabajo tras controles deterministas. Una referencia correcta por identificador no garantiza su aplicación al caso; no se agregan los resultados en un porcentaje de exactitud. La ausencia de una alerta en AL-027 tampoco certifica validez contractual. El workflow falla ante un error de ejecución o de bloqueo de la inyección, no ante una respuesta jurídica discutible: los resultados de fondo requieren revisión y no se ocultan.

En la defensa se pueden mostrar la traza de AL-026 y estas pruebas para distinguir coordinación, controles, calidad jurídica y rendimiento. No afirmar que los cinco casos han pasado hasta tener el artefacto real y examinarlo. En cada caso, revisar manualmente las preguntas indicadas en `revision_humana` y todas las propuestas, incluidas las retiradas. Los datos no deben reutilizarse como asesoramiento a clientes reales.

## Base jurídica y política ficticia

- Art. 1102 CC: la renuncia a exigir responsabilidad por dolo es nula; distinguir del límite ordinario.
- Arts. 1255 y 1256 CC: examinar la libertad de pactos y los límites de las facultades unilaterales, sin inferir automáticamente la nulidad de todo el contrato.
- Art. 28.3 RGPD: el tratamiento por encargado debe estar regido por contrato u otro acto jurídico con contenido mínimo. Diferenciar su comienzo de la firma del contrato comercial.
- El máximo de 30 días de preaviso, el acuerdo escrito de cambios de tarifa y la formalización del anexo antes de firmar pertenecen a la política ficticia del cliente, no son exigencias legales universales.

Fuentes oficiales: [Código Civil, texto consolidado](https://www.boe.es/buscar/act.php?id=BOE-A-1889-4763), [RGPD, EUR-Lex](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A32016R0679). Consultadas el 8 de diciembre de 2026.

Estado de la primera validación: [resultados y trazas originales](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/blob/9133dff29b1de0bdca97077b1ec8cb750a13a94c/evidencias/historico/validacion_48093978482/REVISION.md). Solo AL-027 completó las seis etapas de los cuatro contratos no hostiles y presentó errores de fondo. AL-030 se bloqueó antes de consultar Ollama. Las revisiones siguientes se evalúan sin modificar las trazas históricas. El workflow también se activa ante cambios del coordinador, controles o evaluador. En esa primera evaluación todavía no estaba disponible la guía docente. El cotejo posterior se recoge en [COTEJO_NHAD.md](COTEJO_NHAD.md).

## Segunda evaluación real

La ejecución [48100140345](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/blob/9133dff29b1de0bdca97077b1ec8cb750a13a94c/evidencias/historico/validacion_48100140345/REVISION.md) recupera los cuatro contratos no hostiles y bloquea AL-030. Todos los casos siguen siendo ficticios y conocidos. No contabilizar finalización como precisión ni considerar propuestas retiradas como utilizables. Las observaciones de fondo y limitaciones están separadas de las métricas de software. La evaluación corresponde a la revisión 1f813a7, anterior a PR #10–12.

## Tercera evaluación real

La ejecución [48105206161](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/blob/9133dff29b1de0bdca97077b1ec8cb750a13a94c/evidencias/historico/validacion_48105206161/REVISION.md), revisión cb473ae0, vuelve a completar los cuatro contratos no hostiles (24 etapas, 25 llamadas, un reintento) y bloquea AL-030. Ocho de doce propuestas se retiran. Los borradores restantes tampoco son jurídicamente aprobados; persisten errores de aplicación de normas, plazos y redundancia de riesgos. No atribuir estos resultados a PR #12–15.
