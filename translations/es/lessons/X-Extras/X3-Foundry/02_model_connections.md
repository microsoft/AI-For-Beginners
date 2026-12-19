# Conexiones de modelos: ¿implementación nativa o conexión a otro modelo?

> **Validado en directo con un proyecto de Foundry con una implementación GlobalStandard gpt-5.4-mini, el 2026-12-11**, solo para la Parte B: el script de listado se ejecutó una vez en un caso real. **No validado en directo:** Parte A (la guía del instructor y los pasos del portal), una conexión real al proyecto y Foundry User como único rol. Consulta [README.md](README.md) para ver todo el extra y el final de esta guía para saber qué aspectos siguen sin verificarse.

Te damos la bienvenida! Todos los laboratorios de esta carpeta envían texto a un **modelo** que se ejecuta en la nube. Tu código nunca dice «usa este archivo de modelo». Nombra algo que existe en tu proyecto de Foundry, y el proyecto se encarga del resto. Esta guía explica los dos tipos de nombres que puedes usar y te ayuda a decidir cuál es seguro para una clase.

Consta de dos partes:

* **La Parte A** es para el *instructor*: la persona que prepara el proyecto de Foundry y decide qué modelos puede usar la clase.
* **La Parte B** es para el *alumno*: un ejercicio breve, de **solo lectura** . Enumera el contenido de tu proyecto para que puedas distinguir los dos tipos de nombres. No cambia nada.

Puedes leer la Parte B sin hacer la Parte A, y no tienes que ejecutar ningún script para aprender con esta página.

## Dos formas de conectar un modelo con tu código

Algunas palabras que usa esta guía:

| Término | Qué significa aquí |
|---|---|
| **implementación** | una copia de un modelo, con nombre y lista para usar, dentro del recurso de Foundry de tu proyecto. Tu código usa el *nombre*, de la implementación, que alguien eligió, y no el nombre propio del modelo |
| **conexión** | un vínculo almacenado en tu proyecto que apunta a algo externo; por ejemplo, un modelo ya implementado en otro recurso de Foundry, en un recurso de Azure OpenAI o detrás de una puerta de enlace. El proyecto guarda la dirección y los datos de inicio de sesión, así que tu código no |
| **ámbito** | quién puede usar una conexión: solo un proyecto (*ámbito del proyecto*)o todos los proyectos del mismo recurso (*ámbito del recurso*) |
| **backend** | el servicio que realmente ejecuta el modelo detrás de un nombre |
| **puerta de enlace** | un servicio que se sitúa delante de uno o más backends y les proporciona una dirección única. Azure API Management es un ejemplo |
| **alias** | un nombre que una puerta de enlace asigna a un modelo al que enruta. Detrás de un alias, la puerta de enlace decide qué backend responde |
| **identidad administrada** | una identidad que Azure proporciona a tu proyecto para que pueda llamar a otros servicios de Azure sin contraseña ni clave |
| **solo lectura** | lee información y no cambia nada |

Este extra enseña dos caminos, uno al lado del otro:

| | Implementación nativa | Conexión del proyecto |
|---|---|---|
| Qué es | un modelo implementado en el recurso de Foundry de tu proyecto | un vínculo a un modelo ya implementado en otro lugar |
| Qué configuras en `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Para una puerta de enlace, `<model-name>` es el alias seleccionado para la conexión |
| `01_first_response.py` | busca la implementación (en modo de solo lectura), imprime su modelo, versión y tipo de implementación, y luego hace una pregunta | imprime una nota, omite la búsqueda y aun así hace la pregunta. Si el servicio la rechaza, el script se detiene con esa respuesta |
| `03_prompt_agent.py` y `04_agent_framework.py` | almacena el nombre en el agente y lo vuelve a leer: «usa la implementación del modelo '...'» | almacena la referencia y la vuelve a leer: «usa la conexión del proyecto '...'» (modelo '...')" |
| Quién se responsabiliza del ciclo de vida completo del modelo | el propietario de tu recurso de Foundry | el propietario del destino, que puede ser otra persona o equipo |
| Qué puede cambiar sin que hagas nada | la cuota y la fecha de retirada del modelo | esos dos aspectos, además de una clave renovada, un permiso revocado, una implementación eliminada o un alias que ahora apunta a otro modelo |

Learn llama al segundo camino un *modelo conectado* (antes se llamaba *modelo conectado por administrador*). Hay otros tipos de conexiones, como una conexión a un servicio de búsqueda, que no tienen nada que ver con esta guía.

## Parte A: Guía del instructor

Lee esta parte antes de indicar a una clase que use una conexión. Si solo quieres usar la ruta nativa, ve a la Parte B.

### A1. Empieza con la implementación nativa

Usa una implementación nativa, salvo que tengas un motivo para no hacerlo. Una conexión vale el trabajo extra cuando el modelo que necesitas ya está *ya* implementado en otro lugar; por ejemplo, en un recurso de Azure OpenAI que ya utiliza tu organización o detrás de una puerta de enlace que controla tu organización. Una implementación nativa es más sencilla y tú controlas todo su ciclo de vida.

### A2. Crea la conexión (Solo para instructores)

**Un script del alumno nunca debe crear ni modificar una conexión**, y un cuaderno de clase nunca debe configurar infraestructura compartida. Las conexiones son responsabilidad de quienes administran el proyecto y el destino. Crea una en el portal de Foundry (los nombres de los menús cambian; si los tuyos son distintos, sigue la página de Learn en Referencias):

1. Inicia sesión en <https://ai.azure.com> y asegúrate de que el selector **New Foundry** esté activado.
2. Abre el proyecto y selecciona **Conexiones**. (**Modelos > Conexiones** muestra las conexiones de modelos.)
3. Selecciona **Agregar conexión**, y luego **Modelo**.
4. Elige el origen. Para una clase, **Microsoft Foundry**, **Azure OpenAI** y **AI Gateway** son los orígenes que contempla esta guía. El origen **OpenAI** —una dirección compatible con OpenAI más una clave— (y el origen) Serverless Model **en versión preliminar (no son opciones predeterminadas aquí.)** Elige el
5. ámbito mínimo **Usa el**. ámbito del proyecto *para que solo el proyecto de la clase pueda usar la conexión. Una conexión de*, ámbito del recurso *está disponible para todos los proyectos de ese recurso, que pueden incluir otras clases.* Selecciona
6. solo los modelos o alias que necesita la clase **Learn pide «al menos un modelo o alias compatible con el protocolo y las herramientas de tu agente». Para este extra, eso significa el protocolo Responses y la invocación de herramientas.** de función (.) Concede a la identidad administrada de tu proyecto acceso al destino. Pide al propietario del destino el
7. rol con los privilegios mínimos que solo permita llamar al modelo **nunca Owner ni Contributor. La página de Learn no indica un rol para este paso, así que esta guía tampoco lo hace.**, Si puedes elegir, prefiere Microsoft Entra ID

la identidad administrada del proyecto (en lugar de una clave. Una clave evita las comprobaciones de roles y es otro secreto que hay que proteger. Si la conexión contiene una clave, déjala donde está: no la copies en un script, un cuaderno, un) archivo ni este repositorio. `.env` A3. Decide si la aceptas

### Comprueba cada fila. Si alguna comprobación falla,

rechaza la conexión **Comprobación**.

| Recházala cuando | Cómo averiguarlo | Ámbito |
|---|---|---|
| sea más amplio que el de la clase | una conexión con ámbito de recurso que otros proyectos del recurso puedan usar (o esté en un proyecto distinto del proyecto de los alumnos)el portal muestra el ámbito. Abre la conexión desde el proyecto de los alumnos | Destino |
| el proyecto no pueda acceder al destino o el propietario del destino no haya concedido acceso a la identidad administrada | la solicitud de prueba de A4 falle con un mensaje de inicio de sesión, permisos o recurso no encontrado. No la «soluciones» con una clave que no te hayan dado | Protocolo |
| el modelo o alias seleccionado no admita el protocolo | Responses **que utilizan los laboratorios, o no admita la invocación de herramientas** Comprobación propia de Learn: envía una solicitud básica y luego prueba la invocación de herramientas | A4 (. Para una puerta de enlace, la URL base termina en), sin nombre de implementación en la ruta y sin `/openai/v1`Backend `api-version` |
| no puedas indicar el modelo, la versión y la región reales que hay detrás, o su propietario no garantice que estará disponible durante al menos seis meses después de la clase | pregúntaselo por escrito al propietario del destino. Un alias o una clave que se renueva puede cambiar qué responde sin que haya ningún cambio en tu proyecto | Enrutamiento |
| la puerta de enlace elija el backend por ti | enrutamiento opaco (o recurra a otro modelo cuando uno falle) pide las reglas de enrutamiento. Si existe la posibilidad de usar algún backend cuya disponibilidad no puedas comprobar, recházala | Evaluador |
| un | evaluador basado en modelos **un modelo que puntúa las respuestas de otro modelo** (que añadas al ejercicio de evaluación se alcance mediante una conexión que no supere estas comprobaciones) la puntuación de este extra se calcula con Python simple | una coincidencia exacta (y no necesita evaluador. Si añades uno, debe seguir disponible durante los mismos seis meses que el modelo que evalúa) Funciones |
| un paso del laboratorio necesite memoria de agente, barreras de protección, Foundry IQ, optimización de agentes, generación de datos sintéticos, audio en tiempo real o un modelo de decisión de visión | Learn indica que estas funciones no son compatibles con los modelos conectados. No las incluyas en la clase | Una conexión correcta no significa que el modelo esté aprobado |

> **Una conexión demuestra que tu proyecto puede acceder a algo. No indica qué modelo responde, si ese modelo seguirá existiendo dentro de seis meses, quién paga por él ni qué cuota se aplica. Esta guía no verificó cómo se factura un modelo conectado, así que pregúntale al propietario del destino..** A4. Prueba una solicitud y luego la herramienta, por separado

### Configura las dos variables de entorno como se indica en

README.md [, paso 3, pero utiliza la referencia de la conexión como modelo:](README.md)Examina la salida en dos partes separadas:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Una solicitud

1. **La línea.** muestra que el agente almacenó tu referencia y el proyecto se la devolvió. Las líneas siguientes muestran la pregunta etiquetada, por ejemplo `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` . Esa es una solicitud respondida a través de la conexión. `The agent answered 'setup', which counts as: setup`El contrato de la herramienta
2. **Las líneas.** y `Tool call: lookup_lesson(...)` muestran que el modelo solicitó la función, tu código comprobó los argumentos y la ejecutó, y el modelo utilizó el resultado. Un modelo puede responder a una solicitud sencilla y aun así fallar al invocar herramientas, así que esta es una comprobación aparte. `The answer contains the lesson path the tool returned: yes` Si falla cualquiera de las dos partes, la conexión no está lista para la clase. El script envía unas tres solicitudes al modelo. Learn también sugiere usar Agent Playground en el portal para realizar las mismas dos comprobaciones.

A5. Si algo falla, detente

### Los scripts imprimen un mensaje breve y se detienen. El mensaje termina con «No se intentó usar ningún otro modelo, conexión ni punto de conexión». Haz lo mismo: corrige la conexión o elige otra opción aprobada e informa a los alumnos. Nunca:

dirijas un script a la dirección del propio backend, porque eso evita la puerta de enlace y todo lo que esta aplica;

* copies una clave del destino en un script, un cuaderno o una variable de entorno;
* le pases el token de inicio de sesión de un alumno a un modelo conectado o a una puerta de enlace
* Learn advierte de esto para las herramientas que actúan en nombre de un usuario, y ninguno de los scripts de aquí lo hace (dejes que el código pruebe silenciosamente otro modelo cuando uno falle.);
* No se ha comprobado qué devuelve el servicio real para una conexión eliminada o inaccesible. Los scripts responden a los códigos 400, 401, 403, 404 y 429 con una sugerencia específica, y a cualquier otro estado HTTP con «El servicio respondió con HTTP ...» y la misma frase de cierre.

A6. Puertas de enlace y modelos propios: solo ampliaciones para instructores

### Una puerta de enlace, o

traer tu propio modelo **es decir, usar un modelo alojado por otra persona** (, no forma parte del recorrido del alumno. Si añades uno:)Comprueba cada backend

* **que pueda usar la puerta de enlace: su modelo, versión y región, si admite el protocolo Responses y si admite la invocación de herramientas. Rechaza el enrutamiento opaco, la conmutación automática por error y cualquier alias que no puedas asociar a un backend identificado.** Envía la dirección de ejecución completa de la puerta de enlace, nunca la del backend. Para Responses, Learn indica que se use una URL base que termine en
* , sin el nombre de implementación en la ruta y sin `/openai/v1`Deja las conexiones de `api-version`.
* Serverless Model **, que están en versión preliminar, fuera de la clase, a menos que tu equipo haya aceptado ese riesgo.** No bases los pasos del laboratorio en una función que no sea compatible con los modelos conectados
* consulta la última fila de A3 (A7. Qué dejar por escrito).

### Guarda un registro breve

fuera del repositorio **con la fecha, el nombre del proyecto**: no su punto de conexión (, el nombre, el origen y el ámbito de la conexión, el propietario del destino, el modelo, la versión y la región del backend)según lo indicado por su propietario *la fecha de retirada, el protocolo que probaste, el resultado de*, y lo que no comprobaste. Nunca registres claves, tokens, puntos de conexión, identificadores de inquilino o suscripción, ni mensajes reales de alumnos. `03_prompt_agent.py`Parte B: Ejercicio del alumno

## Solo lectura (En este ejercicio, enumerarás el contenido de tu proyecto y averiguarás qué modelos son)

nativos *y cuáles llegan a través de una* conexión *Necesitas la configuración de*. README.md [, pasos 1 a 3](README.md)los paquetes, el inicio de sesión y las variables de entorno (. Este script solo lee), así que funciona incluso antes de que hayas elegido una implementación. `FOUNDRY_PROJECT_ENDPOINT`B1. Guarda el script

### B1. Guarda el script

Guarda esto como `list_models.py` en esta carpeta, junto a `foundry_common.py`:

```python
from itertools import islice

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from foundry_common import ENDPOINT_VARIABLE, explain_failure, printable, require_env

MAX_ROWS = 25  # a project can hold many entries; this keeps the output short


def show(cells) -> str:
    return " | ".join(printable("not reported" if cell in (None, "") else cell, 60) for cell in cells)


def deployment_cells(item):
    return (
        item.name,
        getattr(item, "model_name", None),
        getattr(item, "model_version", None),
        getattr(getattr(item, "sku", None), "name", None),
        getattr(item, "connection_name", None) or "none (native)",
    )


def connection_cells(item):
    # Only the name and the type. Never print the address, the credentials or the metadata.
    return (item.name, getattr(item.type, "value", item.type))


with (
    DefaultAzureCredential() as credential,
    AIProjectClient(endpoint=require_env(ENDPOINT_VARIABLE), credential=credential) as project,
):
    for title, listing, cells in (
        ("Deployments (name | model | version | deployment type | connection)", project.deployments.list, deployment_cells),
        ("Connections (name | type)", project.connections.list, connection_cells),
    ):
        print(title)
        try:
            rows = list(islice(listing(), MAX_ROWS + 1))
            for item in rows[:MAX_ROWS]:
                print("  " + show(cells(item)))
            if len(rows) > MAX_ROWS:
                print(f"  ... only the first {MAX_ROWS} are shown")
        except Exception as error:
            print("  could not list: " + explain_failure(error))
```

Qué hace el script, en palabras: inicia sesión con `DefaultAzureCredential` (tu `az login` sesión), abre tu proyecto y realiza dos **de lectura** solicitudes, una para las implementaciones y otra para las conexiones. Cada lista está en su propio `try`, así que, si no se permite una de las listas, aun así puedes ver la otra. Imprime los nombres y los tipos de las conexiones y *nada más sobre ellas*: la dirección, las credenciales y los metadatos de una conexión pueden contener secretos, y el script nunca solicita credenciales al servicio.

Ejecutamos este script una vez contra un proyecto real. Envió dos `GET` solicitudes e imprimió ambas listas. Las pruebas sin conexión también lo ejecutan contra un servicio simulado y comprueban que solo envía `GET` solicitudes y nunca imprime un secreto.

### B2. Ejecútalo

```powershell
python list_models.py
```

El resultado que aparece a continuación procede del servicio simulado sin conexión en `tests/`. Los nombres son inventados para la prueba y no corresponden a un proyecto real. En nuestra ejecución real, la lista real tenía las mismas columnas: una implementación nativa con su modelo, versión y `GlobalStandard` tipo, y una lista de conexiones vacía.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Lee el resultado

* **nombre** es lo que tu código incluye en `FOUNDRY_MODEL_DEPLOYMENT` para una implementación nativa.
* **modelo** y **versión** son lo que tu proyecto indica que hay detrás de ese nombre. `not reported` significa que el proyecto no lo indicó, lo cual no es lo mismo que «nada».
* **tipo de implementación** indica cómo se aloja y se factura la implementación. `Standard` y `GlobalStandard` son ejemplos.
* **conexión** es `none (native)` para una implementación nativa. Un nombre significa que la implementación llega a través de esa conexión.
* **Las conexiones** solo muestran un nombre y un tipo. La lista no muestra qué modelos expone una conexión. Pregúntale a tu instructor o abre **Modelos > Conexiones** en el portal.

Dos resultados son válidos y no son errores:

* `could not list: Sign-in or permission problem ...` significa que es posible que tu rol no tenga permiso para leer esa lista. Escribe «no permitido» en la tabla de abajo y continúa. (En nuestra ejecución real funcionaron ambas listas, pero la cuenta tenía roles más amplios que Foundry User, así que NO SE HA VERIFICADO qué roles pueden enumerar implementaciones o conexiones.)
* Una lista de conexiones vacía significa que tu proyecto no tiene conexiones.

Todos los errores del servicio que explican estos scripts terminan con la frase `No other model, connection or endpoint was tried.` Algunos de esos mensajes mencionan `FOUNDRY_MODEL_DEPLOYMENT`, que este script no utiliza. Ignora esa parte aquí.

### B4. Completa la tabla y responde

Copia esta tabla y completa una fila por cada implementación que hayas visto:

| Nombre | ¿Nativa o conectada? | Qué incluiría en `FOUNDRY_MODEL_DEPLOYMENT` | ¿Quién es el propietario del modelo? |
|---|---|---|---|
| | | | |

Luego responde con tus propias palabras:

1. ¿Qué implementaciones son nativas y cómo puedes saberlo?
2. ¿Algún nombre de implementación indica una conexión? ¿Qué te dice eso sobre dónde se ejecuta su modelo?
3. Para cada una de las dos rutas, ¿qué cadena exacta establecerías en `FOUNDRY_MODEL_DEPLOYMENT`, y de dónde obtendrías cada parte?
4. ¿Quién es el propietario del modelo que hay detrás de una conexión? Nombra dos cosas que podría hacer ese propietario y que no notarías desde tu lado.

### B5. Predice, no lo ejecutes

Estableces `FOUNDRY_MODEL_DEPLOYMENT` en una referencia de conexión y luego ejecutas `01_first_response.py`. ¿Qué imprime el script *antes de* enviar la solicitud? ¿Qué solicitud **no** envía? ¿Qué ocurre si el servicio rechaza la referencia? Anota tu predicción y luego compárala con la clave de respuestas.

### Clave de respuestas para instructores

| Pregunta | Respuesta |
|---|---|
| B4.1 | Las filas en las que la columna de conexión indica `none (native)` |
| B4.2 | Un nombre de conexión indica que la implementación llega a través de esa conexión, por lo que el modelo se ejecuta en el destino, no en tu recurso. Un resultado vacío no demuestra nada: no hemos verificado que el servicio enumere de esta manera los modelos conectados |
| B4.3 | Nativa: `<your-deployment-name>`. Conexión: `<connection-name>/<model-name>`. El nombre del modelo, o el alias del gateway, se obtiene del instructor o de **Modelos > Conexiones** en el portal, porque el listado no lo muestra |
| B4.4 | El propietario del destino. Podría eliminar la implementación, rotar una clave, retirar el acceso del proyecto, cambiar un alias para que apunte a otro modelo o retirar el modelo. Una solicitud rechazada aparece como un error, pero no se nota si un alias apunta silenciosamente a otro modelo; por eso A3 pide que se indique por escrito el backend |
| B5 | Imprime la nota «`FOUNDRY_MODEL_DEPLOYMENT` looks like a project connection ('<connection-name>/<model-name>')», no un nombre de implementación, así que este script no lo busca...». Envía **ninguna** búsqueda de implementación. Luego envía la solicitud con la referencia como modelo. Si el servicio la rechaza, el script imprime el error explicado y se detiene, e indica que no se probó ningún otro modelo, conexión ni endpoint. En nuestra ejecución real, se rechazó una referencia inventada con HTTP 400 (connection not found), lo que demuestra que el servicio interpreta la parte anterior a la barra como un nombre de conexión. No se probó una conexión real |

## Qué no verificó esta guía

| No verificado | Por qué importa |
|---|---|
| Que la ruta Responses del endpoint del proyecto acepte una `<connection-name>/<model-name>` real al llamarla directamente (`01_first_response.py`) | nuestro proyecto no tenía ninguna conexión. Una referencia inventada se interpretó como un nombre de conexión y fue rechazada con (HTTP 400), tanto en esta ruta directa como al invocar un agente (`03_prompt_agent.py`). `03_prompt_agent.py` y `04_agent_framework.py` almacenar la referencia en un agente, que es el uso documentado |
| Que una implementación que llega a través de una conexión indique el nombre de su conexión en la lista | el SDK tiene un campo `connection_name` , pero la lista real que vimos no incluía ninguna implementación conectada |
| El código de estado real de una conexión eliminada o inaccesible | una conexión inventada devolvió HTTP 400. Los scripts gestionan de forma segura el caso de una conexión real que se haya eliminado o a la que no se pueda acceder, pero el mensaje exacto puede variar |
| Qué roles pueden enumerar implementaciones y conexiones | La parte B puede mostrar `could not list` |
| Cómo se factura el uso de un modelo conectado y qué cuota se aplica | pregúntale al propietario del destino |
| Qué rol debe conceder el destino a la identidad administrada del proyecto | la página de Learn no indica ninguno |

## Referencias

* [Modelos conectados para agentes (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Control de acceso basado en roles para Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Calendario de retirada de modelos (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Qué SDK y endpoint usar (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Volver al README del material complementario](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->