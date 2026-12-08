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
| Al menos un bot por persona | datos_proyecto.json, Instrucciones_agentes.txt | Seis agentes; confirmar número de personas y reparto |
| Enjambre conectado | colmena.py, esquemas_agentes.json, visor histórico | Cubierto: intercambio JSON, validación y parada ante fallo persistente |
| Ocho puntos de cada bot | Instrucciones_agentes.txt, guion y materiales académicos | Comprobar diapositivas finales y defensa individual |
| Qué no funcionó y riesgos | docs/VALIDACION.md, evidencias/historico/ | Errores reales documentados; comprobar diapositiva específica |
| Evidencia de uso | Actions, trazas, capturas, vídeo y visor | Cubierto para revisiones históricas; no atribuirlas a otra revisión |
| Datos ficticios y fuentes autorizadas | datos_proyecto.json, README, política ficticia | Cubierto en casos incluidos; no introducir datos reales |
| Sin obligación de pago | Python, Node, Ollama, Qwen2.5 local | No API comercial; explicar hardware, electricidad y descarga |
| Cita IA final | README, materiales y guion | Confirmar modelo/versiones exactas y formato Biblioteca UFV |
| Entrega y enlaces | Checklist_entrega.txt, Correo_entrega.txt, enlaces de abajo | Confirmar datos académicos, ensayar, enviar |

## Enlaces a los bots y conversaciones

No hay seis chats públicos alojados: son seis agentes locales que hacen llamadas independientes a Ollama con instrucciones y esquemas específicos. Se aportan enlaces a la implementación, al visor y a la traza real archivada como registro de las interacciones; confirmar que el profesor acepta este equivalente al enlace a conversaciones.

- [Implementación de los seis agentes](../colmena.py).
- [Instrucciones por agente: Intake, Contract Analyst, Risk Analyst, Legal Research, Contract Drafting y Quality Control](../Instrucciones_agentes.txt).
- [Esquemas de intercambio](../esquemas_agentes.json).
- [Visor de las seis etapas](../Demostracion_AL026.html) y [vídeo de 60 s](../Demo_Generativa_AL026.mp4).
- [Traza real de la tercera ejecución](../evidencias/historico/inferencia_48088222904.json) y [ejecución original de Actions](https://github.com/SantiagoMB7766/Aitanti-AI-Cibersecurity-and-Law-assistant/actions/runs/48088222904).
- [Validación de cinco casos ficticios](VALIDACION.md) y [estado de las pruebas](ESTADO_ENTREGA.md).

El enlace al HTML en GitHub permite descargarlo y abrirlo localmente. El visor no llama al modelo y reproduce una ejecución histórica. No publicar capturas o conversaciones privadas, contraseñas ni datos reales.

## Puntos para la defensa

Cada integrante debe explicar problema, alternativa, funcionamiento, plataforma/modelo/herramientas, procedencia de datos, límites, fallo comprobado e intercambio con otros agentes. La validación JSON comprueba formato, identificadores y referencias; no garantiza exactitud jurídica. La revisión humana es necesaria y el sistema no envía ni firma contratos. En la novena inferencia principal se retiraron todas las propuestas, hecho que debe explicarse y no ocultarse. La inyección conocida AL-030 se bloqueó; no se garantiza resistencia a toda inyección.

Pendientes de confirmación por el grupo: integrantes y reparto, revisión humana del fondo, formato de cita Biblioteca UFV, cotejo con Word de Canvas y prueba de acceso a los enlaces. Las pruebas, el vídeo y los documentos académicos tienen fechas de corte explícitas. No se afirma que la entrega esté enviada ni que las propuestas sean jurídicamente correctas.
