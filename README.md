# APOLO LAW FIRM

Revisión de contratos empresariales con seis agentes de IA locales. Proyecto académico de NHAD · Universidad Francisco de Vitoria. Despacho y contratos ficticios.

## Descargas e instalación

| Archivo | Uso |
|---|---|
| [Entrega académica completa — ZIP](descargables/Entrega_Academica_APOLO.zip?raw=true) | Todo en un archivo: presentación, memoria, vídeo, guías, comandos, casos, evidencias y paquetes Mac/Windows |
| [Windows 64 bits — ZIP con ejecutable](descargables/APOLO_Windows.zip?raw=true) | Extraer y abrir `APOLO_Windows.exe` |
| [Mac — ZIP con lanzadores](descargables/APOLO_Mac.zip?raw=true) | Extraer y abrir `PREPARAR_APOLO_MAC.command` |
| [Guía del equipo (PDF)](docs/Guia_del_equipo.pdf?raw=true) | Instalación, campos, casos, seis agentes y defensa |
| [PowerPoint](Presentacion_Apolo_Law_Firm.pptx?raw=true) · [PDF](Presentacion_Apolo_Law_Firm.pdf?raw=true) | Presentación académica de 14 diapositivas |
| [Memoria PDF](Memoria_Apolo_Law_Firm.pdf?raw=true) · [Word](Memoria_Apolo_Law_Firm.docx?raw=true) | Documentación académica |
| [Vídeo (70 s)](Demo_APOLO.mp4?raw=true) | Reproducción de una inferencia registrada |
| [Visor interactivo](Demostracion_interactiva.html?raw=true) | Descargar HTML y abrir en el navegador; sin IA nueva ni instalación |

**Primera vez:** instalar [Python 3.10+](https://www.python.org/downloads/) y [Ollama](https://ollama.com/download) para ejecutar IA generativa. Python basta para el motor de reglas. El modelo Qwen2.5:3b se descarga una vez; no hace falta una cuenta ni pagar por consulta.

- **Windows:** abrir el EXE, elegir 1 para preparar el modelo o 2 para iniciar. El lanzador x64 no tiene firma digital; si Windows lo bloquea, utilizar los archivos `.cmd` del código fuente incluido, sin desactivar las protecciones.
- **Mac:** macOS 14+ para Ollama; instalar Python y Ollama, abrir Ollama, ejecutar PREPARAR_APOLO_MAC.command. En adelante, INICIAR_APOLO_MAC.command. Si Finder no lo abre, escribir `/bin/bash ` en Terminal, arrastrar el lanzador y pulsar Intro.
- **Ubuntu / WSL:** descargar el código o clonarlo y ejecutar:

```bash
git clone https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant.git APOLO-Law-Firm
cd APOLO-Law-Firm
bash INICIAR_APOLO.sh --check
bash INICIAR_APOLO.sh
```

Para IA desde Ubuntu, instalar Ollama para Linux, abrir su servicio local (si no está iniciado, `ollama serve` en otra terminal) y ejecutar `bash INICIAR_APOLO.sh --prepare`. En WSL abrir el navegador de Windows en localhost si está disponible el reenvío de puertos; alternativamente usar el ejecutable Windows. No exponer el servidor a internet.

Abrir [http://127.0.0.1:8765](http://127.0.0.1:8765) si el navegador no se abre. Mantener la consola abierta.

## Mac: instalar desde Terminal (recomendado)

Con Python 3.10+, Ollama y las herramientas de Xcode ya instalados, ejecutar en Terminal, una línea cada vez:

```bash
cd ~/Desktop
git clone https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant.git APOLO-Law-Firm
cd APOLO-Law-Firm
open -a Ollama
bash INICIAR_APOLO_MAC.command --check
bash INICIAR_APOLO_MAC.command --prepare
```

La última orden comprueba y descarga el modelo si falta y abre la interfaz. No cerrar Terminal. Si no abre el navegador, visitar http://127.0.0.1:8765. Para volver a iniciar: `cd ~/Desktop/APOLO-Law-Firm && bash INICIAR_APOLO_MAC.command`. Para actualizar con el programa cerrado: `git pull --ff-only`. No desactivar Gatekeeper ni usar sudo. El nombre del repositorio remoto se mantiene por motivos históricos.

[Guía sencilla de preparación y entrega](docs/GUIA_CLASE.md).

## Windows: instalar desde PowerShell

Consultar [comandos completos de Windows](docs/COMANDOS_WINDOWS.txt). Para el grupo, abrir primero [EMPEZAR_AQUI.txt](EMPEZAR_AQUI.txt) dentro del ZIP; incluye el orden de preparación y reparto propuesto.

## Realizar una prueba

Seleccionar AL-032 (caso breve), AL-026 (caso del vídeo) o Nuevo contrato. Referencia interna, cliente y proveedor ficticios, importe numérico en euros, duración, objetivo y cláusulas. Una cláusula por línea (`C1 | texto`), identificadores únicos; hasta 15 cláusulas y 6.500 caracteres JSON. Si falta un dato, dejarlo vacío.

Elegir IA local · seis agentes y pulsar Ejecutar revisión. El modo presentación permite seguir las etapas y mostrar la mesa de negociación. Exportar el JSON y revisar las fuentes y propuestas. **Reglas no es IA generativa.** La inferencia puede tardar varios minutos. Los datos incompletos y las contradicciones se marcan para revisar, no detienen el flujo. Si una respuesta no cumple el formato o pierde un enlace obligatorio, se reintenta; si sigue fallando, ese paso utiliza comprobaciones automáticas de respaldo, identificadas en pantalla y en el JSON. No se presentan como una respuesta válida del modelo. Los fallos de Ollama, entradas inválidas y las instrucciones hostiles conocidas siguen bloqueando la revisión. Ensayar antes de clase.

## Enjambre

Recepción → Análisis contractual → Análisis de riesgos → Consulta jurídica → Redacción contractual → Control de calidad → revisión humana.

Cada agente tiene instrucciones y un esquema propios; el coordinador valida los relevos. [Instrucciones](Instrucciones_agentes.txt) · [Implementación](colmena.py) · [Esquemas](esquemas_agentes.json) · [Fuentes y casos](datos_proyecto.json).

La aplicación no firma, envía ni aprueba contratos. No introducir datos reales. Las propuestas generadas requieren revisión jurídica. Un resultado completo no demuestra exactitud.

## Evidencias y desarrollo

[Requisitos del profesor](docs/COTEJO_NHAD.md) · [Estado y límites](docs/ESTADO_ENTREGA.md) · [Demostración](docs/DEMOSTRACION.md) · [Validación](docs/VALIDACION.md) · [Historial anterior a la limpieza](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/blob/9133dff29b1de0bdca97077b1ec8cb750a13a94c/docs/HISTORIAL.md).

El vídeo y la presentación conservan sus evidencias históricas. Las nuevas inferencias y validación de la revisión 3f4eb7a terminaron correctamente ([inferencia](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/48125022376), [validación](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/48125022271)). El arranque Linux y pruebas de software son verificables; no se ha completado la prueba nativa de macOS ni Windows. Los dos intentos del runner Mac se cancelaron antes de ejecutar código. Las comprobaciones nativas quedan en el workflow manual separado; no son pruebas de inferencia.

Los descargables son archivos permanentes del repositorio. Se mantienen los archivos necesarios para ejecutar, probar y regenerar la entrega, y las trazas originales usadas como casos de regresión. Las antiguas capturas, vídeos, informes y resultados de pruebas se conservan en el [archivo histórico de Git](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/tree/9133dff29b1de0bdca97077b1ec8cb750a13a94c/). No hay que instalar dependencias de desarrollo para usar APOLO.

## Estructura

- Aplicación: `servidor.py`, `colmena.py`, `controles_fondo.py`, `datos_proyecto.json`, `engine.js` y `Apolo_Law_Firm.html`.
- Lanzadores: `INICIAR_APOLO*`, preparación del modelo y `launcher/`.
- Entrega: presentación, memoria, vídeo y visor vigentes; `descargables/` contiene los tres ZIP oficiales.
- `docs/` contiene las guías y referencias académicas vigentes; `evidencias/` conserva únicamente las trazas necesarias para demostrar y probar el proyecto.
- Pruebas y compilación: `test_*.py`, `test.js`, `browser_test.py` y scripts de empaquetado. Sus resultados locales se ignoran; CI publica los nuevos como artefactos.

Para regenerar documentos, vídeo y paquetes, consultar [Demostración](docs/DEMOSTRACION.md). El manifiesto SHA-256 verifica los archivos publicados.

**IA utilizada:** ChatGPT (GPT-6.2) para asistencia en desarrollo y documentación; Qwen2.5:3b/7b mediante Ollama para inferencias. Consultar memoria y referencias. El grupo debe ensayar, repartir los agentes, cotejar el enunciado Word de Canvas y revisar sus propias pruebas antes de la entrega.
