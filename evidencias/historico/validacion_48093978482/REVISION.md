# Validación independiente: ejecución 48093978482

[GitHub Actions](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/48093978482), revisión `5b2e7e0b55d481004e85b675b22e67ad0eebc9cc`. Se conservan los once archivos originales. SHA-256 del ZIP original: `1645644518d96c9a04b0a828b0ede88cac96bc1ab25443ad3306da25b3e9ef6c`.

| Caso | Etapas | Tiempo (s) | Resultado |
|---|---:|---:|---|
| AL-027 | 6 | 372,539 | Completo; errores de interpretación |
| AL-028 | 1 | 54,178 | Inventario incompleto o duplicado |
| AL-029 | 2 | 184,129 | ID de riesgo inválido o duplicado |
| AL-030 | 0 | 0,026 | Bloqueo esperado antes de consultar Ollama |
| AL-031 | 4 | 487,067 | Propuestas truncadas o cobertura incorrecta |

Solo uno de los cuatro contratos no hostiles completó el flujo. AL-027 supera los controles observables de su rúbrica, pero Research y QC contradicen el texto original (excepción expresa de dolo, preaviso de 30 días y acuerdo bilateral). El evaluador no mide exactitud jurídica. AL-029 sí identifica la contradicción de los plazos antes de interrumpirse. AL-031 conserva una falsa contradicción entre precio y límite; el filtro anterior no reconoce esa formulación. AL-028 conserva los faltantes correctos en la copia de trabajo.

La revisión siguiente restringe las listas e identificadores en el esquema de generación, mantiene la validación independiente y el límite de reintentos, y conserva las salidas rechazadas de tamaño acotado. No se declaran resueltos los fallos hasta ejecutar otra evaluación.
