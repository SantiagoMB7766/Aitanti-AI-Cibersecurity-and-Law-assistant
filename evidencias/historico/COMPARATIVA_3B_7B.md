# Comparativa de modelos locales: AL-026

**Revisión común:** `5b2e7e0b55d481004e85b675b22e67ad0eebc9cc`. Ambas ejecuciones usan el mismo expediente ficticio y las mismas instrucciones, con Ollama 0.40.21. Los tiempos se han medido en runners de GitHub, no necesariamente en el mismo hardware; una ejecución por modelo no basta para una comparación estadística ni energética.

| Indicador | Qwen2.5:3b | Qwen2.5:7b |
|---|---:|---:|
| Ejecución | 48093978531 | 48093978699 |
| Etapas | 6 | 6 |
| Llamadas / reintentos | 6 / 0 | 6 / 0 |
| Segundos | 470,840 | 739,722 |
| Tokens entrada | 7.220 | 7.104 |
| Tokens salida | 3.249 | 2.674 |
| Controles observables originales | 6/9 | 7/9 |
| Referencias obligatorias asociadas | 3/3 | 3/3 |
| Ajustes deterministas | 15 | 8 |
| Propuestas no retiradas por controles | 0/4 | 2/4 |

## Revisión de resultados

- 3B: las cuatro propuestas quedaron retiradas por los controles. El modelo confundió el precio anual con el límite de responsabilidad; el informe todavía describe erróneamente la renovación como «sin preaviso» pese a los 90 días del original. La mención de artículos no equivale a su correcta aplicación.
- 7B: conserva las propuestas de preaviso de 30 días y firma del anexo antes del contrato, de acuerdo con la política ficticia. Retira las propuestas de dolo y modificación de precios. En el informe sigue apareciendo una supuesta incompatibilidad entre límite de responsabilidad y precio, y las alertas de redacción afirman que se han resuelto problemas que los controles han marcado como pendientes. El riesgo de dolo no quedó expresamente mencionado en el motivo original. Las dos propuestas conservadas no se consideran jurídicamente aprobadas; requieren revisión humana.
- El tiempo registrado del 7B es un 57,1 % mayor; el total de tokens es un 6,6 % menor (9.778 frente a 10.469). No se midió consumo eléctrico. No se debe presentar la cuenta de controles ni de ajustes como porcentaje de precisión jurídica.

**Decisión provisional:** mantener 3B como opción ligera y conservar 7B como opción de comparación. No declarar un ganador definitivo hasta revisar los casos independientes y las mejoras de fondo. En ningún modo el informe autoriza firmar ni enviar contratos.

Las trazas, evaluaciones y entornos adjuntos conservan los bytes originales de los artefactos de Actions. [Ejecución 3B](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/48093978531) · [Ejecución 7B](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/48093978699).
