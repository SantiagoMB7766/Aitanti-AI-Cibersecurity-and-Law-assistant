# APOLO LAW FIRM

**Revisión contractual empresarial mediante seis agentes locales.** Universidad Francisco de Vitoria · NHAD · caso práctico académico. Despacho ficticio e independiente, datos ficticios. El prototipo no presta servicios jurídicos ni aprueba, firma o envía contratos.

## Entrega y preparación de clase

| Material | Acceso |
|---|---|
| Presentación · 13 diapositivas | [PDF](Presentacion_Apolo_Law_Firm.pdf) · [PPTX](Presentacion_Apolo_Law_Firm.pptx) |
| Memoria · 9 páginas | [PDF](Memoria_Apolo_Law_Firm.pdf) · [DOCX](Memoria_Apolo_Law_Firm.docx) |
| Vídeo · 78 s | [MP4](Demo_APOLO.mp4) |
| Demostración interactiva · sin conexión | [Descargar HTML](Demostracion_interactiva.html) y abrir en el navegador |
| Preparación interna del grupo | [Guía de seis páginas](docs/Guia_del_equipo.pdf) |

Para la entrega: presentación, memoria, vídeo y enlaces a instrucciones/evidencias. El visor HTML es un apoyo opcional. La guía interna no forma parte de la memoria. Los cinco integrantes eligen su propio reparto. El [cotejo de la guía docente](docs/COTEJO_NHAD.md) documenta fechas y requisitos; el Word de Canvas no se ha cotejado.

## Cómo funciona

Contrato → Intake → Contract Analyst → Risk Analyst → Legal Research → Contract Drafting → Quality Control → revisión humana.

Un único modelo Qwen2.5:3b ejecuta seis llamadas con tareas y esquemas JSON distintos, coordinadas en Python. Cada salida se valida antes de pasar a la siguiente etapa; los originales y ajustes se conservan. Se distingue el modo generativo de las reglas JS. Los riesgos y referencias se vinculan por identificador. No hay chats alojados ni cuentas individuales.

- [Instrucciones por agente](Instrucciones_agentes.txt) · [Esquemas de intercambio](esquemas_agentes.json) · [Implementación](colmena.py).
- [Fuentes y caso ficticio](datos_proyecto.json) · [Resolución de referencia](docs/RESOLUCION_REFERENCIA_AL026.md), elaborada con asistencia de IA y pendiente de revisión humana.

## Mesa de revisión y presentación

La aplicación incluye un modo presentación que oculta el formulario sin perder los resultados, un seguimiento del agente activo con tiempo observado y avance de etapas, y tarjetas de entradas/salidas. Es posible inspeccionar un agente anterior mientras sigue la ejecución y volver al seguimiento automático. La **Mesa de negociación** reúne los textos originales, riesgos registrados, referencias y propuestas enlazadas; permite filtrar por severidad y distingue propuestas retiradas y no disponibles de las pendientes de revisión. Es una vista determinista de la evidencia, no un agente nuevo ni un dictamen. No añade llamadas de IA. Los documentos y vídeo académicos anteriores representan su propia revisión histórica.

Para ensayar, seleccionar «Nuevo contrato · en blanco» o «AL-032 · Caso breve ficticio». Se puede editar o importar TXT/JSON; el programa avisa si los resultados visibles pertenecen al expediente anterior. No usar datos de clientes reales.

## Probarlo en Mac (macOS)

1. Extraer todo el ZIP. Instalar [Python 3.10+ para macOS](https://www.python.org/downloads/macos/) (universal2) y [Ollama para Mac](https://ollama.com/download/mac); mover Ollama a Aplicaciones y abrirlo. Ollama requiere macOS Sonoma 14 o posterior; chip M recomendado, Intel solo CPU ([requisitos oficiales](https://docs.ollama.com/macos)).
2. Abrir `PREPARAR_APOLO_MAC.command` por primera vez; comprueba el servicio y descarga el modelo local si falta. En adelante, abrir `INICIAR_APOLO_MAC.command`. Si Finder no lo abre, escribir `/bin/bash ` en Terminal, arrastrar el archivo .command y pulsar Intro. No desactivar Gatekeeper.
3. Abrir http://127.0.0.1:8765 si el navegador no se abre. Elegir AL-032 o importar [caso breve](CASO_CLASE_AL032.json), seleccionar Generativo local y ejecutar. La guía de campos está en la interfaz. Mantener Terminal y Ollama abiertos. La duración depende del equipo, no está garantizada.
4. Proyectar el modo presentación y observar el avance de los seis agentes. Antes de clase ejecutar un caso propio y guardar la traza. En modo reglas no se usa el modelo; el visor histórico funciona sin instalar nada.
5. El lanzador se puede verificar con `/bin/bash INICIAR_APOLO_MAC.command --check`. El paquete ligero se genera en CI. Las pruebas de arranque y HTTP no miden el rendimiento de Ollama en un portátil real.

## Probarlo en Windows

1. En GitHub, Code → Download ZIP. Extraer todos los archivos. No hace falta Git ni cuenta para descargar el repositorio público.
2. Instalar [Python 3.10+](https://www.python.org/downloads/) (marcar Add Python to PATH). Ejecutar `INICIAR_APOLO.cmd` y elegir «Reglas · demostración sin modelo» para comprobar la interfaz sin IA.
3. Para una prueba generativa, instalar y abrir [Ollama](https://ollama.com/download/windows). Ejecutar `PREPARAR_MODELO.cmd`: descarga `qwen2.5:3b` y arranca la aplicación. Abrir http://127.0.0.1:8765 si no se abre automáticamente.
4. Seleccionar AL-026, «Generativo local · seis agentes», y pulsar Ejecutar revisión. No cerrar la consola durante la ejecución. Exportar el JSON y guardar captura al terminar o si falla.
5. Para clase, llevar el visor y el vídeo en USB; una inferencia puede tardar varios minutos. El visor no llama al modelo y funciona sin red. No usar expedientes reales.

Linux/macOS: `ollama pull qwen2.5:3b`, `python3 servidor.py`. Alternativa de prueba sin interfaz en Windows: `PRUEBA_REAL.cmd`. Si el modelo no está disponible, no se genera informe ni se cambia automáticamente a reglas. El modelo requiere descarga, RAM, espacio de disco y recursos locales; no hay API comercial de pago.

## Resultados de referencia

- [CI de main 48122244453](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/48122244453) superado antes de esta revisión de clase; la edición académica cita 109 comprobaciones de la revisión de referencia.
- [AL-026, décima inferencia](evidencias/historico/REVISION_48112277383.md): 9/10 ejecuciones 3B completas; sexta etapa completada, 680,041 s, 14.540 tokens, dos reintentos, 6/9 observaciones y tres propuestas retiradas. [Traza original](evidencias/historico/inferencia_48112277383.json). El nuevo visor y vídeo reproducen esa misma ejecución, no una inferencia en directo.
- [Cuarta validación de casos](evidencias/historico/REVISION_48112277332.md): 3/4 casos no hostiles completos, AL-031 interrumpido en redacción por vinculación incorrecta; AL-030 bloqueado antes de Ollama. Las dos evaluaciones anteriores completaron 4/4. No ocultar la regresión.
- [Comparativa 3B/7B](evidencias/historico/COMPARATIVA_3B_7B.md): 470,840 frente a 739,722 s; 0/4 frente a 2/4 propuestas no retiradas. No se acredita superioridad jurídica general.
- Nueva mejora de diagnóstico: ante una propuesta mal vinculada, el reintento recibe identificador y cláusulas esperadas/recibidas; se mantiene el rechazo si persiste. Las regresiones controladas no equivalen a nueva inferencia.

La revisión jurídica humana sigue siendo imprescindible. Los controles de formato no miden precisión jurídica. No hay medición de RAM, GPU ni energía, ni autenticación corporativa.

## Documentación técnica

[Demostraciones y procedencia](docs/DEMOSTRACION.md) · [Protocolo de validación](docs/VALIDACION.md) · [Estado técnico](docs/ESTADO_ENTREGA.md) · [Historial de desarrollo](docs/HISTORIAL.md) · [Configuración de GitHub](GITHUB_CONFIGURACION.md).

El código, pruebas, manifiesto SHA-256 y evidencia histórica se mantienen por reproducibilidad. No es necesario entregar estos archivos como anexos separados. Las versiones anteriores del visor y vídeos se mantienen porque forman parte de las pruebas reproducibles.

**Herramientas:** ChatGPT (GPT-6.2) para asistencia en diseño, código, documentación y revisión; Qwen2.5 3B/7B ejecutado con Ollama para inferencias. Fuentes jurídicas oficiales en la memoria. No se atribuyen al grupo pruebas que no haya ejecutado personalmente.
