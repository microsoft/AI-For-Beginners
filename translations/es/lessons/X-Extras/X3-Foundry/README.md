# Usar Microsoft Foundry en la nube (Extra opcional)

> **Validado en directo con un proyecto de Foundry con una implementación GlobalStandard gpt-5.4-mini, 2026-12-11**, y solo con una implementación nativa. **No validado en directo:** conexiones de proyecto, otros modelos, Foundry User como único rol, límites HTTP 429, argumentos de herramientas mal formados y cualquier sistema que no sea Windows con Python 3.13 (consulta [Qué probamos y qué no](#what-we-tested-and-what-we-did-not)).
>
> **Este extra requiere una suscripción a Azure y puede tener un costo** (consulta [Costo](#cost)). Si no tienes una suscripción, empieza con [Foundry Local](../X2-FoundryLocal/README.md), que ejecuta un modelo en tu propio equipo sin necesidad de una cuenta.

Te damos la bienvenida! En la mayor parte del curso, el código se ejecuta en tu propio equipo. Este extra opcional muestra qué cambia cuando el modelo se ejecuta en la **nube**, dentro de un **proyecto de Microsoft Foundry** que tú o tu instructor poseen. Enviarás una primera solicitud, aprenderás cómo acceden los modelos a un proyecto, crearás y llamarás a un pequeño **agente de indicaciones**, y luego ejecutarás las mismas 20 preguntas de etiquetado por dos rutas de **Microsoft Agent Framework**, para que puedas compararlas con una rúbrica fija.

Ninguna de las demás lecciones depende de esta, así que puedes omitirla ahora y volver cuando quieras.

| Parte | Archivo | Qué harás |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Averigua qué modelo hay detrás del nombre de tu implementación y luego envía una breve indicación ficticia |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Aprende las dos formas en que un modelo accede a un proyecto y enumera lo que tiene tu proyecto (de solo lectura) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Crea un agente de indicaciones con versiones y un nombre desechable, llámalo y elimínalo |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Ejecuta las mismas preguntas y la misma rúbrica por dos rutas de Agent Framework y compáralas |
| 5 (opcional) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Haz las mismas preguntas con y sin una pequeña **capacidad del agente**, de solo texto y comprueba cuándo la carga el modelo |

## Qué aprenderás

* Qué son un proyecto de Foundry, un punto de conexión de proyecto y una implementación de modelo
* Cómo iniciar sesión con Microsoft Entra ID en lugar de una clave de API y qué rol necesitas
* Cómo enviar una solicitud a la API Responses con Azure AI Projects SDK y cómo comprobar qué modelo hay realmente detrás del nombre de una implementación
* La diferencia entre una implementación nativa y una conexión de proyecto a un modelo en otro recurso
* Cómo crear, llamar y eliminar un agente de indicaciones con versiones
* En qué se diferencia un agente propiedad de la aplicación de uno administrado por el servicio, usando la misma tarea y la misma rúbrica
* Cómo puntuar respuestas con una rúbrica fija, indicar el denominador y revisar un error manualmente
* Qué es una capacidad de agente, cómo llega paso a paso a un modelo y cómo revisar una capacidad antes de confiar en ella (parte opcional 5)
* Cuánto pueden costar una primera solicitud, una ejecución de agente y una lección completa antes de ejecutarlas

## ¿Qué es Microsoft Foundry?

**Microsoft Foundry** es la plataforma en la nube de Microsoft para crear aplicaciones y agentes de IA. Organizas tu trabajo en un **proyecto**. Un proyecto contiene tus **implementaciones de modelos**, tus agentes y tus conexiones a otros recursos, y tiene una dirección web, el **punto de conexión del proyecto**. Tu código inicia sesión con **Microsoft Entra ID**, el servicio de inicio de sesión que protege tu cuenta de Azure, y el servicio determina qué puede hacer tu cuenta mediante un **rol**.

Algunas palabras que se usan en este extra:

| Término | Qué significa aquí |
|---|---|
| Proyecto de Foundry | un espacio de trabajo en tu suscripción de Azure que contiene tus implementaciones, agentes y conexiones |
| punto de conexión del proyecto | la dirección web de tu proyecto, con el formato `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. No es un secreto, pero no la publiques |
| implementación de modelo | una copia con nombre de un modelo que tu proyecto puede llamar. Quien la crea elige su nombre, así que el nombre de una implementación es un apodo, no una prueba de qué modelo es |
| API Responses | el formato de solicitud que los scripts usan para enviar una indicación y obtener una respuesta. En un punto de conexión de proyecto, es compatible con la API Responses de OpenAI |
| Microsoft Entra ID | el servicio de inicio de sesión de Microsoft. Inicias sesión una vez con `az login`, y los scripts reutilizan ese inicio de sesión. No se usa ninguna clave de API |
| rol | un conjunto de permisos en Azure. El rol con los privilegios mínimos para este extra es **Foundry User** (consulta [El rol que necesitas](#the-role-you-need-foundry-user)) |
| token | un pequeño fragmento de texto, más o menos una palabra corta o parte de una palabra. Los modelos leen y escriben tokens, y el servicio suele cobrar por token |
| agente de indicaciones | un modelo, instrucciones y herramientas opcionales que se guardan en tu proyecto con un nombre y un número de versión |
| herramienta | una función común que el modelo puede *pedir* a tu código que ejecute. Aquí es una búsqueda de solo lectura de una lección del curso |
| Microsoft Agent Framework | la biblioteca de código abierto de Microsoft para crear agentes en Python y .NET. Este extra usa su paquete de Python |

Foundry ha cambiado de nombre con el tiempo. En páginas y capturas de pantalla anteriores puede aparecer *Azure AI Foundry* o *Azure AI Studio*, y los roles también cambiaron de nombre. El portal de Foundry tiene un **conmutador New Foundry** . Asegúrate de que esté activado, porque los pasos siguientes se refieren al nuevo portal.

## ¿Foundry Local o un proyecto de Foundry alojado?

Ambas opciones usan la palabra *Foundry*, pero son cosas distintas. Foundry Local ejecuta un modelo en tu equipo. Un proyecto de Foundry alojado lo ejecuta en la nube.

| | Foundry Local ([el otro extra](../X2-FoundryLocal/README.md)) | Proyecto de Foundry alojado (este extra) |
|---|---|---|
| Dónde se ejecuta el modelo | en tu propio equipo | en la nube, en la región de Azure de tu implementación |
| Qué necesitas | ninguna cuenta, clave ni pago | una suscripción a Azure, un proyecto de Foundry, una implementación de modelo y un rol |
| Costo | ninguno por el servicio. Usa el procesador y el disco de tu equipo | normalmente se cobra por token, así que cada ejecución tiene un costo |
| Inicio de sesión | ninguno | Microsoft Entra ID (`az login`) |
| Qué modelo | el que elijas y descargues | el que está detrás del nombre de tu implementación. Un nombre no es una identidad, así que el script 01 lo consulta |
| Adónde va tu texto | las indicaciones y las respuestas se procesan en tu equipo | tus indicaciones se envían al servicio. Usa únicamente datos ficticios o para los que tengas consentimiento |
| Quién mantiene disponible el modelo | tú, como archivo en tu disco | el servicio y el propietario de la implementación. Los modelos se retiran según un calendario publicado |
| Qué puede salir mal | una descarga grande, un equipo lento | problemas de inicio de sesión o de rol, límites de cuota (HTTP 429), una implementación ausente o retirada, una factura inesperada |
| Adecuado para | aprender sin una cuenta | un proyecto de clase compartido, agentes que un servicio guarda por ti y practicar los hábitos que requieren los proyectos reales |

Si todo esto es nuevo para ti, haz primero el [extra de Foundry Local](../X2-FoundryLocal/README.md) . Es el primer paso: no requiere suscripción y enseña las ideas de puntuación que reutiliza este extra.

También se puede llamar directamente a un modelo alojado mediante la dirección del recurso de Azure que lo contiene, sin un proyecto. Esa opción no tiene agentes, evaluaciones ni herramientas de la plataforma Foundry, así que este extra no la usa y no la hemos probado.

## ¿Quién es responsable de qué?

El script 01 es el caso más sencillo: tu código envía una indicación directamente a una implementación de tu proyecto y no se guarda nada excepto la respuesta (consulta [Costo](#cost)). Los scripts 03 y 04 añaden *agentes*, y la palabra *agente* puede significar dos cosas distintas. Lee esta tabla antes de ejecutar el script 04:

| | Ruta 1: propiedad de la aplicación (`Agent` + `FoundryChatClient`) | Ruta 2: administrado por el servicio (`FoundryAgent`) |
|---|---|---|
| Qué es | un `Agent` objeto que existe en tu proceso de Python y llama a tu implementación | un cliente de un agente guardado en tu proyecto y asociado a un nombre y un número de versión |
| Quién es responsable de las instrucciones y la rúbrica | tu script | la versión guardada del agente (el script 04 crea uno desechable con el mismo texto) |
| Quién declara la herramienta | tu script | la versión guardada del agente |
| Quién ejecuta la función | tu script | tu script. El servicio nunca ejecuta `lookup_lesson`; le pide a tu código que la ejecute |
| Qué modelo | la implementación indicada en `FOUNDRY_MODEL_DEPLOYMENT` | el modelo (o la conexión) guardada en la versión del agente. Agent Framework no recibe una configuración de modelo para esta ruta |
| Qué se guarda en tu proyecto | respuestas, que se conservan durante 30 días de forma predeterminada | el agente y sus versiones, además de las respuestas |
| Qué debes limpiar | nada de lo que hayas creado manualmente | el agente desechable. Los scripts lo eliminan en un `finally` bloque |
| Por qué pagas | tokens del modelo | tokens del modelo (una ejecución de agente se cobra por las llamadas al modelo más las herramientas; este extra no usa herramientas del lado del servicio) |

* **Cada pregunta empieza desde cero** en ambas rutas. Dentro de una pregunta, la solicitud de seguimiento después de una llamada a una herramienta hace referencia a la respuesta anterior mediante su ID: ambas rutas envían `previous_response_id` para esa solicitud de seguimiento. Nuestra ejecución en directo confirmó que un servicio real acepta este seguimiento en el script 03 y en ambas rutas del script 04.
* Un `Agent` en tu proceso de Python **no es** un agente alojado en Foundry. Implementar un agente alojado y crear sistemas con varios agentes quedan fuera del alcance de este extra.
* Los scripts no usan la API Assistants anterior (hilos y ejecuciones) ni funciones solo de vista previa.

## Antes de empezar

En una clase, normalmente tu instructor prepara el proyecto, la implementación y el rol. Si trabajas por tu cuenta, la [guía de inicio rápido para configurar recursos de Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) de Microsoft explica cómo hacerlo.

| Qué necesitas | Detalles |
|---|---|
| Una suscripción a Azure | tuya, de tu escuela o de tu instructor. Este extra puede tener un costo, así que lee primero [Costo](#cost) primero |
| Un proyecto de Foundry | creado en el portal de Foundry en [ai.azure.com](https://ai.azure.com) con el conmutador **New Foundry** activado. Necesitas el punto de conexión de su proyecto |
| Una implementación de modelo en ese proyecto | una implementación cuyo modelo admita la API Responses y las llamadas a herramientas, en una región donde tengas cuota. Este extra no recomienda ningún modelo: pregunta a tu instructor qué implementación usar. Debe seguir disponible durante al menos seis meses después de tu clase, así que comprueba su fecha de retirada |
| Inicio de sesión de Microsoft Entra | la CLI de Azure, con la sesión iniciada mediante `az login` ([instálala](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Un rol | **Foundry User** en tu proyecto o en su recurso de Foundry (consulta a continuación) |
| Python | 3.11 a 3.14. Los scripts se detienen con un mensaje si la versión está fuera de este rango. Nuestra ejecución en directo usó Python 3.13.14 en Windows. Nuestras pruebas sin conexión se superan en Windows con Python 3.11, 3.12, 3.13 y 3.14 |
| Espacio en disco | unos 110 MB para los paquetes de Python |
| Tiempo | medido una vez en Windows, así que no es una promesa: el script 01 tardó unos 10 segundos y el script 03 unos 24 (crear el agente tardó unos 11 de esos segundos), el script 04 con `--limit 5` unos 36, y el script 04 completo unos 78. El inicio de sesión puede añadir aproximadamente un segundo mientras la biblioteca de inicio de sesión prueba otras fuentes de credenciales antes de usar tu `az login` sesión. La primera ejecución de cada script puede tardar más porque Python carga paquetes grandes (de 30 a 60 segundos en algunas de nuestras ejecuciones sin conexión en un equipo Windows ocupado) |

Si aún no has configurado Python para el curso, empieza con [Cómo ejecutar el código](../../0-course-setup/how-to-run.md).

### El rol que necesitas: Foundry User

**Foundry User** es el rol con los privilegios mínimos que Microsoft Learn recomienda para las personas que crean y prueban agentes y usan modelos implementados. Pide ese rol, no Owner ni Contributor. **No hemos verificado que Foundry User sea suficiente (SIN VERIFICAR):** la cuenta que usamos para nuestra ejecución en directo también tenía roles más amplios, así que la ejecución no demuestra lo que se puede hacer únicamente con Foundry User.

* **Nombre:** Foundry User se llamaba **Azure AI User** hasta que Microsoft cambió el nombre de los roles de Foundry. Los permisos no cambiaron. Es posible que páginas antiguas y algunos lugares del portal aún muestren el nombre anterior mientras se implementa el cambio.
* **Ámbito:** La página de roles de Microsoft indica que se asigne en el **recurso de Foundry**, y la descripción general del SDK indica que se haga en el **proyecto de Foundry**. Solicítalo para el proyecto y, si el inicio de sesión o las llamadas siguen fallando, solicítalo para el recurso. No hemos verificado qué ámbito basta para todas las llamadas de este complemento.
* **Lo que no puede hacer:** crear proyectos o cuentas, administrar implementaciones de modelos ni publicar agentes. Este complemento no necesita nada de eso.
* **Las consultas de solo lectura:** Los scripts 01 y 04 leen los detalles de tu implementación, y la parte 2 enumera las implementaciones y conexiones. Estas consultas funcionaron en nuestra ejecución en vivo, pero la cuenta tenía roles más amplios, así que no hemos verificado que Foundry User por sí solo permita leerlas. Si se deniega una consulta, el script indica que la identidad del modelo está `UNVERIFIED` y continúa con la implementación que nombraste. Nunca cambia a otra.
* **Quién lo concede:** el propietario del proyecto o del recurso. En el portal de Foundry, un propietario abre **Administrar**, luego **Detalles del proyecto**, luego **Usuarios**, luego **Agregar usuario**.
* **En los scripts:** Microsoft Learn recomienda usar el ID de definición de un rol en lugar de su nombre mientras se implementa el cambio de nombre. Este complemento no asigna roles en el código, así que no necesita ninguno de los dos.

Los scripts nunca usan una clave de API. Las claves omiten las comprobaciones de roles, así que solo usamos Microsoft Entra ID. La [página de roles](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) contiene los detalles.

### Región y cuota

Una implementación reside en una región de Azure y no todos los modelos están disponibles en todas las regiones. Cada implementación consume una **cuota**: un límite establecido por suscripción, región y modelo, y medido en tokens por minuto. Si muchos estudiantes comparten una implementación o ejecutas el script 04 varias veces seguidas, el servicio puede responder con **HTTP 429** (demasiadas solicitudes). Entonces, el script indica «Límite de velocidad o de cuota (HTTP 429)». Espera un minuto y vuelve a ejecutarlo, o pide más cuota a tu instructor. Para una ejecución más pequeña, usa `python 04_agent_framework.py --limit 5`. Consultar la cuota puede requerir otro rol, así que consúltalo con tu instructor.

Encontrarás más información en las páginas de Microsoft sobre [cuotas](https://learn.microsoft.com/azure/foundry/how-to/quota) y [disponibilidad por región](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Costo

> **Ejecutar estos scripts no es gratis.** Medimos una vez la cantidad de solicitudes y tokens en una ejecución en vivo, pero no indicamos precios ni podemos decirte cuánto costó en dinero. Usa esta sección para estimarlo antes de ejecutar nada.

* Los tipos de implementación estándar cobran **por token**: por los tokens de tu solicitud más los de la respuesta. Un tipo de implementación *aprovisionado* cobra por la capacidad reservada por hora, tanto si procesa solicitudes como si no. El script 01 muestra el tipo de tu implementación.
* La ejecución de un agente genera cargos por sus llamadas al modelo, además de cualquier herramienta que ejecute el servicio. Este complemento no usa ninguna herramienta del lado del servicio.
* No indicamos precios porque dependen del modelo, la región y el tipo de implementación. Usa la [guía para estimar los costos](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) con tu propia lista de precios.

| Script | Solicitudes que envía (como mínimo) | De ellas, llamadas al modelo (como mínimo) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| el listado de la parte 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (las 20 preguntas) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (las 20 preguntas) | 41 | 40 |

*Las solicitudes* incluyen las consultas de solo lectura y las llamadas para crear y eliminar un agente. *Las llamadas al modelo* son las solicitudes de Responses que usan tokens. Las cantidades son **mínimas**: suponen que el modelo llama a la herramienta una vez, para la pregunta sobre la herramienta, y nunca para una pregunta de etiquetado. Si la llama más veces, el script envía más solicitudes, hasta un límite fijo. En nuestra ejecución en vivo, el script 04 completo envió 49 solicitudes, 45 de ellas llamadas al modelo, porque en la Ruta 2 el modelo llamó a la herramienta en una pregunta de etiquetado. Para el script 05, el mínimo es una consulta de implementación más una llamada al modelo por pregunta en cada una de las dos ejecuciones. Cada vez que el modelo carga la habilidad o lee uno de sus archivos, la ejecución B envía una llamada adicional al modelo (hasta 3 más por pregunta)y cada una de esas llamadas repite el texto de la habilidad, por lo que aumentan los tokens de entrada. En nuestra única ejecución en vivo, `--limit 5` hizo 13 llamadas al modelo (5 en la ejecución A y 8 en la ejecución B)y la ejecución B leyó 6706 tokens de entrada, frente a 624 en la ejecución A.

Una ejecución completa del script 04 usa aproximadamente entre 10 000 y 15 000 tokens. Es una estimación aproximada basada en el tamaño de las solicitudes. En nuestra única ejecución en vivo se midieron unos 12 400 tokens entre ambas rutas. El script 04 muestra los totales reales al terminar.

* Los datos de costos pueden tardar entre 8 y 24 horas en aparecer en Azure. Un presupuesto en Azure Cost Management envía alertas, pero no detiene los gastos. Consulta [Administrar costos](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Elimina lo que ya no necesites (consulta [el paso 9](#step-9-clean-up)).

## Pasos

Ejecuta todos los comandos desde esta carpeta (`lessons/X-Extras/X3-Foundry`), en la misma ventana de terminal.

### Paso 1: Crea un entorno virtual e instala los paquetes

Un **entorno virtual** es una carpeta privada de paquetes de Python. Usar uno mantiene estos paquetes separados del `ai4beg` entorno.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS o Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` fija las versiones exactas que probamos. Hay versiones más recientes que no hemos probado. Si actualizas, ejecuta primero las pruebas sin conexión (consulta [Ejecutar las pruebas sin conexión](#run-the-offline-tests)).

### Paso 2: Inicia sesión

```text
az login
```

Se abrirá una ventana del navegador. Elige la cuenta que tenga el rol **Foundry User** Si perteneces a varios inquilinos (organizaciones), agrega `--tenant <your-tenant-id>` para elegir el correcto.

Los scripts usan `DefaultAzureCredential`, que busca una sesión iniciada en tu equipo, incluida la sesión de `az login` . Prueba varias fuentes en orden, y la primera es un conjunto de `AZURE_` variables de entorno. Si configuraste esas variables para otro trabajo, es posible que inicies sesión con esa identidad en su lugar. Si te sorprende un error de permisos, elimina esas variables de esta terminal y ejecuta `az account show` para ver qué cuenta `az login` se está usando.

### Paso 3: Configura dos variables de entorno

Una **variable de entorno** es un ajuste con nombre que la terminal transmite a los programas que inicias desde ella. Los scripts leen sus ajustes de estas dos variables:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS o Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Reemplaza cada marcador de posición, incluidos los signos angulares.

* **`FOUNDRY_PROJECT_ENDPOINT`:** Abre [ai.azure.com](https://ai.azure.com) con la opción **New Foundry** activada, selecciona tu proyecto y copia el punto de conexión del proyecto desde su página de bienvenida. Algunas páginas llaman a esa página *Inicio* o *Información general*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** El *nombre* de la implementación, no el nombre del modelo. Busca en **Crear**, y luego **Modelos** (en algunas páginas aparece **Crear**, y luego **Implementaciones**). Los nombres de los menús cambian de lugar, así que, si no lo encuentras, consúltalo con tu instructor.

Estos son los únicos dos ajustes que leen los scripts. La biblioteca de inicio de sesión también lee sus propias `AZURE_` variables (consulta el paso 2). Los scripts no leen ningún archivo `.env` y ninguno de los ajustes tiene un valor predeterminado. Es intencional: un script nunca puede usar un modelo que no hayas elegido. Si falta un ajuste, el script se detiene y te lo indica. No pongas claves en estas variables ni las confirmes en el repositorio. Debes volver a configurarlas en cada ventana de terminal nueva.

### Paso 4: Envía tu primera respuesta

```text
python 01_first_response.py
```

El script hace dos cosas:

1. Busca **los detalles de** tu implementación (en modo de solo lectura) e imprime lo que tu proyecto indica que hay detrás de ese nombre: el publicador, el modelo, su versión, el tipo de implementación y las capacidades. El nombre de una implementación es solo un apodo, así que lee este informe antes de confiar en una respuesta. El informe no muestra la nube, la región ni la directiva de actualización: comprueba esos datos en el portal y consulta la [fecha de retiro](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Envía una breve solicitud inventada: («Explica qué es un perceptrón en una sola oración».) con `responses.create`e imprime la respuesta, el nombre que el servicio indica en la `Model:` línea (en nuestra ejecución en vivo era el nombre de la implementación, así que lee el informe de implementación anterior para averiguar cuál es el modelo real), la latencia y la cantidad de tokens. La latencia incluye el primer inicio de sesión.

Costo: 2 solicitudes, 1 llamada al modelo. Si se deniega la consulta, el script indica que la identidad del modelo está **UNVERIFIED** y envía la solicitud a la implementación que nombraste. Nunca prueba otra implementación.

### Paso 5: Lee sobre las conexiones de modelos (opcional)

Abre [`02_model_connections.md`](02_model_connections.md). La parte A es una guía para un instructor que configura una conexión. La parte B es un ejercicio de solo lectura para estudiantes: copia un script corto en `list_models.py` y ejecútalo para enumerar las implementaciones y conexiones de tu proyecto (solo nombres, modelos y tipos, nunca direcciones ni claves).

```text
python list_models.py
```

Costo: 2 solicitudes, ninguna llamada al modelo.

### Paso 6: Crea, llama y elimina un agente de solicitudes

```text
python 03_prompt_agent.py
```

El script crea un agente de solicitudes con un nombre único y desechable (`ai4beg-disposable-` seguido de 12 caracteres aleatorios), vuelve a leer la versión almacenada para mostrar qué modelo (o conexión) usa, le plantea una pregunta de etiquetado y otra sobre una herramienta y, luego, elimina el agente dentro de un `finally` bloque, para que la limpieza se ejecute incluso si algo falla. Costo: 6 solicitudes, 3 llamadas al modelo. En nuestra ejecución en vivo, crear el agente tardó unos 11 segundos, así que no detengas el script mientras espera.

### Paso 7: Compara las dos rutas de Agent Framework

Primero prueba una ejecución pequeña y luego la completa:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` hace preguntas solo a las primeras N de las 20 preguntas. Ambas rutas reciben las mismas preguntas, instrucciones y evaluador, así que cualquier diferencia depende de quién controla el agente (consulta [¿Quién controla qué?](#who-owns-what)). La Ruta 2 crea un agente desechable, fijado por nombre y versión, y lo elimina al final. Si el modelo o la conexión que nombraste no están disponibles, o si ocurre cualquier otro error, el script se detiene y muestra un mensaje claro. No recurre a otro modelo.

El script también comprueba la ruta de la herramienta. La herramienta, `lookup_lesson`, solo acepta una cadena de entre 1 y 60 caracteres, y los argumentos que no cumplan ese límite nunca se pasan a la función.

### Paso 8: Ejecuta las mismas preguntas con y sin una habilidad de agente (opcional)

```text
python 05_agent_skill.py --limit 5
```

Una **habilidad de agente** es una carpeta con un archivo llamado `SKILL.md`: una breve descripción al principio e instrucciones debajo. El formato es una especificación abierta (la especificación Agent Skills, enlazada desde la página de Agent Framework en [Referencias](#references)), y Microsoft Agent Framework lee esas carpetas desde tu propio disco. La habilidad de esta carpeta es [`skills/support-triage/`](skills/support-triage/SKILL.md): texto sin formato con consejos para desempatar entre las cinco etiquetas. El script muestra cada paso:

1. **Descubrir.** Tu código lee la carpeta. Solo se indica al modelo el nombre y la descripción de la habilidad.
2. **Cargar.** Cuando una pregunta es pertinente, el modelo solicita la habilidad por su nombre (la `load_skill` herramienta). Tu código devuelve el texto de `SKILL.md`. Tu código ejecuta la herramienta, no el servicio.
3. **Leer más.** Es posible que el modelo solicite un archivo adicional de la carpeta (la `read_skill_resource` herramienta).

La ejecución A usa solo la rúbrica del curso. La ejecución B usa la misma rúbrica, las mismas preguntas y el mismo evaluador, además de la habilidad. El script muestra ambas puntuaciones con sus denominadores, cuántas preguntas hicieron que el modelo cargara la habilidad y cuántas solicitudes y tokens adicionales costó la habilidad. Es posible que el modelo nunca cargue la habilidad; el script lo indica si eso ocurre. **Una ejecución de 5 o 20 preguntas no basta para demostrar que una habilidad ayuda**, y una habilidad añade tokens y solicitudes.

**No se almacena nada en el proyecto.** La ruta 1 pertenece a la aplicación, por lo que la habilidad reside en el proceso de Python y el script no crea ningún agente, ninguna habilidad ni ningún otro objeto en el proyecto. No hay nada que eliminar. Este complemento no usa la función de habilidades del servicio de Foundry, que Microsoft Learn describe como una versión preliminar; la compatibilidad con habilidades que se usa aquí está en el paquete estable `agent-framework-core` que ya instalaste, así que `requirements.txt` no hizo ningún cambio.

El script ejecuta la revisión sin conexión que aparece a continuación en la carpeta antes de enviar cualquier solicitud, y se detiene si la habilidad no la supera.

#### Revisa una habilidad antes de usarla

Una habilidad es texto que seguirá un modelo, así que trátala como si fuera código que has descargado. Usa solo habilidades de fuentes confiables y lee todos los archivos. La documentación de Agent Framework da el mismo consejo. La lista de comprobación que `skill_review.py` se aplica automáticamente:

* El nombre de la carpeta coincide con el `name` en `SKILL.md` (letras minúsculas, dígitos y guiones simples, hasta 64 caracteres), y el `description` está presente y tiene como máximo 1024 caracteres.
* Solo aparecen los campos de la especificación Agent Skills. `allowed-tools`, que preaprueba herramientas, se rechaza.
* Solo se permiten los archivos `.md` y `.txt` , como máximo 10 archivos, de 8000 bytes cada uno y 20 000 bytes en total. Sin scripts, archivos ocultos, enlaces ni bytes inusuales.
* Sin direcciones web ni bloques de código. Una habilidad de solo texto no tiene ninguno de los dos.
* Sin frases que intenten imponerse a la aplicación, como «ignora las instrucciones anteriores» o «revela tus instrucciones».
* Existen todos los archivos que `SKILL.md` se mencionan.

Después, **lee** el texto: ¿dice únicamente lo que indica su descripción? ¿Pide al modelo que haga, oculte o envíe algo? Un script no puede juzgarlo. El script desactiva las solicitudes de confirmación para las dos herramientas de habilidades de solo lectura, lo cual solo es aceptable para una carpeta que haya superado esta revisión. Una habilidad con scripts requeriría que las solicitudes estuvieran activadas, y este complemento no incluye ninguno.

### Paso 9: Limpieza

* Los scripts 03 y 04 eliminan el agente que crean. El script 05 no crea nada en el proyecto. De todos modos, abre la lista de agentes de tu proyecto en el portal de Foundry, busca nombres que empiecen por `ai4beg-disposable-`y elimina los que queden. Si no encuentras la lista, pregunta a tu instructor.
* Microsoft Learn indica que, de forma predeterminada, los datos de respuesta se conservan durante 30 días, y los scripts no los eliminan. Puedes [eliminar una respuesta almacenada usando su ID](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Si creaste un grupo de recursos solo para esta lección, pide a su propietario que lo elimine, lo que eliminará todo lo que contiene. Hazlo solo si no hay nada más allí, porque al eliminar un grupo de recursos también se eliminan las implementaciones que contiene.
* Cierra la ventana del terminal para eliminar de ella las variables de entorno.

## Cómo leer los resultados

Los scripts 01, 03, 04 y 05 imprimen primero una línea de **validación en vivo** ; (indica qué se ejecutó y qué no se ejecutó en vivo). Después:

* **El informe de implementación** (del script 01 y el inicio del script 04) muestra el editor, el modelo, la versión, el tipo de implementación y las capacidades. Si indica **NO VERIFICADO**, la identidad del modelo no está confirmada: comprueba la implementación en el portal y anota lo que encuentres.
* **`Score: N of M correct; ...`** siempre muestra su denominador. A continuación aparece una **tabla de confusión** . Cada fila es la etiqueta esperada y cada columna, lo que dijo el modelo, así que un número fuera de la diagonal es un error.
* **`Review one error by hand`** indica la primera respuesta incorrecta, para que puedas leerla (consulta [el ejercicio de evaluación](#evaluation-exercise)).
* **`Usage`:** del script 03; *llamadas* cuenta las solicitudes al modelo. En el script 04, *preguntas* cuenta las ejecuciones del agente, incluida la pregunta sobre la herramienta, así que es una más que el número de preguntas etiquetadas. Los tokens abarcan todas las solicitudes, incluida la solicitud adicional después de una llamada a una herramienta.
* **`Tool check`** muestra los argumentos enviados por el modelo, el resultado y una última línea que indica `The answer contains the lesson path the tool returned: yes` o `no`. Un `no` puede significar que el modelo nunca llamó a la herramienta o que ignoró el resultado.
* **`Side by side`** (El script 04) pone las dos rutas una junto a la otra: la puntuación, las respuestas que no eran una etiqueta, la latencia media, los tokens y la línea de la herramienta.
* En la ruta 2, Agent Framework registra un aviso que indica que las declaraciones de herramientas no se envían con una solicitud del agente. Es lo esperado: la versión almacenada ya declara la herramienta, y tu código solo ejecuta la llamada.
* **El script 05** imprime, para cada ejecución, la puntuación con su denominador, el uso y `Model calls counted from the responses`, que se lee de las respuestas, no se estima. La ejecución B añade `The model loaded the skill for N of M questions` y las llamadas a herramientas de habilidades, como `load_skill(support-triage)`. Si indica `The model never called a skill tool`, la habilidad no tuvo efecto en esa ejecución. La tabla comparativa muestra cuánto costó la habilidad en llamadas al modelo y tokens.

## Ejercicio de evaluación

El script 04 también es una pequeña evaluación. Mides qué tan bien etiqueta preguntas cada ruta y practicas cómo informar del resultado con honestidad. Las preguntas son el conjunto fijo de 20 preguntas ficticias que aparece en [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), cuatro por cada etiqueta: `setup`, `notebook`, `concept`, `ethics` y `other`. Es el mismo archivo que se usa en el complemento de Foundry Local, así que más adelante podrás comparar ambos.

1. **Predice primero.** Antes de ejecutar el script 04, anota cuántas de las 20 preguntas crees que acertará cada ruta y qué etiqueta crees que se confundirá con más frecuencia.
2. **Ejecútalo.** Ejecuta `python 04_agent_framework.py --limit 5`, y luego la ejecución completa.
3. **Lee la rúbrica.** La puntuación se calcula con Python simple, sin intervención del modelo. Toma la respuesta del modelo, la convierte a minúsculas, conserva solo la primera palabra (compuesta solo por letras)y la compara con la **etiqueta correcta**, , la respuesta que decidimos que era correcta antes de que cualquier modelo viera la pregunta. Si la palabra no es una de las cinco etiquetas o la respuesta está vacía, se cuenta como `invalid`. Si es otra etiqueta, se cuenta como una respuesta incorrecta.
4. **Anota el denominador.** Informa el resultado como «N de 20», nunca como un porcentaje sin más. Si usaste `--limit`, N es menor.
5. **Lee la tabla de confusión.** Busca el número más alto fuera de la diagonal.
6. **Revisa un error manualmente.** El script 04 imprime la primera respuesta incorrecta de cada ruta, si la hay. Decide si se trata de un *error del modelo*, una *etiqueta discutible* (otra persona también podría elegir la etiqueta del modelo), o un *problema del evaluador*. Por ejemplo, la respuesta «Creo que esto es una pregunta sobre la configuración» se puntúa como `invalid` porque su primera palabra es «creo». El modelo podría tener razón, pero el evaluador es estricto.
7. **Observa la latencia y el uso.** Compara la latencia media y los tokens de las dos rutas. La primera llamada incluye el inicio de sesión, y la pregunta sobre la herramienta cuesta una solicitud adicional, así que interpreta estas cifras con cuidado. Una herramienta también puede distraer al modelo de la tarea de etiquetado: en nuestra ejecución en vivo, una respuesta de la ruta 2 se puntuó como `invalid` porque el modelo llamó a `lookup_lesson` en una pregunta de etiquetado y respondió con una ruta de la lección en lugar de una etiqueta.
8. **Anótalo.** Registra la puntuación con su denominador, el modelo y la versión del informe de implementación, el tipo de implementación, la fecha y cualquier cambio que hayas hecho en las instrucciones. No anotes una puntuación que no haya mostrado tu propia ejecución. Este README no incluye ninguna, a propósito.

Recuerda dos limitaciones. Una diferencia de una o dos respuestas entre las rutas no indica cuál es mejor: 20 preguntas son demasiado pocas, y un modelo puede responder de forma diferente cada vez. Además, los scripts no activan el seguimiento ni la evaluación del servicio. Foundry ofrece ambas funciones. Si tu instructor quiere que las pruebes, usa datos ficticios o consentidos, elimina primero los datos personales y mantén la ejecución pequeña. No uses aquí un modelo como evaluador, porque queremos una puntuación que puedas comprobar manualmente.

Ejercicios opcionales:

* Ejecuta el script completo dos veces sin cambiar nada. ¿Cambió la puntuación? ¿Qué te dice eso sobre una sola ejecución?
* Antes de ejecutarlo, calcula los tokens y el costo a partir de la tabla de [costos](#cost) y tu lista de precios. Un día después, compara tu cálculo con Azure Cost Management.
* Añade una palabra clave a una lección en `LESSONS` en `foundry_common.py`, para que `lookup_lesson` encuentre un tema que te interese. Después, ejecuta las pruebas sin conexión.

## Uso responsable

* **Tu texto sale de tu computadora.** Una indicación se envía a un servicio en la nube. Envía solo texto ficticio o consentido, y nunca secretos ni datos personales. Las 20 preguntas de aquí son ficticias.
* **Una puntuación basada en 20 preguntas no es un benchmark.** Infórmala con su denominador, la versión del modelo, el tipo de implementación, la fecha y cualquier cambio que hayas hecho en las instrucciones.
* **Comprueba el texto del modelo, incluso después de una llamada a una herramienta.** La herramienta devuelve una ruta de lección de una tabla fija, pero la oración que la rodea sigue siendo del modelo.
* **Una habilidad es texto que sigue un modelo.** Usa solo habilidades en las que confíes, lee todos los archivos antes de usarlas y mantén desactivados el script y las solicitudes de aprobación, a menos que hayas revisado lo que ejecutan (consulta [Revisa una habilidad antes de usarla](#review-a-skill-before-you-use-it)). Una habilidad no garantiza que las respuestas sean correctas: también puede añadir tokens, costos y errores nuevos.
* **Las herramientas necesitan barreras de seguridad.** `lookup_lesson` acepta una cadena corta, lee una tabla fija en memoria y nunca accede a archivos ni a la red. Los argumentos mal formados no ejecutan la herramienta. Dale una herramienta a un modelo solo si estarías conforme con ejecutar cualquier argumento que envíe.
* **No incluyas secretos en los archivos.** Los scripts usan Microsoft Entra ID, no claves. Mantén las claves, los tokens y los archivos `.env` fuera de git. El endpoint del proyecto no es un secreto, pero no lo publiques en incidencias públicas.
* **Costos y cuota compartidos.** Todas las personas que pueden llamar a una implementación comparten su cuota y su factura. Avísale a tu instructor antes de ejecutar el script 04 en una clase y elimina lo que crees.
* **Privilegios mínimos.** Usa Foundry User y nunca compartas una cuenta de Owner.
* **Los modelos se retiran.** Una implementación que funciona hoy puede dejar de funcionar en una fecha anunciada. Consulta el [calendario de retirada](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) antes de basarte en un modelo.

Para obtener más información sobre cómo desarrollar IA de forma responsable, consulta la [lección sobre ética de la IA](../../7-Ethics/README.md).

## Solución de problemas

Cuando el servicio responde con un error, los scripts imprimen deliberadamente una explicación breve. Nunca imprimen tu endpoint, el cuerpo de una solicitud ni el texto sin procesar del error, y la explicación termina con «No se intentó usar ningún otro modelo, conexión ni endpoint».

| Lo que ves | Qué significa | Qué hacer |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (o lo mismo para `FOUNDRY_MODEL_DEPLOYMENT`) | falta una configuración en este terminal | realiza [el paso 3](#step-3-set-two-environment-variables) en la misma ventana |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | el entorno virtual no está activo o la instalación no se completó | repite [el paso 1](#step-1-create-a-virtual-environment-and-install-the-packages) y activa el entorno en esta ventana |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | tu versión de Python está fuera del intervalo admitido | crea el entorno virtual con Python 3.11 a 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 o 403, o no se encontró ninguna sesión iniciada | ejecuta `az login`, pide a un propietario que compruebe tu rol y busca variables `AZURE_` sobrantes (del paso 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | el endpoint o el nombre de la implementación son incorrectos | vuelve a copiar ambos desde el portal. El nombre corresponde a la implementación, no al modelo |
| `The service rejected the request (HTTP 400). ...` | puede que la implementación no exista, no esté disponible o no se pueda usar para esta llamada. En nuestra ejecución en vivo, una referencia inventada a `<connection-name>/<model-name>` también produjo esta respuesta | pregunta a tu instructor y comprueba que su modelo funcione con Responses API y con herramientas |
| `Rate or quota limit (HTTP 429). ...` | se agotó la cuota de la implementación | espera un minuto y vuelve a ejecutarlo, usa `--limit 5`, o pide más cuota |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | la solicitud no recibió respuesta | comprueba la red, cualquier VPN o proxy y el endpoint del proyecto |
| un mensaje que dice *conexión* en lugar de *implementación* | configuras `FOUNDRY_MODEL_DEPLOYMENT` a una conexión de proyecto, y falta, no está disponible o no se permite | leer [`02_model_connections.md`](02_model_connections.md). El script se detiene y no recurre a una implementación nativa |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | la búsqueda no obtuvo una respuesta utilizable. HTTP 404 significa que tu proyecto no tiene ninguna implementación con ese nombre. HTTP 401 o 403 significa que es posible que tu cuenta no tenga permiso para leer las implementaciones | la ejecución continúa. Para un 404, comprueba el nombre. Para un 401 o 403, consulta a tu instructor. En cualquier caso, comprueba la implementación en el portal y anota lo que encuentres |
| `Stopped during <stage>.` | script 04 indica el paso en el que se detuvo y luego explica la causa como se indicó arriba | corrige la causa y vuelve a ejecutar |
| `The skill folder failed the offline review, so no request was sent (N problems)` | script 05 encontró un problema en `skills/support-triage/`, como un nombre cambiado, un enlace o un script. No se envió nada al servicio | lee cada problema que se muestra, corrige el archivo o restáuralo con `git checkout -- skills`. No desactives las comprobaciones |
| `The model never called a skill tool, so the skill had no effect on this run.` | el modelo respondió basándose únicamente en la rúbrica, lo cual está permitido. Se ofrece una habilidad, pero no se impone | no hay nada roto. Interpreta la puntuación como una ejecución sin habilidad. Vuelve a intentarlo o lee la pregunta para ver si se ajusta a la descripción de la habilidad |
| `WARNING: could not delete the disposable agent '<name>' ...` | se produjo un error en la limpieza, así que es posible que el agente siga existiendo | elimínalo en el portal de Foundry. Los agentes de este complemento empiezan con `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (script 04) o `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (script 03) | el modelo respondió sin usar la herramienta | a veces los modelos hacen esto. Vuelve a ejecutar e informa el resultado tal como es. Un modelo que nunca llama a herramientas no es adecuado para este laboratorio |
| `N answers did not end normally: ...` | el servicio interrumpió algunas respuestas antes de tiempo, así que la puntuación podría ser inferior a la real | lee el motivo que se muestra e inténtalo de nuevo |
| Agent Framework registra un aviso sobre las declaraciones de herramientas (Ruta 2) | esperado; consulta [Cómo leer el resultado](#how-to-read-the-output) | no hay nada que hacer |
| PowerShell se niega a ejecutarse `Activate.ps1` | la ejecución de scripts está restringida en tu equipo | ejecuta Python directamente desde el entorno: `.venv\Scripts\python.exe 01_first_response.py` |
| el primer inicio es lento | los paquetes son grandes | espera. En algunas de nuestras ejecuciones sin conexión, cada inicio tardó entre 30 y 60 segundos en un equipo Windows ocupado. En nuestra ejecución en vivo, el script 01 tardó unos 10 segundos en total |

## Qué probamos y qué no

| Qué | Estado | Detalles |
|---|---|---|
| Las pruebas sin conexión de `tests/` | **Ejecutado** | todas se superan en Windows con Python 3.11, 3.12, 3.13 y 3.14: con 3.13.14 en nuestro entorno de laboratorio y con las demás en un entorno virtual nuevo creado a partir de `requirements.txt`. Comprueban las estructuras de las solicitudes, el evaluador, las barreras de seguridad de las herramientas, la limpieza y este README frente a un servicio simulado. Se omite una prueba, la comparación del conjunto de datos con el complemento Foundry Local, cuando falta esa carpeta |
| Script 01, la primera respuesta | **Ejecutado por completo** | una ejecución en vivo frente a un proyecto de Foundry con una implementación GlobalStandard gpt-5.4-mini, 2026-12-11, con una implementación nativa: 2 solicitudes, 1 llamada al modelo, unos 10 segundos, estado de respuesta `completed`. El informe de implementación coincidió con la implementación y la `Model:` línea mostró el nombre de la implementación |
| La lista de la parte 2 de `02_model_connections.md` | **Ejecutado por completo** | 2 solicitudes de solo lectura. La lista de implementaciones mostró nuestra implementación con su modelo, versión y tipo, y la lista de conexiones estaba vacía. La cuenta tenía roles más amplios que Foundry User, así que esto no demuestra lo que puede leer Foundry User por sí solo |
| Script 03, el agente de indicaciones | **Ejecutado por completo** | 6 solicitudes, 3 llamadas al modelo, unos 24 segundos (la creación del agente tomó unos 11 segundos). La versión almacenada usó la implementación, el ciclo de ida y vuelta de la herramienta funcionó, se eliminó el agente y una búsqueda posterior no encontró ningún agente nuestro restante |
| Script 04 con `--limit 5` | **Ejecutado (prueba rápida)** | 18 solicitudes, 14 llamadas al modelo, unos 36 segundos. Ambas rutas acertaron 4 de 5 |
| Script 04, las 20 preguntas | **Ejecutado por completo** | 49 solicitudes, 45 llamadas al modelo (la tabla de costos indica los mínimos), unos 78 segundos, unos 12 400 tokens. La Ruta 1 acertó 18 de 20 y la Ruta 2, 17 de 20, con una `invalid` respuesta (consulta [Ejercicio de evaluación](#evaluation-exercise)). Esta es una sola ejecución: las puntuaciones no muestran qué ruta es mejor |
| Script 05 con `--limit 5` | **Ejecutado (prueba rápida)** | una ejecución en vivo en Python 3.13.14 frente a una implementación del mismo tipo, 2026-12-12, unos 32 segundos: 13 llamadas al modelo (5 en la ejecución A, 8 en la ejecución B) más la búsqueda de implementación, y no quedó nada en la lista de agentes del proyecto después. El modelo cargó la habilidad para 3 de 5 preguntas. Ambas ejecuciones acertaron 4 de 5 y cometieron el mismo error, así que esta ejecución no demuestra si la habilidad ayuda. La ejecución B usó 6706 tokens de entrada frente a 624 en la ejecución A. Script 05 con las 20 preguntas **no ejecutado** |
| Un nombre de implementación incorrecto o una referencia de conexión inventada | **Ejecutado** | un nombre de implementación desconocido produjo HTTP 404 y una referencia `<connection-name>/<model-name>` inventada produjo HTTP 400 (conexión no encontrada). Los scripts 01, 03 y 04 se detuvieron con los mensajes de [Solución de problemas](#troubleshooting). El script 03 aun así eliminó su agente y el script 04 no intentó ni la Ruta 2 ni otro modelo |
| Una conexión de proyecto real y la parte A de `02_model_connections.md` | **No ejecutado** | nuestro proyecto no tenía ninguna conexión, así que solo se probó una referencia inventada |
| Foundry User como único rol | **Sin verificar** | la cuenta que usamos para la ejecución en vivo también tenía roles más amplios. La recomendación de Microsoft Learn es la única evidencia de que Foundry User es suficiente |
| Argumentos de herramienta malformados, en vivo | **No ejecutado** | no pudimos hacer que un modelo real los enviara. Las pruebas sin conexión comprueban que nunca ejecuten la herramienta |
| HTTP 429 (cuota) | **No ejecutado** | requiere una implementación con una cuota baja |
| Cualquier otro modelo o tipo de implementación | **No ejecutado** | la ejecución en vivo usó una implementación |
| La comprobación del ciclo de vida del modelo en nuestra ejecución en vivo | **Rechazado** | el 2026-12-11, la comprobación del ciclo de vida del curso (`etc/model-preflight`) rechazó esta implementación como muestra de larga duración. Microsoft Learn indica la fecha de retirada del modelo (2027-09-21) pero no una fecha de desuso, y su política sitúa la etapa de desuso, después de la cual solo los clientes existentes pueden usar un modelo, 12 meses después del lanzamiento, alrededor del 2027-03-17. Eso cae dentro de los seis meses que exige este curso. Tampoco leímos la política de actualización de la implementación. Por eso el complemento no indica ningún modelo que tengas que implementar: ejecuta la comprobación en el modelo que elijas |
| Todo lo demás que describe el comportamiento en vivo | **No ejecutado** | procede de Microsoft Learn y del código fuente del paquete instalado |
| Los scripts frente a un proyecto real en Python 3.11, 3.12 y 3.14 | **No ejecutado** | allí ejecutamos las pruebas sin conexión, pero no los scripts. Nuestra ejecución en vivo usó Python 3.13.14 en Windows |
| macOS y Linux | **No ejecutado** | los comandos de bash se adaptaron a partir de los de PowerShell y no se han ejecutado |
| Los pasos del portal y los nombres de los roles | **No ejecutado** | proceden de Microsoft Learn tal como lo consultamos. No recorrimos el portal y los nombres de los menús cambian |
| Versiones más recientes del paquete | **No ejecutado** | hay versiones más recientes que las fijadas en `requirements.txt`. Actualiza solo después de volver a ejecutar las pruebas sin conexión |

## Ejecuta las pruebas sin conexión

Las pruebas de `tests/` no necesitan cuenta, inicio de sesión ni red. Usan credenciales y un servicio simulados en el mismo proceso, y comprueban cada solicitud que construyen los scripts: la ruta del punto de conexión, los campos del cuerpo, que la ruta Responses del proyecto no incluya ningún `api-version`, el esquema de la herramienta y la versión fijada del agente. También comprueban el evaluador, las barreras de seguridad de las herramientas y la limpieza, y que este README y `02_model_connections.md` coincidan con el código: los mensajes que citan, la tabla de costos, las versiones fijadas y el script de listado de la parte 2.

```text
python -m unittest discover -s tests
```

Ejecútalo desde esta carpeta, con el entorno virtual activo. En nuestras ejecuciones tardó unos 8 segundos en un equipo poco ocupado y varios minutos en uno muy ocupado, principalmente porque Python carga los paquetes grandes. Deberías ver `OK` al final. Se omite una prueba que compara el conjunto de datos con la copia del complemento Foundry Local cuando falta esa carpeta.

Superar estas pruebas demuestra que el *código* construye las solicitudes que esperamos. No **demuestra** que un servicio real de Foundry las acepte: la ejecución en vivo de la tabla anterior es una comprobación aparte y solo cubre lo que indica la tabla.

## Archivos de esta carpeta

| Archivo | Qué es |
|---|---|
| `README.md` | esta lección |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | busca una implementación y luego envía una indicación a través de la API Responses |
| [`02_model_connections.md`](02_model_connections.md) | guía del instructor y ejercicio de solo lectura para el alumno sobre implementaciones nativas y conexiones de proyecto |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | crea, invoca y elimina un agente de indicaciones desechable |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | ejecuta las mismas preguntas mediante dos rutas de Agent Framework y las compara |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | opcional: ejecuta las mismas preguntas con y sin una habilidad de agente basada solo en texto |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | las comprobaciones sin conexión para una carpeta de habilidades (solo biblioteca estándar, sin red). El script 05 lo ejecuta antes de cualquier solicitud |
| [`skills/`](skills/support-triage/SKILL.md) | la habilidad que usa el script 05: `support-triage/SKILL.md` y `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | utilidades compartidas por los scripts: las instrucciones, el evaluador, la herramienta y los mensajes de error. No realizan llamadas de red |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 preguntas inventadas con etiquetas de referencia, el mismo archivo que en el complemento Foundry Local |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | las versiones exactas de los paquetes que probamos |
| `tests/` | las pruebas sin conexión |

## Referencias

* [Configurar recursos de Microsoft Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Control de acceso basado en roles para Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Descripción general del SDK de Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Inicio rápido de la API Responses](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Inicio rápido del agente de indicaciones](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Modelos conectados](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry como proveedor de modelos](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: habilidades de agente](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), que enlaza con la especificación abierta Agent Skills
* [Cuotas](https://learn.microsoft.com/azure/foundry/how-to/quota) y [disponibilidad por región](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Tipos de implementación](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) y [facturación del rendimiento aprovisionado](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Conceptos de facturación](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [estimar costos](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) y [administrar costos](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Calendario de retirada de modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Instalar la CLI de Azure](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Qué hacer a continuación

* Lee [`02_model_connections.md`](02_model_connections.md) si te lo saltaste.
* Descubre cómo se compara un modelo en tu propio equipo con [Foundry Local](../X2-FoundryLocal/README.md).
* Lee la lección del curso sobre [ética de la IA](../../7-Ethics/README.md), y mantén los hábitos del ejercicio de Evaluación: indica el denominador, revisa un error manualmente y nunca inventes una puntuación.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->