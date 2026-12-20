# Comprobaciones previas de modelos

Dos comprobaciones sencillas que ayudan a un colaborador a demostrar, con pruebas fechadas, que se puede usar un
modelo en una lección. Ejecuta una antes de que se integre o publique un ejemplo
que dependa de un modelo y conserva el resultado junto con la solicitud de incorporación de cambios.

| Herramienta | Pregunta a la que responde | Archivo |
|---|---|---|
| Comprobación previa del ciclo de vida | ¿Se sigue ofreciendo este modelo en la nube, con esta versión, región y tipo de implementación exactos, seis meses naturales después de la fecha de revisión? | `lifecycle_preflight.py` |
| Comprobación previa de Foundry Local | ¿Se puede usar este alias de Foundry Local en una lección en una máquina con el SDK fijado? | `foundry_local_preflight.py` |

Ambas herramientas usan solo la biblioteca estándar de Python. Cada una es un conjunto de
funciones que reciben una fecha de referencia y datos, y devuelven una decisión con
los motivos, además de una interfaz de línea de comandos sencilla. La comprobación previa del ciclo de vida lee dos archivos JSON
que se le proporcionan y no realiza ninguna llamada de red. La comprobación previa de Foundry Local lee
archivos de catálogo guardados; solo la `--live` sonda opcional usa el SDK instalado.
Ninguna de las dos herramientas descarga un modelo ni inicia el servicio de Foundry Local.

| Código de salida | Decisión | Significado |
|---|---|---|
| 0 | ACEPTADO | Todos los elementos superaron todas las reglas. |
| 1 | RECHAZADO | Al menos una regla rechazó un elemento. |
| 2 | NO EJECUTADO | No se demostró nada: no había datos, herramientas ni inicio de sesión. Esto no es un fallo ni una aprobación. Una línea de comandos que no se pueda analizar también termina con el código 2. |

Cada herramienta imprime su resultado JSON en stdout y un breve resumen en stderr. En
PowerShell, lee el código de salida desde `$LASTEXITCODE`. `--output PATH` también escribe
el JSON en un archivo UTF-8.

Un resultado aceptado es un registro fechado, no una garantía. Los proveedores pueden cambiar un
calendario, incluso con una retirada de emergencia. Vuelve a ejecutar la comprobación previa
antes de integrar los cambios y antes de publicar, y después cada mes, así como inmediatamente
tras recibir un aviso sobre el ciclo de vida. Deliberadamente, no hay una lista de modelos «seguros»: las
pruebas son la decisión. Las comprobaciones previas no verifican permisos, cuotas,
conexiones ni la compatibilidad con herramientas de una implementación en la nube.

## Ejecutar las pruebas

Desde la raíz del repositorio:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Las pruebas no necesitan red, una suscripción de Azure ni Foundry Local. Usan
los archivos de `fixtures/` y objetos de prueba, y fallan si una comprobación previa abre una
conexión de red. Se ejecutan correctamente en Python 3.10, 3.11, 3.12, 3.13, 3.14 y 3.15.2
(se ejecutan solo en Windows, el 2026-12-12). Algunas pruebas escriben carpetas temporales `scratch-*`
junto a los archivos de prueba y las eliminan; borra las que queden tras una ejecución
interrumpida.

## Comprobación previa del ciclo de vida

### Qué decide

Para cada ejemplo publicado, la comprobación previa toma la tupla de modelo, versión exacta,
ubicación, tipo de implementación y política de actualización, y la contrasta con un registro del ciclo de vida.
Las dependencias ocultas (un evaluador, un modelo de herramienta, una definición de agente o un
enrutador) están sujetas a las mismas reglas, y una dependencia que no las cumpla hace que se rechace el ejemplo. Un
nombre de implementación o una variable de entorno no identifica un modelo: anota
a qué corresponde.

El límite es la fecha de referencia más seis meses naturales, ajustada al último día
del mes: el 2026-12-11 da el 2027-06-11 y el 2026-08-31 da el 2027-02-28. Un
ejemplo se acepta solo si tanto la desaprobación como la retirada son
posteriores estrictamente al límite. Un hito que coincida con el límite se rechaza. Tras la
retirada, las solicitudes al modelo devuelven `410 Gone`.

La herramienta aplica un criterio de fallo seguro. El rechazo puede ser de uno de dos tipos:

| Tipo | Cuándo | Qué puede hacer el colaborador |
|---|---|---|
| excluido | Las pruebas indican que el modelo no es adecuado: una etapa preliminar, heredada, en proceso de desaprobación, desaprobada o retirada; un hito dentro del plazo; o una política de actualización o implementación que puede cambiar a otra versión. | Elige otro modelo. |
| sin verificar | Las pruebas faltan, están desactualizadas, se contradicen o corresponden a otra región, tipo de implementación o versión; o una fecha es solo un límite inferior que no es posterior al límite. | Corrige las pruebas o ofrece únicamente el ejercicio local. |

### Límites inferiores y etapas

Un registro puede indicar que una fecha es un límite inferior, es decir, «no anterior a». Un límite
inferior posterior al límite se acepta; uno que coincida con él o sea anterior queda sin verificar, porque
no se sabe si la fecha real es posterior. Solo se admiten límites inferiores cuando el
registro indica que `cloud` es `public` y que `fine_tuned` es `false`. Que un
editor siga un ciclo de vida excepcional es decisión del revisor, no de la
herramienta.

No deduzcas un límite inferior únicamente a partir de cálculos basados en la política. La fecha de
retirada publicada para la `gpt-5.2` versión `2025-12-11` es el 2027-06-08, tres días antes de
la fecha de la versión más 18 meses (2027-06-11), por lo que una fecha calculada a partir de la
política puede ser posterior a la fecha real. Registra un límite inferior solo cuando un
documento lo garantice e indica ese documento en las pruebas.

Solo `GenerallyAvailable` (o `GA`) se acepta. La API Models también puede informar
`Stable`, que la comprobación previa considera sin verificar: confirma la etapa en el
calendario de retiradas y registra `GenerallyAvailable` junto con las pruebas.

### Entradas

Dos archivos JSON. Los archivos de ejemplo en `fixtures/lifecycle/` muestran todos los campos.

El inventario es un objeto con una `samples` lista (también se acepta una lista simple), una
entrada por cada ejemplo publicado:

| Campo | Significado |
|---|---|
| `sample_path` | El archivo del cuaderno, script o lección que usa el modelo. |
| `publisher` | Opcional. El editor del modelo. |
| `model` | El nombre del modelo tal como lo publica el proveedor. |
| `version` | La versión exacta revisada. `latest`, `default`, `auto` y se rechaza un valor vacío. |
| `location` | La región de Azure de la implementación. |
| `deployment_type` | El SKU de la implementación; por ejemplo, `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` también se acepta). Se rechaza una política que pueda cambiar la implementación a otra versión. |
| `resolved_version` | Opcional. La versión que ofrece la implementación actualmente. Se rechaza un valor distinto de `version` porque indicaría que el alias ha cambiado. |
| `dependencies` | Opcional. Dependencias ocultas, cada una con un `role` y los mismos campos de tupla; por ejemplo, un modelo evaluador. |

Los datos del ciclo de vida son un objeto con una `records` lista (también se acepta una lista simple)
y `authenticated`:

| Campo | Significado |
|---|---|
| `model`, `version`, `location`, `deployment_type` | La tupla que describe el registro. Un registro de otra región o tipo de implementación no sirve como prueba para este caso. |
| `cloud`, `fine_tuned` | Se necesitan ambos para permitir un límite inferior: `public` y `false`. |
| `stage` | `GenerallyAvailable` o `GA` se acepta. `Preview` y `Legacy` se excluyen, al igual que `Deprecating`, `Deprecated` y `Retired`. |
| `deprecation_date`, `retirement_date` | Una fecha como `2027-06-08` o una fecha y hora. Un valor ausente o no válido queda sin verificar. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` cuando la fecha es solo un límite inferior. |
| `deprecation_evidence`, `retirement_evidence` | Texto que indica de dónde procede cada fecha. Es obligatorio. |
| `sources` | Al menos una fuente: un enlace a la documentación o el comando ejecutado. |
| `checked_utc` | La fecha UTC en que se leyeron los datos. Una comprobación de más de un mes natural anterior a la fecha de referencia está desactualizada. |
| `authenticated` | Declarado por el usuario: la comprobación previa no puede verificarlo. `false` indica que los datos se exportaron sin iniciar sesión; no constituyen pruebas y la ejecución queda como NO EJECUTADA. |

### Ejecutarla

Pasa `--reference-date` para que el resultado sea igual todos los días; omítelo
para usar la fecha UTC de hoy.

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  ACCEPTED  example-samples/eligible/chat-basic.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
  ACCEPTED  example-samples/eligible/chat-with-grader.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
Decision: ACCEPTED (2 accepted, 0 rejected)
```

El inventario de regresión contiene `gpt-5.2` versión `2025-12-11`, `gpt-4o-mini`
versión `2024-07-18` y un modelo Mistral cuya desaprobación solo aparece en una nota al pie del
calendario. Los tres se rechazan en esa fecha:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_regression.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-5.2-retires-inside-window.ipynb  gpt-5.2 2025-12-11
      - deprecation_not_after_cutoff (unverified): the deprecation lower bound 2026-12-11 is on or before the cutoff 2027-06-11, so the real date is not shown to be later
      - retirement_not_after_cutoff (excluded): the retirement on 2027-06-08 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-4o-mini-already-deprecated.ipynb  gpt-4o-mini 2024-07-18
      - stage_not_ga (excluded): stage 'Deprecating' is no longer generally available
      - unknown_deprecation_date (unverified): the deprecation date is missing or is not a valid date
      - retirement_not_after_cutoff (excluded): the retirement on 2027-04-14 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/mistral-document-ai-2512-footnote.ipynb  mistral-document-ai-2512 1
      - deprecation_not_after_cutoff (excluded): the deprecation on 2026-12-15 is on or before the cutoff 2027-06-11
      - retirement_not_after_cutoff (excluded): the retirement on 2027-02-15 is on or before the cutoff 2027-06-11
Decision: REJECTED (0 accepted, 3 rejected)
```

Los datos exportados sin iniciar sesión no constituyen pruebas. La ejecución queda como NO
EJECUTADA y no realiza ninguna llamada de red:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Para revisar tus propios ejemplos, apunta el mismo comando a tus propios archivos:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Un inventario vacío, un archivo ausente o ilegible y un archivo del ciclo de vida sin
registros también quedan como NO EJECUTADOS, porque no se comprobó nada.

### Leer el resultado

Cada ejemplo obtiene un registro de revisión en la `review_records` lista JSON. Pega
el registro en la solicitud de incorporación de cambios.

| Campo del registro de revisión | Clave JSON |
|---|---|
| Ruta del ejemplo | `sample_path` |
| Modelo y versión | `model`, `version` y `resolved_version` |
| Ubicación | `location` y `deployment_type` |
| Etapa | `stage` |
| Pruebas de ambos hitos | `deprecation.evidence` y `retirement.evidence`, cada uno con su `date` y `basis` (`exact` o `lower_bound`) |
| Fuentes | `sources` |
| Fecha de comprobación UTC | `checked_utc` |
| Revisor | `reviewer` |
| Límite | `cutoff` |
| Decisión | `decision`, `rejection_kind` y `reasons` |
| Próxima revisión | `next_review`: un mes después de la fecha de referencia, o antes si un hito está a punto de entrar en el plazo. Solo los ejemplos aceptados tienen una. |

La clave de nivel superior `network_calls` siempre es `0`. Es una constante, no una
medición: las pruebas de protección verifican que ninguna de las dos herramientas importe un módulo de red
y que ninguna ejecución abra un socket.

### Recopilar datos de solo lectura

Usa fuentes de solo lectura e indícalas en `sources`:

- El calendario de retiradas de modelos y la política de retirada en Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  y
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- La lista regional de modelos (Models - List, API 2024-10-01), que informa de
  `lifecycleStatus` y `deprecation.inference`, la fecha de retirada:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  La consulta de Azure CLI `az cognitiveservices model list --location <region>`
  lee los metadatos de los modelos regionales. No se ha verificado el formato de su salida para esta
  herramienta, así que copia los valores a mano en el JSON e indica el comando como
  fuente.

Según la referencia de permisos de Learn, para enumerar modelos se necesita
`Microsoft.CognitiveServices/locations/models/read` y para enumerar implementaciones,
se necesita `Microsoft.CognitiveServices/accounts/deployments/read`. El rol integrado
Lector tiene `*/read` en el plano de control, por lo que cubre ambas operaciones. Esto se basa
en la documentación; no se ejecutó contra ninguna suscripción.

Nunca incluyas claves, tokens, identificadores de inquilino o suscripción ni puntos de conexión en estos archivos.
Las pruebas buscan GUID, rutas de recursos de Azure y nombres de host de
puntos de conexión, tokens de portador, cadenas parecidas a claves y rutas de perfiles de usuario en los archivos de esta carpeta,
pero no pueden analizar tus propios archivos.

### Validar una implementación compartida (instructores)

Una implementación compartida es aquella a la que una clase accede mediante una conexión de proyecto o
una puerta de enlace. Estos pasos solo leen metadatos:

1. Lee el nombre, la versión y el editor del modelo de la implementación (`properties.model`),
   su SKU (`sku.name`) y su opción de actualización (`properties.versionUpgradeOption`).
   La referencia de Deployments - List (API 2024-10-01) los describe:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   El comando de Azure CLI para enumerar las implementaciones no se verificó aquí.
2. Escribe una entrada de inventario. `deployment_type` es el nombre del SKU. Pon la
   versión que revisaste en `version` y la versión que sirve ahora la implementación
   en `resolved_version`; se rechaza una discrepancia. La directiva de actualización debe ser
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` y
   `OnceCurrentVersionExpired` puede mover la implementación a otra versión, y
   una implementación sin una versión explícita obtiene un valor predeterminado que puede cambiar.
3. Enumera las dependencias ocultas (evaluadores, modelos de herramientas, definiciones de agentes,
   enrutadores) como `dependencies`.
4. Cuando una conexión de proyecto o una puerta de enlace está delante del modelo, comprueba
   ambos extremos y la versión real del backend. Que una conexión funcione no significa que el modelo esté
   aprobado.
5. Vuelve a ejecutar la comprobación previa después de cualquier cambio de versión, región o SKU, tras un
   aviso del proveedor y cada mes.

## Comprobación previa de Foundry Local

### Qué comprueba

Las comprobaciones se ejecutan en este orden. Python y el SDK proceden del entorno; las
comprobaciones del catálogo, de dos archivos de catálogo guardados; y la prueba, de una ejecución en vivo:

1. Python es de la versión 3.11 a la 3.14, el intervalo del SDK fijado.
2. El `foundry-local-sdk` instalado es exactamente la versión fijada.
3. El alias está en el catálogo. No se sustituye por ningún otro modelo.
4. El alias y su variante de CPU proceden de la fuente `Public` con una licencia
   `apache-2.0` o `MIT` ; la variante de CPU indica un tamaño de descarga. El
   tamaño se informa para que el estudiante pueda verlo antes de cualquier descarga.
5. Una lección con agente requiere que la marca de llamada a herramientas del catálogo sea verdadera. Una marca falsa
   y una marca que el catálogo no informa impiden la elegibilidad.
6. La prueba se supera. La admisión de un modelo depende de lo que hace, no de una marca: un modelo
   puede indicar que la marca es verdadera y aun así fallar en el ciclo de ida y vuelta con la herramienta. Una lección de chat
   requiere una respuesta breve y una lección con agente requiere un ciclo de ida y vuelta con la herramienta.

Sin `--live` no hay prueba, así que el mejor resultado es NOT EXECUTED
(`probe_not_run`, o `sdk_not_installed` cuando falta el SDK). Solo una prueba
aprobada da como resultado ACCEPTED. Un rechazo siempre prevalece sobre un motivo NOT EXECUTED, y ambos
se enumeran.

Aquí, la ausencia de un alias se considera un rechazo. En una lección, resuelve el alias en el código en
tiempo de ejecución y omite la ejecución con un mensaje claro; nunca lo sustituyas por otro modelo.

### Guarda el catálogo

La herramienta lee el catálogo de dos archivos guardados desde Foundry Local CLI:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

La primera ejecución de ese CLI inicia el servicio Foundry Local y puede descargar
proveedores de ejecución. La comprobación previa nunca ejecuta el CLI. Windows PowerShell 5.1
escribe en UTF-16 cuando se redirige con `>`; la herramienta solo lee UTF-8 e informa
`catalog_unreadable` en lugar de hacer suposiciones.

### Ejecútala

Una lección con agente con un alias cuya marca de catálogo es falsa:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen3-embedding-0.6b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen3-embedding-0.6b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen3-embedding-0.6b-generic-cpu:1, download 495 MB, licence apache-2.0, tool flag False
  - tool_flag_false: the catalog says this alias does not support tool calling
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: REJECTED
```

La fecha de comprobación es la fecha de hoy en UTC. Esta máquina no tiene Foundry Local, así que
el rechazo se enumera junto al motivo NOT EXECUTED. Un alias que supera
todas las comprobaciones del catálogo en una máquina sin Foundry Local obtiene NOT EXECUTED, lo cual
nunca es un fallo ni una descarga:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python y el SDK

| Python | SDK instalado | Resultado |
|---|---|---|
| De 3.11 a 3.14 | `foundry-local-sdk` 2.4.1 | Continúa con las comprobaciones del catálogo. |
| De 3.11 a 3.14 | Cualquier otra versión | REJECTED, `sdk_outside_pin`. |
| De 3.11 a 3.14 | Ninguno | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 o posterior, o anterior a 3.11 | Cualquiera | REJECTED, `python_version_unsupported`. |

Fija el SDK en los requisitos de una lección así:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Los paquetes wheel 2.4.1 y 2.5.0 declaran `Requires-Python: <3.15,>=3.11`. Sin el marcador
pip en Python 3.15 resuelve silenciosamente a la antigua línea 1.2.x (Se vio
1.2.4) en lugar de que se produjera un error. Con él, pip produce un error explícito. Nunca ejecutes
`pip install foundry-local`: ese nombre es un marcador de posición de un tercero sin relación.
Instala desde el origen de paquetes aprobado por tu organización. La comprobación previa es
más estricta que la especificación de versiones de pip `==`: una versión preliminar, posterior o local como
`2.4.1+cpu` se rechaza. `sdk_outside_pin`.

Las pruebas de humo registradas cuando se eligió la versión fijada mostraron que el flujo de la herramienta meteorológica oficial
respondía correctamente con `qwen2.5-0.5b` en SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
y 2.4.1, y que SDK 2.5.0 la rechazaba. Ejecuta la prueba en vivo antes de cambiar la
versión fijada.

### Prueba en vivo

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Con `--live` y sin archivos de catálogo, las listas de alias y variantes proceden del
SDK instalado. Si están los dos archivos de catálogo, estos proporcionan el catálogo y el SDK
solo se usa para la prueba. `--cache-dir` dirige el SDK a una caché de modelos.

- La variante ya debe estar en la caché local. Una variante que no esté en caché se
  omite ((NOT EXECUTED) `probe_skipped`) y nunca se descarga.
- Una lección de chat se supera con una respuesta de entre 1 y 40 palabras.
- Una lección con agente supera un ciclo de ida y vuelta con una herramienta de solo lectura:
  `lookup_course_topic`el modelo debe llamar a la herramienta, usar el nombre correcto y
  argumentos válidos; la búsqueda debe encontrar el tema y la respuesta final debe
  usar el resultado.
- El texto del error de la prueba se trunca a 500 caracteres. Puede contener rutas locales, así que
  léelo antes de compartirlo.
- La comprobación previa nunca llama a las funciones del SDK que descargan un modelo o
  proveedores de ejecución, registran un modelo o inician un servicio web. Una prueba falla si
  alguno de esos nombres aparece en el código.
- La ruta en vivo no se ha ejecutado con un SDK real. Consulta el final de este archivo.

### Ciclo de vida de los modelos locales

No se encontró ninguna política de ciclo de vida o retiro de Foundry Local. Registra «no se encontró
ningún aviso», junto con la fecha y las fuentes que consultaste, en la solicitud de incorporación de cambios, y
vuelve a comprobarlo antes de la publicación y cada mes. La comprobación previa no puede hacerlo
por ti. Solo puede detectar que un alias ya no aparece en el catálogo (`alias_missing`).

Un `phi-3` alias añade la advertencia `older_family`: en los ejemplos nuevos,
prefiere una familia más reciente. Es una preferencia de actualidad, no un aviso de retiro, y una advertencia
nunca cambia la decisión.

## Reglas y sus pruebas

Cada regla, motivo NOT EXECUTED y advertencia tiene una prueba llamada `test_` y su
código. Una prueba de protección en `tests/test_guards.py` falla cuando estas tablas y el
código no coinciden.

### Reglas del ciclo de vida

| Regla | Tipo | Qué significa | Prueba |
|---|---|---|---|
| `inventory_incomplete` | sin verificar | Falta la ruta de ejemplo, el modelo, la ubicación o el tipo de implementación. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | sin verificar | La versión está vacía, es latest, default o auto, no es exactamente la versión revisada. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | excluido | La versión resuelta de la implementación es distinta de la versión revisada. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | excluido | La directiva de actualización puede mover la implementación a otra versión. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | sin verificar | No se registra ninguna directiva de actualización. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | sin verificar | No hay ningún registro de ciclo de vida para el modelo y la versión. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | sin verificar | Los registros corresponden a otra ubicación, por lo que no hay evidencia para esta. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | sin verificar | Los registros corresponden a otro tipo de implementación, por lo que no hay evidencia para esta. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | sin verificar | Dos registros de la misma tupla no coinciden en la etapa o las fechas. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | excluido | La etapa es preliminar. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | excluido | La etapa es heredada. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | excluido | La etapa está en proceso de obsolescencia, obsoleta o retirada. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | sin verificar | La etapa no está disponible de forma general y no es una de las que reconoce la comprobación previa (por ejemplo, Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | sin verificar | Falta la fecha de obsolescencia o no es una fecha. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | sin verificar | Falta la fecha de retiro o no es una fecha. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | excluido | La fecha de obsolescencia es igual o anterior a la fecha límite (sin verificar cuando la fecha es un límite inferior). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | excluido | La fecha de retiro es igual o anterior a la fecha límite (sin verificar cuando la fecha es un límite inferior). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | sin verificar | Un límite inferior solo es válido para la nube pública y para un modelo que no está ajustado. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | sin verificar | No hay texto de evidencia que indique de dónde procede la fecha de un hito. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | sin verificar | El registro no indica ninguna fuente. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | sin verificar | Falta la fecha de comprobación UTC, no es una fecha o es posterior a la fecha de referencia. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | sin verificar | La comprobación tiene más de un mes calendario de antigüedad respecto a la fecha de referencia. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | excluido, o sin verificar cuando la dependencia | Una dependencia oculta (evaluador, modelo de herramienta, definición de agente, enrutador) no superó las mismas reglas. | `LifecycleRuleTests.test_ineligible_dependency` |

### Ciclo de vida: NOT EXECUTED

| Motivo | Tipo | Qué significa | Prueba |
|---|---|---|---|
| `no_inventory` | no ejecutado | El inventario no enumera ningún ejemplo publicado, así que no se comprobó nada. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | no ejecutado | No hay registros del ciclo de vida, así que no se puede aportar evidencia. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | no ejecutado | Los datos del ciclo de vida se exportaron sin iniciar sesión; no constituyen evidencia. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | no ejecutado | Falta un archivo de datos, no es JSON UTF-8 o tiene una estructura incorrecta. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Reglas de Foundry Local

| Regla | Tipo | Qué significa | Prueba |
|---|---|---|---|
| `python_version_unsupported` | rechazado | Python está fuera del intervalo de 3.11 a 3.14, correspondiente al SDK fijado. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | rechazado | foundry-local-sdk instalado no es exactamente la versión fijada. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | rechazado | El alias no está en el catálogo. No se sustituye por ningún otro modelo. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | rechazado | El registro del alias o su variante de CPU no procede de la fuente Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | rechazado | Falta la licencia o no es apache-2.0 ni MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | rechazado | El alias no tiene una variante de CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | rechazado | La variante de CPU no indica un tamaño de descarga. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | rechazado | Una lección de agente requiere llamadas a herramientas y el indicador del catálogo es false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | rechazado | Una lección de agente requiere llamadas a herramientas y el catálogo no tiene ningún indicador. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | rechazado | Se ejecutó el sondeo y el modelo no lo superó, sea cual sea el valor del indicador. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: NO EJECUTADO

| Motivo | Tipo | Qué significa | Prueba |
|---|---|---|---|
| `sdk_not_installed` | no ejecutado | foundry-local-sdk no está instalado, así que Foundry Local no está disponible aquí. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | no ejecutado | No se proporcionaron datos del catálogo. Pasa ambos archivos del catálogo o usa --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | no ejecutado | Falta un archivo del catálogo, no es JSON UTF-8 o tiene una estructura incorrecta. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | no ejecutado | No se solicitó ningún sondeo en vivo. Pasa --live con la variante en caché. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | no ejecutado | La variante no está en la caché de modelos local; esta comprobación previa nunca descarga nada. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | no ejecutado | No se pudo abrir el entorno de ejecución en vivo. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: advertencias

| Advertencia | Tipo | Qué significa | Prueba |
|---|---|---|---|
| `older_family` | advertencia | La familia phi-3 es antigua; los nuevos ejemplos deberían preferir una familia más reciente. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | advertencia | El sondeo terminó, pero se produjo un error al cerrar el SDK. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Otros casos y sus pruebas

| Caso | Prueba |
|---|---|
| Se acepta una tupla elegible con evidencia y ambos hitos posteriores | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Se rechaza un hito situado en la fecha límite | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Se acepta un límite inferior un día después de la fecha límite | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| La muestra se rechaza si cualquiera de los hitos cae dentro del intervalo | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| La fecha límite se ajusta al final del mes | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` versión 2025-12-11 con retirada el 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` versión 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Una obsolescencia que solo aparece en una nota al pie | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Cada caso de rechazo activa su propia regla | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Se rechaza la muestra si el evaluador ya está obsoleto | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Una exportación sin autenticar: NO EJECUTADO | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Cada resultado del ciclo de vida informa de cero llamadas de red | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Una lección de chat se acepta solo después de superar un sondeo | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Una lección de agente se acepta solo después de completar un intercambio de herramientas satisfactorio | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Una máquina sin Foundry Local muestra NO EJECUTADO y no se abre nada | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Una ejecución en vivo no altera una variante que no está en caché | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Datos de prueba

Todos los datos de prueba son JSON sin conexión, con un `description`. Ninguno contiene un inquilino,
una suscripción, un nombre de implementación, una clave ni un punto de conexión.

| Dato de prueba | Contenido |
|---|---|
| `lifecycle/records.json` | Registros del ciclo de vida. Los `gpt-5.2`, `gpt-4o-mini` y `mistral-document-ai-2512` registros contienen valores leídos de la lista regional de modelos y del calendario de retirada el 2026-12-11 (la `gpt-5.2` obsolescencia es un límite inferior). Cada `example-*` registro es SINTÉTICO. |
| `lifecycle/records_unauthenticated.json` | Una exportación intentada sin iniciar sesión. |
| `lifecycle/inventory_eligible.json` | Muestras SINTÉTICAS que se aceptan el 2026-12-11. |
| `lifecycle/inventory_regression.json` | Las tres muestras de regresión, todas rechazadas el 2026-12-11. |
| `lifecycle/inventory_rejections.json` | Muestras SINTÉTICAS que activan cada una una regla. |
| `lifecycle/inventory_empty.json` | No hay muestras: NO EJECUTADO. |
| `foundry_local/aliases.json` | La estructura de `foundry model list -o json`: nueve registros copiados de una exportación real y tres SINTÉTICOS `example-*` registros para las reglas de origen, licencia y tamaño. |
| `foundry_local/variants.json` | La estructura de `foundry model list --variants -o json`, con la misma división entre datos reales y SINTÉTICOS. |
| `foundry_local/environments.json` | Combinaciones con nombre de Python y SDK, incluidas Python 3.15 y las versiones 2.5.0 y 1.2.4 de los SDK. Son descripciones, no intérpretes reales. |
| `foundry_local/probe_results.json` | Resultados del sondeo usados como dobles de prueba. Los dos fallos se registraron con el SDK 2.5.0; las formas de aprobado y no almacenado en caché se construyeron. |

Las rutas de los inventarios son marcadores de posición, no archivos de este repositorio.
Las fechas de los registros reales se consultaron el 2026-12-11 y quedarán desactualizadas: actualízalas
a partir de las fuentes antes de basarte en ellas para tomar una nueva decisión.

## Qué no se verificó

- El sondeo en vivo de Foundry Local no se ha ejecutado con un SDK real. Las pruebas
  lo ejercitan únicamente mediante un SDK simulado (`tests/_fake_sdk.py`).
- No se ha verificado si inicializar el SDK o enumerar su catálogo genera
  solicitudes de red. Considera que `--live` podría usar la red.
- No se ha verificado cómo se asigna el catálogo del SDK a la `Public` fuente. En una
  ejecución registrada, el SDK enumeró 52 alias y la CLI enumeró 53, sin que apareciera
  `deepseek-r1-1.5b`. Un catálogo en vivo informa de ese alias como `alias_missing` y una
  exportación de la CLI como `no_cpu_variant`. Ambos lo rechazan.
- No se han verificado las formas de salida de `az cognitiveservices model list` ni las de un comando que
  enumera las implementaciones.
- Los fallos registrados usan el SDK 2.5.0, no la versión fijada 2.4.1. El
  `lookup_course_topic` sondeo no se ha ejecutado con la versión 2.4.1.
- Se presupone una variante de CPU por alias: la primera de la lista.
- Una fecha y hora sin desplazamiento se interpreta como UTC.
- Las pruebas de protección son señales de alerta, no demostraciones. Revisan importaciones y nombres, y
  no pueden demostrar que ninguna ruta de código llegue a la red.
- Las pruebas solo se ejecutaron en Windows, con Python de la versión 3.10 a la 3.15.2. El caso de Python 3.15
  de la comprobación previa de Foundry Local se verifica con un entorno descrito,
  no con un SDK en un intérprete real de la versión 3.15, porque el SDK fijado no
  es compatible con la versión 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->