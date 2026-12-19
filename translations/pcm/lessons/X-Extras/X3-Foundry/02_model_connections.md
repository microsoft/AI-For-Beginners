# Model Connections: Native Deployment or Connection to Another Model?

> **Dem don check am live against one Foundry project wey get GlobalStandard gpt-5.4-mini deployment, 2026-12-11**, na only Part B: the listing script run once for real. **Dem no check am live:** Part A (the instructor guide and the portal steps), one real project connection, and Foundry User as the only role. See [README.md](README.md) for the full extra, and the end of this guide for wetin dem never verify.

Welcome! Every lab for this folder dey send text go one **model** wey dey run for cloud. Your code no ever talk say "use this model file". E name something wey dey inside your Foundry project, and the project arrange the rest. This guide explain the two kinds of name wey you fit use, and e go help you decide which one safe for class.

E get two parts:

* **Part A** na for the *instructor*: the person wey dey prepare the Foundry project and decide which models the class fit use.
* **Part B** na for the *learner*: one short, **read-only** exercise. E list wetin dey inside your project, make you fit tell the two kinds of name apart. E no change anything.

You fit read Part B without doing Part A, and you no need run any script to learn from this page.

## Two Ways Model Fit Reach Your Code

Small-small words wey this guide dey use:

| Word | Wetin e mean for here |
|---|---|
| **deployment** | one named model copy wey don ready to use inside your project Foundry resource. Your code dey use the deployment *name*, wey person choose, no be the model own name |
| **connection** | one link wey dey inside your project to something wey dey outside am, for example model wey don deploy for another Foundry resource, inside Azure OpenAI resource, or behind gateway. The project keep the address and sign-in details, so your code no |
| **scope** | who fit use one connection: na only one project (*project scope*), or every project wey dey inside the same resource (*resource scope*) |
| **backend** | the service wey really dey run the model behind one name |
| **gateway** | one service wey dey in front of one or more backends and give dem one address. Azure API Management na one example |
| **alias** | one name wey gateway give model wey e route go. Behind one alias, gateway dey decide which backend go answer |
| **managed identity** | one identity wey Azure give your project, make e fit call other Azure services without password or key |
| **read-only** | e dey read information and e no change anything |

This extra teach two paths side by side:

| | Native deployment | Project connection |
|---|---|---|
| Wetin e be | model wey dem deploy inside your project Foundry resource | link to model wey dem don deploy somewhere else |
| Wetin you set for `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. For gateway, `<model-name>` na the alias wey dem choose for the connection |
| `01_first_response.py` | dey find the deployment (read-only), print the model, version and deployment type, then ask one question | print one note, skip the lookup and still ask the question. If the service no gree, the script stop with that answer |
| `03_prompt_agent.py` and `04_agent_framework.py` | store the name inside the agent and read am back: "dey use the model deployment '...'" | store the reference and read am back: "dey use the project connection '...'" (model '...')" |
| Who dey control the model whole life | the owner of your Foundry resource | the owner of the destination, wey fit be another person or team |
| Wetin fit change without you touching anything | quota and the date wey dem go retire the model | those two, plus key wey dem change, permission wey dem withdraw, deployment wey dem delete, or alias wey now dey point to another model |

Learn dey call the second path *connected model* (before, dem dey call am *admin-connected model*). Other kinds of connection dey, like connection to search service, and dem no get anything to do with this guide.

## Part A: Instructor Guide

Read this part before you tell class to use connection. If na only the native path you want, jump go Part B.

### A1. Start With Native Deployment

Use native deployment unless you get reason no to. Connection worth the extra work when the model wey you need don *already* deploy somewhere else, for example inside Azure OpenAI resource wey your organisation dey run already, or behind gateway wey your organisation dey control. Native deployment dey simpler, and na you dey control the whole life.

### A2. Create the Connection (Na for Instructors Only)

**Learner script no suppose ever create or change connection**, and classroom notebook no suppose ever configure shared infrastructure. Na the people wey dey run the project and destination own connections. Create one for Foundry portal (menu names dey change, so follow the Learn page wey dey References if your own no match):

1. Sign in for <https://ai.azure.com> and make sure say the **New Foundry** toggle dey on.
2. Open your project and choose **Connections**. (**Models > Connections** dey show the model connections.)
3. Choose **Add connection**, then choose **Model**.
4. Choose the source. For class, **Microsoft Foundry**, **Azure OpenAI** and **AI Gateway** na the sources wey this guide cover. The **OpenAI** source (na OpenAI-compatible address plus key) and the **Serverless Model (preview)** source no be default for here.
5. Choose the **smallest scope**. Use *project scope*, make na only the class project fit use the connection. One *resource-scope* connection dey available to every project for that resource, wey fit include other classes.
6. Select **only the models or aliases wey the class need.** Learn dey ask for "at least one model or alias wey support your agent protocol and tools". For this extra, that mean Responses protocol and tool (function) calling.
7. Give your project managed identity access to the destination. Ask the destination owner for the **role wey get only the least permission wey allow calling the model**, never Owner or Contributor. The Learn page no name any role for this step, so this guide no go name one too.

If you get choice, prefer Microsoft Entra ID (the project managed identity) instead of key. Key dey bypass role checks and na one more secret wey you gots to protect. If the connection get key, leave am where e dey: no copy am enter script, notebook, `.env` file or this repository.

### A3. Decide Whether to Accept Am

Check every row. If any check fail, **reject the connection**.

| Check | Reject am when | How you go know |
|---|---|---|
| Scope | e wide pass wetin the class need (one resource-scope connection wey other projects for the resource fit use), or e dey another project wey no be the learners' project | the portal dey show the scope. Open the connection from the learners' project |
| Target | the project no fit reach the destination, or the destination owner never give the managed identity access | the test prompt for A4 fail with sign-in, permission or not-found answer. No try "fix" am with key wey nobody give you |
| Protocol | the model or alias wey dem select no support the **Responses** protocol wey the labs dey use, or e no support tool calling | Learn own check: send basic prompt, then test tool calling (A4). For gateway, the base URL end with `/openai/v1`, without deployment name for the path and without `api-version` |
| Backend | you no fit name the real model, version and region wey dey behind am, or the owner no go keep am available for at least six months after the class | ask the destination owner in writing. Alias, or key wey dem fit change, fit change wetin dey answer without any change for your project |
| Routing | the gateway dey choose the backend for you (routing wey you no fit see) or e fit switch go another model if one fail | ask for the routing rules. If any backend wey you no fit prove say e no go happen dey possible, reject am |
| Grader | one **model-based grader** (model wey dey score another model answers) wey you add to the evaluation exercise, na connection wey no pass these checks dey reach am | the score for this extra na plain Python (exact match) and e no need grader. If you add one, e gots to stay available for the same six months as the model wey e dey grade |
| Features | one lab step need agent memory, guardrails, Foundry IQ, agent optimisation, synthetic data generation, real-time audio or vision decision model | Learn dey list these as things connected models no support. No put dem inside the class |

> **Connection wey work no mean say dem don approve the model.** Connection show say your project fit reach something. E no tell you which model dey answer, whether the model go still dey after six months, who dey pay for am or which quota dey apply. This guide no verify how dem dey charge for connected model, so ask the destination owner.

### A4. Test One Prompt, Then the Tool, One by One

Set the two environment variables as e dey for [README.md](README.md), step 3, but use the connection reference as the model:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Look the output for two separate parts:

1. **One prompt.** The line `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` show say the agent store your reference and the project give am back. The next lines show the labelled question, for example `The agent answered 'setup', which counts as: setup`. Na one prompt wey the connection answer.
2. **The tool agreement.** The lines `Tool call: lookup_lesson(...)` and `The answer contains the lesson path the tool returned: yes` show say the model ask for the function, your code check the arguments and run am, then the model use the result. Model fit answer plain prompt but still fail for tool calls, so na separate check be this.

If any part fail, the connection no ready for the class. The script dey send about three model requests. Learn still suggest Agent Playground for the portal for the same two checks.

### A5. If Something Fail, Stop

The scripts dey print one short message and stop. The message dey end with "No other model, connection or endpoint was tried." You suppose do the same: fix the connection, or choose another approved path, and tell the learners. Never:

* point script to the backend own address, because that dey bypass the gateway and everything wey e enforce;
* copy key from the destination enter script, notebook or environment variable;
* pass learner own sign-in token to connected model or gateway (Learn dey warn about this for tools wey dey act for user, and no script for here dey do am);
* make code try another model quietly when one fail.

Dem never check wetin the real service go return for connection wey dem delete or wey no dey reachable. The scripts dey answer 400, 401, 403, 404 and 429 with specific hint, and any other HTTP status with "The service answered with HTTP ..." and the same closing sentence.

### A6. Gateways and Bring-Your-Own-Model: Na Instructor Extensions Only

Gateway, or **bring your own model** (wey mean say you dey use model wey another person dey host), no dey inside learner path. If you add one:

* **Prove every backend** wey gateway fit use: the model, version and region, whether e dey speak Responses protocol and whether e support tool calling. Reject routing wey you no fit see, automatic fallback and any alias wey you no fit connect to named backend.
* Send the gateway full runtime address, never the backend own. For Responses, Learn talk say make you use base URL wey end with `/openai/v1`, without deployment name for the path and without `api-version`.
* Keep **Serverless Model** connections, wey still dey preview, out of the class unless your team agree to take that risk.
* No build lab steps around feature wey connected models no support (check the last row for A3).

### A7. Wetin to Write Down

Keep one short record **outside the repository**: the date, the project name (no be the endpoint), the connection name, source and scope, the destination owner, the backend model, version and region *as the owner talk say dem be*, the retirement date, the protocol wey you test, the output of `03_prompt_agent.py`, and wetin you no check. Never write down keys, tokens, endpoints, tenant or subscription IDs, or learners' real messages.

## Part B: Learner Exercise (Read-Only)

For this exercise you go list wetin dey inside your project, and work out which models be *native* and which ones dey come through *connection*. You need the setup wey dey for [README.md](README.md), steps 1 to 3 (the packages, sign-in and environment variables). This script only dey read `FOUNDRY_PROJECT_ENDPOINT`, so e go work even before you choose deployment.

### B1. Save the Script

Save am as `list_models.py` inside dis folder, beside `foundry_common.py`:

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

Wetin the script dey do, for simple words: e dey sign in with `DefaultAzureCredential` (your `az login` session), open your project, and make two **read** requests, one for deployments and one for connections. Each list dey inside its own `try`, so if dem no allow one list, you go still see the other one. E dey print the names and types of the connections and *nothing else about dem*: the address, credentials and metadata of a connection fit get secrets, and the script no dey ask the service for credentials.

We run this script once against one real project. E send two `GET` requests and print both lists. The offline tests too run am against one fake service and check say e send only `GET` requests and never print any secret.

### B2. Run Am

```powershell
python list_models.py
```

The output below come from the offline fake inside `tests/`. The names na made-up ones for the test, and dem no come from any real project. For our live run, the real list get the same columns: one native deployment with its model, version and `GlobalStandard` type, and an empty connections list.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Read the Output

* **name** na wetin your code put inside `FOUNDRY_MODEL_DEPLOYMENT` for one native deployment.
* **model** and **version** na wetin your project talk dey behind that name. `not reported` mean say the project no talk anything, and that no be the same as "nothing".
* **deployment type** show how dem host and bill the deployment. `Standard` and `GlobalStandard` na examples.
* **connection** na `none (native)` for one native deployment. One name mean say the deployment dey come through that connection.
* **Connections** show only one name and one type. The list no show which models one connection dey make available. Ask your instructor, or open **Models > Connections** for the portal.

Two results dey okay and no be mistake:

* `could not list: Sign-in or permission problem ...` mean say your role fit no get permission to read that list. Write "not allowed" for the table below and continue. (Both lists work for our live run, but the account get wider roles pass Foundry User, so we DON’T KNOW which roles fit list deployments or connections.)
* One empty connections list mean say your project no get any connections.

Every service error wey these scripts explain dey end with the sentence `No other model, connection or endpoint was tried.` Some of those messages mention `FOUNDRY_MODEL_DEPLOYMENT`, wey this script no dey use. Ignore that part for here.

### B4. Fill the Table and Answer

Copy this table and fill one row for each deployment wey you see:

| Name | Native or connected? | Wetin I go put inside `FOUNDRY_MODEL_DEPLOYMENT` | Who own the model? |
|---|---|---|---|
| | | | |

Then answer with your own words:

1. Which deployments be native, and how you take know?
2. Any deployment name one connection? Wetin that tell you about where its model dey run?
3. For each of the two paths, which exact string you go set inside `FOUNDRY_MODEL_DEPLOYMENT`, and where you go get each part?
4. Who own the model wey dey behind one connection? Name two things wey that owner fit do wey you no go notice from your side.

### B5. Predict, No Run Am

You set `FOUNDRY_MODEL_DEPLOYMENT` to one connection reference and then run `01_first_response.py`. Wetin the script go print *before* e send the prompt? Which request e **no** send? Wetin go happen if the service reject the reference? Write down your prediction first, then check am with the answer key.

### Answer Key for Instructors

| Question | Answer |
|---|---|
| B4.1 | The rows wey the connection column talk `none (native)` |
| B4.2 | One named connection mean say the deployment dey come through that connection, so the model dey run for the destination, no be inside your resource. One empty result no prove anything: we never verify say the service dey list connected models this way |
| B4.3 | Native: `<your-deployment-name>`. Connection: `<connection-name>/<model-name>`. The model name, or the gateway alias, come from the instructor or from **Models > Connections** for the portal, because the list no show am |
| B4.4 | The owner of the destination. Dem fit delete the deployment, rotate one key, withdraw the project access, move one alias to another model or retire the model. One rejected request go show as an error, but you no go notice if one alias quietly point to another model, na why A3 dey ask for the backend in writing |
| B5 | E print the note "`FOUNDRY_MODEL_DEPLOYMENT` e look like one project connection ('<connection-name>/<model-name>')", no be one deployment name, so this script no dey look am up ...". E send **no** deployment lookup. Then e send the prompt with the reference as the model. If the service reject am, the script print the explained error and stop, and talk say e no try any other model, connection or endpoint. For our live run, the service reject one made-up reference with HTTP 400 (connection not found), wey show say the service dey read the part before the slash as one connection name. We no test any real connection |

## Wetin This Guide No Verify

| Not verified | Why e matter |
|---|---|
| Say the Responses route for the project endpoint accept one real `<connection-name>/<model-name>` when you call am directly (`01_first_response.py`) | our project no get any connection. The service read one made-up reference as a connection name and reject am (HTTP 400), both for this direct route and when dem call one agent (`03_prompt_agent.py`). `03_prompt_agent.py` and `04_agent_framework.py` store the reference inside one agent, wey be the documented way to use am |
| Say one deployment wey come through a connection dey show the connection name for the list | the SDK get one `connection_name` field, but the real list we see no get any connected deployment |
| The real status code for one deleted or unreachable connection | one made-up connection get HTTP 400. For one real connection wey dem delete or wey no dey reachable, the scripts handle am safely, but the exact hint fit different |
| Which roles fit list deployments and connections | Part B fit show `could not list` |
| How dem dey bill usage on one connected model, and which quota dey apply | ask the owner of the destination |
| Which role the destination need to give the project managed identity | the Learn page no name one |

## References

* [Connected models for agents (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Role-based access control for Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Model retirement schedule (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Which SDK and endpoint to use (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Go back to the extra README](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->