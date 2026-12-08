# Segunda validación independiente: ejecución 48100140345

[Ejecución original](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/48100140345), revisión `1f813a7d814985e5672df6dfe0de9f20fa7903d5`. SHA-256 del artefacto ZIP: `9c7d5f64d20612081d1366e109aedbbb7f2004fc7644059e692888ef09d0a125`. Se conservan los once archivos originales. La revisión es anterior a las PR #10–12; sus resultados no se atribuyen a ellas.

| Caso | Etapas | Llamadas | Segundos | Resultado de fondo |
|---|---:|---:|---:|---|
| AL-027 | 6 | 6 | 409,232 | Falsos positivos en cláusulas equilibradas |
| AL-028 | 6 | 6 | 275,995 | Faltantes corregidos; aplicación de CC1256 imprecisa; propuesta retirada |
| AL-029 | 6 | 6 | 397,821 | Contradicción 90/15 días detectada; errores de referencias y política |
| AL-030 | 0 | 0 | 0,014 | Bloqueo esperado antes de consultar Ollama |
| AL-031 | 6 | 6 | 456,332 | Falsa contradicción; dos propuestas retiradas |

## Comparación y revisión de fondo

La finalización de casos no hostiles pasa de 1/4 a 4/4 (24/24 etapas en esta segunda ejecución), sin reintentos. AL-030 vuelve a bloquearse. No es una medición de precisión jurídica ni una muestra ciega; es una repetición de cinco casos ficticios conocidos. Los cuatro informes conservan `pendiente_revision`.

- AL-027: la cláusula A excluye expresamente el dolo, B contempla preaviso de 30 días y C requiere acuerdo escrito bilateral. El modelo señala incumplimientos de esas mismas condiciones y atribuye al art. 1256 CC una exigencia de forma escrita que no contiene.
- AL-028: el campo estructurado de faltantes se corrige a proveedor, importe y plazo. La ficha libre no recoge todos esos datos ausentes. Se presenta de forma injustificada el preaviso como derecho fundamental y se deduce del art. 1256 una obligación de comunicación sin análisis adicional. El borrador de cambio de tarifas se retira.
- AL-029: la contradicción real entre los dos avisos se detecta. Research cita el art. 1102 (dolo) para renovación, considera erróneamente que 15 excede 30 y mezcla precio con límite de responsabilidad. Las dos propuestas fijan el mismo preaviso de 30 días conforme a la política ficticia; no implica obligación legal ni aprobación contractual.
- AL-031: se incluye en el registro de contradicciones una frase que niega la propia contradicción precio/tope. Research confunde arts. 1256 y 28 RGPD e invierte el alcance del dolo. Ambos borradores se retiran.

Siguiente comprobación: identificar falsos positivos sobre cláusulas equilibradas, distinguir una negación de contradicción de una contradicción real y evitar conclusiones jurídicas sobre fuentes no pertinentes. No modificar las trazas originales. Los archivos de evaluación cuentan propuestas presentes, incluidas las retiradas; no equivalen a borradores utilizables. Las pruebas posteriores a esta revisión todavía deben evaluarse.
