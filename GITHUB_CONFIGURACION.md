# Publicación y flujo de trabajo

El repositorio de Aitanti es un espacio de desarrollo para APOLO LAW FIRM, proyecto académico independiente. `main` conserva la versión estable; los cambios se preparan en ramas `apolo/*` y se revisan mediante PR.

1. `APOLO CI` ejecuta las pruebas de software en cada PR dirigida a `main` y en cada push a `main`. El check obligatorio es **Pruebas de software** (workflow `APOLO CI`), una vez que haya aparecido en GitHub. Incluye Python, JavaScript, pruebas HTTP y Chromium. No activar checks inexistentes.
2. `APOLO - Inferencia real` se ejecuta tras cambios relevantes integrados en `main` y puede lanzarse manualmente desde Actions. Usa exclusivamente el caso ficticio incluido; `qwen2.5:3b` es el modelo predeterminado. El artefacto `apolo-inferencia-real` conserva la traza incluso si falla. No es un check obligatorio de cada PR.
3. En Settings → General → Pull Requests, activar Allow auto-merge. En Rulesets proteger `main`: exigir PR, 0 aprobaciones obligatorias para este proyecto, bloquear force push y eliminación, exigir el check de software una vez disponible. Activar la actualización de ramas antes de fusionar si se desea máxima protección. No fusionar si falla CI.
4. La integración de ChatGPT debe tener acceso de escritura al repositorio. No compartir tokens, contraseñas ni datos reales. Los runners estándar de repositorios públicos no generan cargos por minutos estándar de Actions; no contratar runners especiales ni usar APIs de pago.
5. `PUBLICAR_GITHUB.cmd` queda como mecanismo de recuperación o importación desde un ZIP íntegro en un repositorio vacío; no usarlo para sobrescribir este repositorio una vez inicializado. Para cambios posteriores usar Git y PR.

No se debe afirmar una ejecución generativa hasta contar con una traza completa verificable. La memoria y las diapositivas reflejan los resultados locales conocidos en la fecha de preparación, no resultados futuros de Actions.
