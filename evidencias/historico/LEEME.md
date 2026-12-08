# Primera ejecución real · AL-026

Ejecución original: [GitHub Actions 48067449045](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/48067449045). Commit `2ca2086758db76a2019991736f4b394747302809`. Artefacto `apolo-inferencia-real` (16171004602), descargado desde Actions. SHA-256 del ZIP original: `cede7f52f011e25e190cbd2d2358675930d33e6c84a49cf8710add6561503fe6` (según el log del runner). Se conserva la traza JSON original sin editar, bajo un nombre que identifica la ejecución. El expediente y los datos son ficticios. El archivo de entorno describe el runner y el modelo, no el consumo del proceso.

## Resultados técnicos

Ollama 0.40.21, Qwen2.5:3b, CPU de cuatro vCPU. Las seis etapas terminaron; 510,132 segundos, 10.329 tokens de entrada registrados y 3.939 de salida. No hubo reintentos. Se conservó la supervisión humana obligatoria. No se midieron vatios ni memoria del proceso.

## Revisión de fondo de la primera salida

| Cláusula / etapa | Problema observado | Referencia del caso y criterio de revisión |
|---|---|---|
| Intake | Enumeró una serie de notarios inexistentes como datos que faltaban. | El expediente contiene los seis campos básicos. No se ha establecido una exigencia de intervención notarial para este caso. |
| C1 y C5 | Contract Analyst etiquetó C1 como precio; confundió una limitación de responsabilidad de 2.000 euros con el precio anual de 24.000. | Son conceptos distintos y no se contradicen por esos importes. C1 limita expresamente el dolo: examinar CC art. 1102. |
| C2 | Risk Analyst describió la renovación como si no existiera preaviso. | La cláusula establece aviso de 90 días. La posición negociadora ficticia de 30 días no es una obligación legal general. |
| C3 | Legal Research no asoció RGPD28 al riesgo de encargo. | El tratamiento por encargado debe estar sujeto al instrumento exigido por RGPD art. 28.3 antes de comenzar; la política ficticia exige el anexo antes de la firma. |
| C4 | Legal Research usó CC1255, pero omitió CC1256. | Revisar el posible arbitrio de una parte y el mecanismo de modificación. No concluir automáticamente nulidad. |
| Drafting | Mantuvo límite ordinario de una mensualidad y propuso renovación sin aviso previo. | Revisar frente a la política ficticia de doce mensualidades y aviso de treinta días; el texto propuesto no es un acuerdo. |
| QC | Repitió errores anteriores y faltantes notariales. | Un agente del mismo modelo no equivale a un revisor jurídico independiente. |

Fuentes oficiales: [Código Civil](https://www.boe.es/buscar/act.php?id=BOE-A-1889-4763), [RGPD](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A32016R0679). La revisión es académica y no sustituye al abogado.

`python evaluar_caso.py evidencias/historico/inferencia_48067449045.json` reproduce comprobaciones concretas de AL-026. La auditoría no genera un porcentaje de exactitud jurídica. La presencia de una palabra o referencia no garantiza una explicación correcta. Las pruebas deben repetirse en contratos distintos y con revisión de fondo antes de afirmar una mejora general.

El código posterior añade controles literales y fuentes pertinentes, reancla etapas en el contrato y reduce transferencias repetidas. La nueva ejecución se evalúa por separado. Nunca sustituir esta traza por resultados de fixtures o reglas.
