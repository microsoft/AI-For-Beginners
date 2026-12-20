# Comprobador de compatibilidad con Python

Usa esta carpeta para responder una pregunta antes de cambiar una versión de Python en
el curso: **¿se puede instalar cada archivo de requisitos de un carril desde wheels en
esa versión de Python??**

El comprobador consulta el resolutor de pip. Nunca instala un paquete, nunca compila
nada desde el código fuente y nunca ejecuta código de notebooks. Por lo tanto, un portátil con una sola versión de Python
puede evaluar Python 3.11, 3.12, 3.13, 3.14 y 3.15 en Windows y
Linux. La versión de Python de destino es solo un número que se le indica a pip.

> **Borrador para revisión de mantenimiento.** Nada de esta carpeta se ejecuta en CI. El
> flujo de trabajo en `ci-draft/` se mantiene fuera de `.github/` a propósito.

## Contenido de esta carpeta

| Ruta | Propósito |
|---|---|
| `check_lane.py` | El comprobador. Solo usa la biblioteca estándar de Python. |
| `lanes.json` | Definiciones de carriles, conjuntos de requisitos, plataformas y la lista de fallos esperados. |
| `fixtures/` | Ejecuciones registradas del resolutor, para que las pruebas y `--from-fixtures` funcionen sin conexión. |
| `tests/` | Pruebas unitarias sin conexión. Nunca inician pip. |
| `ci-draft/lane-checks.yml` | Borrador de flujo de trabajo de GitHub Actions, no activo. |

## Ejecutar un carril

1. Desde la raíz del repositorio, crea un entorno pequeño para el comprobador. Usa
   Python 3.10 o posterior: las pruebas unitarias pasan en 3.10, 3.11, 3.12, 3.13, 3.14
   y 3.15; no se probaron versiones anteriores. No hace falta tener instalada
   la versión de Python del carril.

   ```powershell
   python -m venv .venv-compat
   ```

   En Linux o macOS, usa `python3 -m venv .venv-compat`y ejecuta
   `./.venv-compat/bin/python` dondequiera que los comandos de abajo indiquen
   `.\.venv-compat\Scripts\python.exe`. El comprobador necesita la opción de `--report`
   pip y solo se probó con pip 26.1 y 26.3, así que usa pip 26 o posterior.

2. Comprueba un carril o todos:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Lee la línea de estado de cada archivo de requisitos (consulta la tabla de abajo). El
   código de salida es `0` si se resuelven todos los archivos o se produce un fallo esperado, `1`
   si falla la comprobación de un carril y `2` si hay algún problema con la herramienta,
   el índice o `lanes.json`. Un `2` no es una prueba sobre el carril: vuelve a ejecutarlo.

pip lee el índice de paquetes de **tu propia configuración de pip**. El comprobador
no acepta una opción de índice, nunca imprime la dirección del índice y nunca
la escribe en un archivo. No añadas la dirección de un índice, un token ni credenciales a ningún
archivo de esta carpeta.

## Leer el resultado

| Estado | Significado |
|---|---|
| `RESOLVES` | pip encontró un wheel para cada paquete en esta versión de Python y plataforma. |
| `NO WHEEL FOR <platform>` | Al menos un requisito no tiene un wheel instalable. Las líneas de bloqueo indican el paquete, la versión y el motivo (por ejemplo `Requires-Python`, que no hay un wheel para esta etiqueta o que solo hay una versión candidata preliminar). |
| `CONFLICT` | Todos los paquetes tienen un wheel, pero no se pueden satisfacer juntos todas las versiones fijadas. Se indican los paquetes en conflicto. |
| `EXPECTED-FAIL` | El conjunto falla como `lanes.json` indica que debería, y se imprime el motivo. |
| `UNEXPECTED-PASS` | Un conjunto que figura como fallo esperado ahora se resuelve. Elimínalo de `expected_fail` y celébralo. |
| `ERROR` | Hubo un problema con la herramienta o el índice (tiempo de espera agotado, error HTTP). Vuelve a ejecutarlo. |

La tabla de paquetes enumera cada paquete resuelto con su versión y etiqueta del wheel.
Una `*` marca un paquete incluido en el archivo de requisitos. Los demás se
incorporaron como dependencias.

Un bloqueo marcado como `(needed by <package>)` es una dependencia que pip encontró a través de
otro paquete. La nota de pip sobre las versiones omitidas no indica a qué proyecto
pertenece cada versión, así que el comprobador no usa esa nota para ese tipo de bloqueo
ni para ningún bloqueo que encuentre al ejecutar varios requisitos. Informa
`no-wheel` a menos que pip indique que el paquete necesita otra versión de
Python. El comprobador solo usa la nota cuando le pregunta a pip por un único requisito
por separado. Por eso `--no-diagnose`, que omite esas ejecuciones de un solo requisito,
muestra un paquete cuya versión más reciente necesita otra versión de Python como `no-wheel`.

Para obtener el panorama completo de una versión de Python, comprueba directamente un archivo de requisitos:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Para completar una matriz de varias versiones de Python y plataformas (esto tarda un poco;
`--record` guarda cada celda y `--reuse` omite las celdas que ya están guardadas):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Usa `--list` para ver todos los conjuntos de requisitos, las plataformas y los carriles.

## Cómo funciona

Para cada celda (un conjunto de requisitos, una versión de Python y una plataforma) el comprobador ejecuta

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

y lee el informe JSON de la salida de pip. No se instala nada, y el
informe (que contiene las direcciones de descarga) se recorta en memoria, por lo que esas
direcciones nunca llegan a un archivo.

- **Por qué es rápido:** el índice proporciona metadatos de paquetes, así que pip no
  descarga wheels grandes para resolverlos.
- **Por qué `--only-binary=:all:`:** el curso no debería compilar paquetes en el
  portátil del estudiante. Un paquete que solo tiene una versión de código fuente cuenta como «sin wheel».
- **Marcadores de entorno:** el comprobador le indica a pip qué valores de `sys_platform`,
  `os_name` y otros similares se aplican a la plataforma de destino. Solo se pueden sustituir los marcadores
  enumerados en `allowed_marker_overrides` .
- **Líneas omitidas:** si el marcador propio de una línea es falso en la versión de Python de destino (por
  ejemplo, `foundry-local-sdk>=2.5.0; python_version < "3.15"` comprobada en 3.15,),
  pip omite la línea sin ningún error. El comprobador imprime un `note:` por cada línea
  omitida, para que un marcador no oculte accidentalmente la falta de un wheel. Para hacer que
  pip falle explícitamente, mantén un límite inferior simple y no incluyas el marcador.
- **Encontrar la causa:** cuando falla un archivo completo, el comprobador prueba cada
  requisito por separado, elimina los que fallan y vuelve a resolver el resto.
  Así, una ejecución del carril puede indicar varios bloqueos (y distinguir un conflicto real
  de la falta de un wheel).
- **Versiones preliminares:** si solo se puede instalar una versión preliminar, el estado
  es `NO WHEEL` a menos que el conjunto solicite `pre` en `lanes.json`.

### Plataformas

| Nombre en `lanes.json` | Qué representa |
|---|---|
| `win_amd64` | Windows en x86-64. |
| `manylinux2014_x86_64` | Linux con la etiqueta de wheel común más antigua. |
| `manylinux_2_28_x86_64` | Linux con una versión actual de glibc. Usa esta para los carriles de Linux: NumPy 2.3 y versiones posteriores solo publican wheels `manylinux_2_27` y `manylinux_2_28` , por lo que `manylinux2014_x86_64` muestra falsos resultados de «sin wheel» para esos paquetes. |
| `macosx_14_0_arm64` | macOS en Apple silicon. |

## Cambiar un carril

Todo está en `lanes.json`.

1. Para añadir un conjunto de requisitos, añade una entrada en `requirement_sets`. Indica
   un archivo (`"file": "requirements.txt"`), la `pip:` lista de un archivo conda
   (`"file": "environment.yml", "section": "pip"`)o enumera las líneas en línea
   (`"inline": ["numpy>=2"]`).
2. Para usarlo en un carril, añade su nombre a la `sets`del carril. Esos conjuntos deben resolverse.
3. Para registrar un problema conocido, mueve el conjunto a `expected_fail` con los
   paquetes y un motivo de al menos una oración:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Vuelve a ejecutar el carril. Cuando se resuelva un bloqueo, verás `UNEXPECTED-PASS`,
   , que es la señal para actualizar `lanes.json` y el plan.

## Registrar las ejecuciones para las pruebas

Los fixtures son las respuestas del resolutor con todas las direcciones eliminadas. Para cada ejecución de pip,
un fixture conserva las líneas de requisitos, el código de salida, el texto de error de pip y
un informe recortado: nombre del paquete, versión, nombre de archivo del wheel y si se solicitó,
se retiró o estuvo limitado por `Requires-Python`. Nunca conserva una dirección de
descarga, un hash de archivo, la dirección del índice ni una ruta local. Vuelve a registrarlos
después de cambiar `lanes.json` o un archivo de requisitos:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Reprodúcelos sin pip ni conexión de red:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Un fixture está «desactualizado» cuando han cambiado las líneas de requisitos, la versión de Python, la
plataforma o las sustituciones de marcadores. El comprobador lo indica en lugar de
hacer conjeturas.

## Ejecutar las pruebas

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Las pruebas funcionan sin conexión. También comprueban que ningún archivo distribuido contenga una URL, un
enlace de descarga, un hash de archivo ni una ruta local.

## Qué no puede decirte el comprobador

- **Paquetes de conda.** `pytorch`, `torchvision` y `opencv` en los archivos conda
  no son paquetes de pip y no se comprueban. El
  `conda-pins-proxy` conjunto solo le pregunta a pip por las mismas versiones fijadas,
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` etcétera,). Las compilaciones de conda
  son independientes, así que considera ese conjunto una orientación, no una prueba.
- **Si el código se ejecuta.** Un conjunto resuelto puede fallar al importarse o al ejecutarse
  . Usa `etc/notebook-tests` para ejecutar notebooks.
- **La realidad del repositorio original.** El resultado describe el índice de paquetes que tu pip
  está configurado para usar. Puede que haya un wheel más reciente en otro índice, y un índice
  puede ir a la zaga del registro público.
- **CI público.** Los ejecutores alojados en GitHub usan el registro público. Una ejecución correcta
  allí muestra lo que ofrece el registro público. No demuestra que el índice
  de tu propio equipo ofrezca los mismos archivos.
- **Paquetes que se instalan desde Git.** Las líneas de requisitos con URL o rutas se
  rechazan a propósito, así que un archivo de requisitos no puede dirigir el comprobador a otro índice.

Si detienes una ejecución antes de tiempo, elimina la carpeta `.compat-check-work` que deje
o elige otra ubicación con `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->