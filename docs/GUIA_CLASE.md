# APOLO LAW FIRM — guía de clase

## Qué hace el proyecto

Un despacho ficticio recibe un contrato empresarial antes de firmarlo. APOLO organiza el trabajo de revisión: lee el contrato, encuentra cláusulas, detecta riesgos, relaciona normas, propone cambios y prepara un informe. Una persona revisa el resultado. No firma ni envía documentos.

Usa Python y Ollama con Qwen2.5:3b en el ordenador. Son seis llamadas separadas al mismo modelo, no seis modelos distintos. Cada etapa entrega datos JSON que el coordinador valida y pasa a las etapas siguientes. Las reglas son otro modo de prueba, sin IA generativa.

## Los seis bots

| Bot | Qué recibe | Qué hace y entrega | Ejemplo |
|---|---|---|---|
| Recepción | Contrato y ficha | Ordena los datos y marca los que faltan. | Precio anual 24.000 € y plazo 12 meses. |
| Análisis contractual | Ficha y cláusulas | Identifica el texto relevante y posibles contradicciones. | Localiza C1, límite de responsabilidad. |
| Análisis de riesgos | Inventario y política del cliente | Explica y prioriza problemas jurídicos o comerciales. | C1 limita la responsabilidad incluso por dolo. |
| Consulta jurídica | Riesgos y corpus oficial suministrado | Vincula las normas y explica incertidumbres. | Artículo 1102 del Código Civil. |
| Redacción contractual | Riesgos y referencias | Sugiere cambios para negociar; no altera el contrato original. | Excluir el dolo del límite. |
| Control de calidad | Todas las salidas | Señala inconsistencias, retira propuestas cuando procede y deja un informe pendiente de revisión. | Una persona contrasta si la propuesta y la fuente son correctas. |

Ejemplo pedagógico, no transcripción del modelo: el precio de 24.000 € y el límite de responsabilidad de 2.000 € no son la misma magnitud. La política del cliente exige un mínimo ordinario de 12 mensualidades, pero eso no es una exigencia general del Código Civil.

## Qué hacer el día de la presentación

1. Abrir la app según [README](../README.md#mac-instalar-desde-terminal-recomendado).
2. Seleccionar AL-032 (caso corto) y elegir IA local. Pulsar Ejecutar revisión. Cada tarjeta indica su estado. Clicar una etapa para ver qué recibe y entrega. Ensayar antes: seis llamadas pueden tardar minutos. Si la IA omite un riesgo literal, APOLO lo añade como aviso automático. Si un paso rechaza dos respuestas, se activa un respaldo identificado en pantalla; no se debe explicar como respuesta generativa. Si Ollama no responde, abrirlo de nuevo y repetir o probar reglas.
3. Mostrar AL-026 con el visor offline o el vídeo para explicar los seis pasos dentro del tiempo. Identificarlo como reproducción de una inferencia registrada; no decir que está generando en directo.
4. Si falla Ollama, mostrar el modo reglas y decir expresamente que no es IA generativa. No borrar ni ocultar los errores.
5. Mostrar las cláusulas, riesgos, normas y propuestas. El informe siempre requiere revisión humana.

## Reparto propuesto (cinco personas, 15 minutos totales)

- Persona 1: Recepción + Análisis contractual.
- Persona 2: Análisis de riesgos.
- Persona 3: Consulta jurídica.
- Persona 4: Redacción contractual.
- Persona 5: Control de calidad.

Acordar el reparto antes de clase. El profesor puede elegir quién explica la empresa y el enjambre. Todos deben entender las seis etapas. Según la guía docente: 3 minutos de cambio, 1 de empresa/enjambre, unos 9 de bots y 2 de preguntas.

Para cada bot preparar ocho respuestas: problema, alternativa, funcionamiento, plataforma/modelo/herramientas, datos, límites, fallo comprobado e intercambio con los otros agentes. Consultar [fichas completas](../Instrucciones_agentes.txt).

## Qué no funcionó y cómo explicarlo

El modelo inventó datos ausentes, confundió importes, omitió el dolo, aplicó mal referencias y generó propuestas que fueron retiradas. Los controles comprueban formato y referencias. Pueden recuperar un paso sin aceptar la respuesta inválida, o detener la revisión ante un fallo de conexión o una entrada no válida. No prueban exactitud jurídica. La última evidencia histórica del vídeo muestra seis etapas completas, 680,041 segundos y tres propuestas retiradas. No se debe atribuir esta inferencia a la versión visual nueva.

## Entrega académica

Según [el cotejo de la guía docente](COTEJO_NHAD.md), preparar PPTX o PDF, memoria, instrucciones de los agentes, esquemas, capturas, enlaces a implementación/visor/trazas y vídeo breve. Enviar una sola entrega por grupo antes del miércoles 9 de diciembre de 2026 a las 23:59; llevar copia USB el viernes 11. Verificar el Word de Canvas y si el profesor acepta las trazas locales en vez de enlaces a chats. Declarar el uso de ChatGPT y Qwen/Ollama. No enviar datos reales. Consultar las direcciones de envío en el cotejo y confirmar en Canvas.
