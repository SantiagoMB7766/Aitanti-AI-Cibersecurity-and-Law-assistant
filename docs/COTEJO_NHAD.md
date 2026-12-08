# Cotejo de la guía NHAD — APOLO LAW FIRM

Revisión de la presentación docente «Vuestro enjambre de agentes», caso práctico final, recibida el 8 de diciembre de 2026. No se publica el HTML docente. Este documento resume sus requisitos; no sustituye al enunciado Word de Canvas, que no se ha cotejado.

## Entrega y defensa

- Miércoles 9 de diciembre, 23:59, un correo por grupo a lmprieto@ejaso.com con copia a luis.latasa@ufv.es.
- Presentación PPTX o PDF, documentación (instrucciones, esquemas, capturas), enlaces a bots y conversaciones, vídeo breve si hay demo. Enlace de descarga si pesa demasiado.
- Viernes 11 de diciembre de 8:00 a 10:00, orden sorteado a las 8:00. 15 min por grupo: 3 cambio, 1 empresa y enjambre (persona elegida por el profesor), unos 9 bots, 2 preguntas. En grupos de seis, aproximadamente 1,5 min por persona. Todos deben conocer la colmena. Llevar copia USB.
- El caso supone el 30 % de la asignatura; sobre la nota de equipo se puede ajustar hasta ±2 puntos individualmente según defensa.

## Matriz de requisitos

| Requisito | Evidencia del repositorio | Cierre |
|---|---|---|
| Empresa concreta y problema realista | README, caso AL-026, memoria | Cubierto: despacho ficticio y revisión de contratos |
| Al menos un bot por persona | datos_proyecto.json, Instrucciones_agentes.txt | Seis agentes para cinco integrantes; confirmar reparto oral |
| Enjambre conectado | colmena.py, esquemas_agentes.json, visor histórico | Cubierto: intercambio JSON, validación y parada ante fallo persistente |
| Ocho puntos de cada bot | Instrucciones_agentes.txt, memoria y presentación | Una diapositiva y ficha por agente; preparar defensa individual |
| Qué no funcionó y riesgos | docs/VALIDACION.md y archivo histórico de Git | Errores reales documentados; diapositiva específica de evaluación |
| Evidencia de uso | Actions, trazas, capturas, vídeo y visor | Cubierto para revisiones históricas; no atribuirlas a otra revisión |
| Datos ficticios y fuentes autorizadas | datos_proyecto.json, README, política ficticia | Cubierto en casos incluidos; no introducir datos reales |
| Sin obligación de pago | Python, Node, Ollama, Qwen2.5 local | No API comercial; explicar hardware, electricidad y descarga |
| Cita IA final | README, memoria y diapositiva final | Declaración breve de ChatGPT y Qwen/Ollama |
| Entrega y enlaces | README, seis archivos académicos (PPTX/PDF, DOCX/PDF, vídeo, visor) y enlaces de abajo | Integrantes confirmados; enviar y ensayar |

## Enlaces a los bots y conversaciones

No hay seis chats públicos alojados: son seis agentes locales que hacen llamadas independientes a Ollama con instrucciones y esquemas específicos. Se aportan enlaces a la implementación, al visor y a la traza real archivada como registro de las interacciones; confirmar que el profesor acepta este equivalente al enlace a conversaciones.

- [Implementación de los seis agentes](../colmena.py).
- [Instrucciones por agente: Recepción, Análisis contractual, Análisis de riesgos, Consulta jurídica, Redacción contractual y Control de calidad](../Instrucciones_agentes.txt).
- [Esquemas de intercambio](../esquemas_agentes.json).
- [Visor de las seis etapas](../Demostracion_interactiva.html) y [vídeo de 70 s](../Demo_APOLO.mp4).
- [Traza real de la tercera ejecución](../evidencias/historico/inferencia_48088222904.json) y [ejecución original de Actions](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/48088222904).
- [Validación de cinco casos ficticios](VALIDACION.md) y [estado de las pruebas](ESTADO_ENTREGA.md).

El enlace al HTML en GitHub permite descargarlo y abrirlo localmente. El visor no llama al modelo y reproduce una ejecución histórica. No publicar capturas o conversaciones privadas, contraseñas ni datos reales.

## Puntos para la defensa

Cada integrante debe explicar problema, alternativa, funcionamiento, plataforma/modelo/herramientas, procedencia de datos, límites, fallo comprobado e intercambio con otros agentes. La validación JSON comprueba formato, identificadores y referencias; no garantiza exactitud jurídica. La revisión humana es necesaria y el sistema no envía ni firma contratos. En la novena y décima inferencias principales se retiraron todas las propuestas; el hecho se conserva en la memoria, presentación y demostración. La inyección conocida AL-030 se bloqueó; no se garantiza resistencia a toda inyección.

Los cinco integrantes ya figuran en los materiales. El grupo debe acordar el reparto oral, revisar el fondo jurídico y enviar la entrega. El Word de Canvas no se ha cotejado. Las pruebas, el vídeo y los documentos académicos tienen fechas de corte explícitas. No se afirma que la entrega esté enviada ni que las propuestas sean jurídicamente correctas.

## Materiales finales

[Guía de preparación interna](Guia_del_equipo.pdf) (reparto elegido por el grupo). [Visor de la décima ejecución](../Demostracion_interactiva.html), autónomo y sin conexión. El vídeo de entrega dura 70 segundos y reproduce la traza histórica en la interfaz actual. La presentación tiene 14 diapositivas; la guía interna explica los seis agentes y el ensayo. La cuarta evaluación y su fallo están descritos en memoria y presentación.

[Presentación](../Presentacion_Apolo_Law_Firm.pdf) · [Memoria](../Memoria_Apolo_Law_Firm.pdf) · [Vídeo](../Demo_APOLO.mp4) · [Traza de la décima ejecución](../evidencias/historico/inferencia_48112277383.json).
