# Contribuir a AI for Beginners

Gracias por ayudar a quienes están aprendiendo. Puedes mejorar una lección, corregir un cuaderno, reparar un enlace o hacer más clara una explicación. Esta guía explica cómo proponer un cambio y qué buscan los revisores. Los agentes de programación con IA también deben seguir [AGENTS.md](./AGENTS.md).

## Antes de empezar

**Acuerdo de licencia de contribución (CLA).** La mayoría de las contribuciones requieren un CLA que indique que tienes derecho a concedernos, y que efectivamente nos concedes, los derechos para usar tu contribución. Para obtener más detalles, visita <https://cla.opensource.microsoft.com>. Cuando abres una solicitud de incorporación de cambios, un bot comprueba si tienes que firmar y te indica qué hacer. Firmas una sola vez para todos los repositorios que usan el CLA de Microsoft.

**Código de conducta.** Este proyecto sigue el [Código de conducta de código abierto de Microsoft](./CODE_OF_CONDUCT.md). Envía tus preguntas o inquietudes a [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Preguntas y ayuda.** Consulta [SUPPORT.md](./SUPPORT.md). Informa de forma privada sobre una vulnerabilidad de seguridad, tal como [SECURITY.md](./SECURITY.md) lo describe. No abras una incidencia pública al respecto.

## Las traducciones se generan automáticamente

> **No edite los archivos traducidos.** Todas las traducciones las completa automáticamente [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) a partir del texto fuente en inglés. No se aceptan cambios manuales en las traducciones, y el traductor las sobrescribe.

- No agregues, edites, cambies el nombre ni elimines nada en `translations/`, `translated_images/` ni ninguna otra carpeta llamada `translations`.
- Para corregir un error que aparece en todos los idiomas, corrige el archivo en inglés de este repositorio. Las traducciones se actualizan automáticamente.
- Para informar de un problema en un idioma, como una redacción incorrecta, un formato incorrecto o texto sin traducir, o para solicitar un nuevo idioma, abre una incidencia en [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Una solicitud de incorporación de cambios que modifique archivos traducidos se cerrará con una referencia a esta sección.

Hay más detalles en [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Qué aportar

Buenas contribuciones:

- Corrige errores tipográficos y gramaticales, y enlaces rotos o desplazados.
- Repara el código que ya no funciona porque cambió una biblioteca, se retiró un modelo o se trasladó un conjunto de datos.
- Explica un concepto con mayor claridad o añade texto alternativo, texto descriptivo para los enlaces y pies de foto.
- Aborda un tema de la lista «Se buscan contribuciones» en [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Abre una incidencia y espera a que responda una persona encargada del mantenimiento antes de empezar una lección o un proyecto nuevos, añadir una dependencia o herramienta nuevas, modificar el sitio, el proceso de compilación o CI, o reescribir varias lecciones.

## Directrices

### Hazlo breve y explica por qué

Haz un cambio lógico por solicitud de incorporación de cambios. Explica qué cambió y por qué («el enlace devolvió 404», «el notebook falló con la versión actual de Keras»). Los revisores leen primero la descripción. Enlaza la incidencia relacionada.

### Haz que se ejecute el código

Ejecuta cada cuaderno o script que modifiques, de principio a fin, en un entorno nuevo, e indica en la solicitud de cambios qué ejecutaste. Usa Python 3.11 o 3.12 (consulta [troubleshoot.md](./troubleshoot.md)). Etiqueta cada comprobación `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` o `NOT RUN`, indica el comando y el entorno, y no presentes una ejecución de prueba rápida como una ejecución completa. [AGENTS.md](./AGENTS.md) define las etiquetas, y [etc/notebook-tests](./etc/notebook-tests/README.md) puede ejecutar un cuaderno y guardar las evidencias.

### Usa modelos actuales y compatibles

Todo modelo que se pida a un alumno que use en una muestra, ejercicio o laboratorio no debe estar obsoleto, retirado, ser heredado ni estar en versión preliminar. Lo ideal es que le queden al menos seis meses de disponibilidad publicada.

Si encuentras un modelo obsoleto, reemplázalo. Luego vuelve a ejecutar y corrige todos los ejemplos de código y ejercicios que lo hayan usado, y actualiza el texto, las salidas, las capturas de pantalla y las preguntas del cuestionario que lo mencionen. Ejecuta la [comprobación previa del modelo](./etc/model-preflight/README.md) y pega su registro en la pull request. Las menciones históricas, como «GPT-3 apareció en 2020», conservan sus nombres originales. Las reglas completas están en [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Fijar y sincronizar dependencias

Fija los paquetes en versiones exactas en los registros públicos (PyPI y npm). Mantén `requirements.txt` y `.devcontainer/requirements.txt` idénticos. Binder tiene su propio `binder/requirements.txt`. Explica cualquier dependencia nueva en la solicitud de incorporación de cambios y nunca incluyas credenciales ni URL de fuentes privadas de paquetes.

### Cuestionarios

Edita el código fuente del cuestionario en inglés, `etc/quiz-src/questions-en.txt`. No edites el JSON generado en `etc/quiz-app/src/assets/translations/`. Indica en la solicitud de incorporación de cambios que se modificó el código fuente del cuestionario, para que una persona responsable pueda regenerar el JSON. Antes de cambiar la aplicación del cuestionario, ejecuta `npm run lint` en `etc/quiz-app`.

### Enlaces, imágenes y accesibilidad

Usa enlaces relativos dentro del repositorio y textos descriptivos para los enlaces. Comprueba que todos los enlaces que añadas o conserves sigan funcionando. Añade a cada imagen un texto alternativo que describa lo que muestra.

### No incluyas secretos ni datos personales

No incluyas claves, tokens, endpoints, datos personales ni URL privadas de fuentes de paquetes en las confirmaciones, y comprueba también que los resultados de los notebooks no los contengan.

## Lista de verificación de la solicitud de extracción

El [plantilla de solicitud de incorporación de cambios](./.github/PULL_REQUEST_TEMPLATE.md) tiene la misma lista.

- [ ] Un único cambio lógico, y la descripción explica por qué.
- [ ] Solo archivos en inglés. Ningún cambio en `translations/`, `translated_images/` ni en ninguna otra carpeta llamada `translations`.
- [ ] Ejecuté cada notebook o script que modifiqué, e indico qué se ejecutó y qué no.
- [ ] Todos los modelos de las muestras modificadas están actualizados. Cuando reemplacé uno, volví a ejecutar todo lo que lo usaba y adjunté el registro de preflight.
- [ ] Los enlaces funcionan y las imágenes tienen texto alternativo.
- [ ] Las dependencias están fijadas y los dos archivos requirements coinciden.
- [ ] No hay secretos, puntos de conexión ni datos personales.
- [ ] Añadí una línea a [changelog.md](./changelog.md) si los estudiantes notarán el cambio.

## Alcance editorial y productos de terceros

Este curso enseña ideas, no productos. Una lección menciona una herramienta, biblioteca, modelo o servicio cuando ayuda a los estudiantes a comprender un concepto o completar un ejercicio, y enlaza a la documentación oficial. Las solicitudes de incorporación de cambios que promocionen un producto, servicio, curso, boletín informativo o proyecto personal que no sea necesario para una lección quedan fuera del alcance, a menos que un responsable de mantenimiento haya dado su aprobación en una incidencia con antelación. No añadas enlaces de afiliados ni de seguimiento.

## Revisión y comprobaciones automatizadas

Un mantenedor revisa cada solicitud de incorporación de cambios. Las comprobaciones automatizadas incluyen CodeQL, un análisis de seguridad de los cuadernos y pruebas de seguridad y del navegador para la aplicación de cuestionarios. Dependabot propone actualizaciones de dependencias. Los cambios en `.github/`, así como en `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` y `CODE_OF_CONDUCT.md`, siempre requieren la revisión de un mantenedor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->