# Ejecución reproducible de notebooks

Este ejecutor ayuda a los colaboradores a mostrar qué celdas de los notebooks se ejecutaron realmente, usando
qué revisión del código fuente y qué entorno de Python. Guarda copias de los notebooks ejecutados
y un informe JSON sin reemplazar los notebooks de origen.

Una ejecución satisfactoria no demuestra la calidad del modelo. Revise los objetivos
de aprendizaje, el método de evaluación y los resultados medidos, además del informe
de ejecución. Las carpetas de traducciones siempre se excluyen.

## Preparar un entorno aislado

Use la versión de Python compatible con la lección que está revisando. Un entorno
virtual mantiene sus paquetes separados de los de otras lecciones y de los del sistema
Python. Instale primero las dependencias compatibles con la lección y, después, las herramientas
del ejecutor de esta carpeta.

Por ejemplo, desde la raíz del repositorio en PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Use la fuente de paquetes aprobada por su organización o el contenedor de enrutamiento correspondiente para las instalaciones.
No incluya URL de fuentes internas de paquetes ni credenciales en los archivos requirements.
El ejecutor no instala paquetes ni descarga código de PR por usted.

Las herramientas del ejecutor no incluyen PyTorch, TensorFlow, conjuntos de datos ni pesos de modelos.
Use un entorno separado para cada conjunto de dependencias incompatible. No mezcle
los entornos de lecciones de TensorFlow y PyTorch solo para ejecutar todas las suites en un
mismo comando.

## Ejecutar un notebook completo

Primero revise el código del notebook: ejecutarlo puede descargar datos, crear archivos en
el directorio de la lección y acceder a su entorno. El ejecutor no es un entorno aislado.
Cada notebook obtiene un kernel nuevo que usa el mismo ejecutable de Python con el que se inicia
el ejecutor, independientemente del nombre de kernel guardado en el notebook.

La raíz de origen puede ser este checkout o un checkout separado de la revisión exacta de la PR
Elija un directorio de evidencias nuevo **fuera** de ese checkout:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Use `--notebook` más de una vez para ejecutar varios notebooks. Como alternativa, seleccione
una suite predefinida:

| Suite | Cobertura del código fuente | PR relacionada |
|---|---|---|
| `nlp` | Siete notebooks de NLP con PyTorch, incluido GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | DQN de CartPole | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | NER con PyTorch | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Introducción a Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Embeddings de Gensim | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Estas suites identifican rutas, no implementaciones aprobadas o fusionadas. Un notebook
que no esté en el checkout seleccionado genera un error explícito en lugar de omitirse.
Apunte `--root` al checkout de la PR revisada correspondiente al probar una incorporación.
Mantenga el script del ejecutor en esta rama y ejecútelo contra ese código fuente separado:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` es un límite en segundos **por celda**, incluido el entrenamiento/y la descarga
de celdas. Un error o un tiempo de espera agotado hace que el comando termine con un código distinto de cero y conserve el
notebook ejecutado parcialmente. Los directorios de evidencias existentes nunca se sobrescriben.
Las etiquetas del notebook, como `skip-execution` o `raises-exception` no ocultan los errores.

## Interpretar los resultados de las pruebas rápidas con honestidad

Una ejecución rápida solo ejecuta las primeras celdas de código no vacías. Puede revelar rápidamente un
error de importación o configuración, pero no demuestra que el entrenamiento,
la evaluación o los ejercicios posteriores funcionen.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

El informe indica `smoke_passed`, nunca `passed`, incluso si el notebook es más corto
que el límite de la prueba rápida. Una ejecución completa nunca acepta `--max-cells`. Ninguno de los modos
reescribe modelos silenciosamente, reduce las épocas ni sustituye recursos no disponibles.

## Interpretar las evidencias

Lea `report.json` junto con los notebooks ejecutados en `notebooks/`.
Los informes incluyen la revisión de Git y el indicador de cambios locales, hashes SHA-256 del código fuente, el ejecutable de Python,
la versión/y las versiones de los paquetes instalados, la semilla solicitada y el dispositivo,/el recuento de celdas,
el tiempo transcurrido, la coherencia de las dependencias y los errores de ejecución.

El ejecutor borra los resultados guardados antes de la ejecución, exige que `pip check` se ejecute correctamente,
usa de forma predeterminada una configuración de CUDA visible para la CPU y fija las semillas de Python y de los paquetes instalados de
NumPy/y `--device auto` para conservar la visibilidad de la GPU de su
entorno, y `--seed` para cambiar la semilla inicial. El código del notebook
puede anular esos ajustes; documente su comportamiento. Las semillas aleatorias por sí solas no
garantizan resultados idénticos en distintos equipos, versiones de paquetes o conjuntos de datos.

Para garantizar la reproducibilidad, use un checkout limpio y conserve la especificación
del entorno compatible, además del inventario de versiones. Un indicador de cambios locales advierte que
el commit por sí solo no permite reproducir el código fuente: conserve también el parche revisado.
Los inventarios de paquetes contienen nombres/y versiones, no URL de registros privados.
Los resultados ejecutados y los mensajes de error pueden contener información confidencial;
revise los artefactos antes de compartirlos.

Use estas comprobaciones adicionales para las contribuciones revisadas:

| Área | Evidencias que se deben inspeccionar además de una ejecución satisfactoria |
|---|---|
| Dependencias de NLP | Versión de Python compatible, resolución limpia de dependencias, modelos realmente utilizados y cualquier descarga omitida de vectores preentrenados. Una ejecución modificada o parcial no equivale a una ejecución completa sin cambios. |
| DQN | Entrenamiento/recompensas de evaluación, cantidad de episodios, semilla y tiempo de ejecución medido en CPU. No infiera convergencia porque no haya excepciones. |
| NER | Tratamiento coherente de etiquetas BIO inválidas/o huérfanas entre el decodificador de entidades y la evaluación; un ejemplo explícito pequeño, además de puntuaciones a nivel de entidad en datos reservados. |
| Lightning | Llamadas reales a los bucles de entrenamiento, validación y prueba; salida del registro y/de la representación gráfica. `trainer.fit(...)` no ejecuta el bucle de prueba. |
| Gensim | Artículos que solo contienen elementos desconocidos, creación de lotes vacíos e inicializaciones de embeddings independientes para cada comparación. |

El ejecutor registra lo ocurrido; no certifica automáticamente estas
comprobaciones científicas ni declara seguras las combinaciones de paquetes no compatibles.

## Probar el ejecutor

Las pruebas del ejecutor ejecutan notebooks diminutos generados en repositorios temporales de Git.
Otras pruebas de la lógica de las lecciones cargan definiciones reales de los notebooks de
introducción a PyTorch y de algoritmos genéticos, usando sustitutos ligeros de tensores
cuando es necesario. Requieren las dependencias del ejecutor, pero no paquetes de aprendizaje automático,
conjuntos de datos ni descargas de modelos.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Las pruebas cubren la preservación del código fuente, la selección del intérprete/y del directorio de trabajo,
kernels nuevos, errores visibles en celdas y tiempos de espera agotados, notebooks ausentes, informes explícitos
de pruebas rápidas, conflictos de dependencias y rutas excluidas.
Las comprobaciones de las lecciones cubren las actualizaciones de parámetros/y gradientes, el retroceso para el problema de las N reinas y
la salida de los modelos de segmentación de PyTorch. Para este último caso, leen el
código fuente del notebook y comprueban que los modelos devuelvan puntuaciones sin procesar, tal como esperan la función de pérdida y
el umbral de la máscara. No demuestran la ejecución real de PyTorch ni la
convergencia del entrenamiento.

Las regresiones del asistente de NLP y de NER también requieren NumPy, que forma parte de las dependencias de la lección,
pero no PyTorch, TensorFlow, conjuntos de datos ni descargas de modelos:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Estas pruebas cargan las funciones auxiliares reales y las celdas de preparación y/evaluación del notebook.
Los sustitutos ligeros del entorno comprueban las pérdidas ponderadas por muestra, los tokens desconocidos,
las divisiones de oraciones reservadas y las máscaras de relleno; la ejecución completa del entorno
sigue siendo un paso de validación independiente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->