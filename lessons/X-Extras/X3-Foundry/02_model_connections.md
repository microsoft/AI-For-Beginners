# Model Connections: A Native Deployment or a Connection to Another Model?

> **Live-validated against a Foundry project with a GlobalStandard gpt-5.4-mini deployment, 2026-12-11**, for Part B only: the listing script ran once for real. **Not validated live:** Part A (the instructor guide and the portal steps), a real project connection, and Foundry User as the only role. See [README.md](README.md) for the whole extra, and the end of this guide for what stays unverified.

Welcome! Every lab in this folder sends text to a **model** that runs in the cloud. Your code never says "use this model file". It names something that exists in your Foundry project, and the project works out the rest. This guide explains the two kinds of names you can use, and helps you decide which one is safe for a class.

It has two parts:

* **Part A** is for the *instructor*: the person who prepares the Foundry project and decides which models the class may use.
* **Part B** is for the *learner*: a short, **read-only** exercise. It lists what your project contains, so that you can tell the two kinds of names apart. It changes nothing.

You can read Part B without doing Part A, and you do not need to run any script to learn from this page.

## Two Ways a Model Reaches Your Code

A few words that this guide uses:

| Word | What it means here |
|---|---|
| **deployment** | a named, ready-to-use copy of a model inside the Foundry resource of your project. Your code uses the deployment's *name*, which someone chose, and not the model's own name |
| **connection** | a link stored in your project to something outside it, for example a model that is already deployed in another Foundry resource, in an Azure OpenAI resource or behind a gateway. The project keeps the address and the sign-in details, so your code does not |
| **scope** | who can use a connection: only one project (*project scope*), or every project in the same resource (*resource scope*) |
| **backend** | the service that really runs the model behind a name |
| **gateway** | a service in front of one or more backends that gives them a single address. Azure API Management is one example |
| **alias** | a name that a gateway gives to a model it routes to. Behind an alias, the gateway decides which backend answers |
| **managed identity** | an identity that Azure gives to your project, so that it can call other Azure services without a password or a key |
| **read-only** | reads information and changes nothing |

This extra teaches two paths, side by side:

| | Native deployment | Project connection |
|---|---|---|
| What it is | a model deployed in the Foundry resource of your project | a link to a model that is already deployed somewhere else |
| What you set in `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. For a gateway, `<model-name>` is the alias that was selected for the connection |
| `01_first_response.py` | looks the deployment up (read-only), prints its model, version and deployment type, then asks one question | prints a note, skips the lookup and still asks the question. If the service refuses it, the script stops with that answer |
| `03_prompt_agent.py` and `04_agent_framework.py` | store the name in the agent and read it back: "uses the model deployment '...'" | store the reference and read it back: "uses the project connection '...' (model '...')" |
| Who owns the model's whole life | the owner of your Foundry resource | the owner of the destination, who may be another person or team |
| What can change without you touching anything | quota and the model's retirement date | those two, plus a rotated key, a withdrawn permission, a deleted deployment, or an alias that now points to another model |

Learn calls the second path a *connected model* (it used to say *admin-connected model*). Other kinds of connections exist, such as a connection to a search service, and they have nothing to do with this guide.

## Part A: Instructor Guide

Read this part before you tell a class to use a connection. If you only want the native path, skip to Part B.

### A1. Start With the Native Deployment

Use a native deployment unless you have a reason not to. A connection is worth the extra work when the model you need is *already* deployed somewhere else, for example in an Azure OpenAI resource that your organisation already runs, or behind a gateway that your organisation controls. A native deployment is simpler, and you control its whole life.

### A2. Create the Connection (Instructors Only)

**A learner script must never create or change a connection**, and a classroom notebook must never configure shared infrastructure. Connections belong to the people who run the project and the destination. Create one in the Foundry portal (menu names move, so follow the Learn page in the References if yours differ):

1. Sign in at <https://ai.azure.com> and make sure the **New Foundry** toggle is on.
2. Open your project and choose **Connections**. (**Models > Connections** shows the model connections.)
3. Choose **Add connection**, then **Model**.
4. Choose the source. For a class, **Microsoft Foundry**, **Azure OpenAI** and **AI Gateway** are the sources this guide covers. The **OpenAI** source (an OpenAI-compatible address plus a key) and the **Serverless Model (preview)** source are not defaults here.
5. Choose the **minimum scope**. Use *project scope*, so that only the class's project can use the connection. A *resource-scope* connection is available to every project in that resource, which may include other classes.
6. Select **only the models or aliases that the class needs.** Learn asks for "at least one model or alias that supports your agent's protocol and tools". For this extra that means the Responses protocol and tool (function) calling.
7. Grant your project's managed identity access to the destination. Ask the destination's owner for the **least-privilege role that only allows calling the model**, never Owner or Contributor. The Learn page does not name a role for this step, so this guide does not either.

If you have a choice, prefer Microsoft Entra ID (the project's managed identity) over a key. A key bypasses the role checks and is one more secret to protect. If the connection holds a key, leave it where it is: do not copy it into a script, a notebook, a `.env` file or this repository.

### A3. Decide Whether to Accept It

Check each row. If any check fails, **reject the connection**.

| Check | Reject it when | How you find out |
|---|---|---|
| Scope | it is wider than the class (a resource-scope connection that other projects in the resource can use), or it sits in a different project from the learners' project | the portal shows the scope. Open the connection from the learners' project |
| Target | the project cannot reach the destination, or the destination's owner has not granted the managed identity access | the test prompt in A4 fails with a sign-in, permission or not-found answer. Do not "fix" it with a key you were not given |
| Protocol | the selected model or alias does not support the **Responses** protocol that the labs use, or does not support tool calling | Learn's own check: send a basic prompt, then test tool calling (A4). For a gateway, the base URL ends in `/openai/v1`, with no deployment name in the path and no `api-version` |
| Backend | you cannot name the real model, version and region behind it, or its owner will not keep it available for at least six months after the class | ask the destination's owner in writing. An alias, or a key that gets rotated, can change what answers without any change in your project |
| Routing | the gateway chooses the backend for you (opaque routing) or falls back to another model when one fails | ask for the routing rules. If any backend you cannot prove is possible, reject it |
| Grader | a **model-based grader** (a model that scores another model's answers) that you add to the evaluation exercise is itself reached through a connection that fails these checks | this extra's own score is plain Python (an exact match) and needs no grader. If you add one, it must stay available for the same six months as the model it grades |
| Features | a lab step needs agent memory, guardrails, Foundry IQ, agent optimisation, synthetic data generation, real-time audio or a vision decision model | Learn lists these as not supported with connected models. Keep them out of the class |

> **A successful connection alone is not model approval.** A connection shows that your project can reach something. It does not tell you which model answers, whether that model will still exist in six months, who pays for it or which quota applies. This guide did not verify how a connected model is billed, so ask the destination's owner.

### A4. Test One Prompt, Then the Tool, Separately

Set the two environment variables as in [README.md](README.md), step 3, but use the connection reference as the model:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Look at the output in two separate parts:

1. **One prompt.** The line `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` shows that the agent stored your reference and the project gave it back. The next lines show the labelled question, for example `The agent answered 'setup', which counts as: setup`. That is one prompt answered through the connection.
2. **The tool contract.** The lines `Tool call: lookup_lesson(...)` and `The answer contains the lesson path the tool returned: yes` show that the model asked for the function, your code checked the arguments and ran it, and the model used the result. A model can answer a plain prompt and still fail at tool calls, so this is a separate check.

If either part fails, the connection is not ready for the class. The script sends about three model requests. Learn also suggests the Agent Playground in the portal for the same two checks.

### A5. When Something Fails, Stop

The scripts print one short message and stop. The message ends with "No other model, connection or endpoint was tried." You should do the same: fix the connection, or choose another approved path, and tell the learners. Never:

* point a script at the backend's own address, because that goes around the gateway and everything it enforces;
* copy a key from the destination into a script, a notebook or an environment variable;
* pass a learner's own sign-in token on to a connected model or a gateway (Learn warns about this for tools that act on a user's behalf, and none of the scripts here does it);
* let code quietly try a different model when one fails.

What the real service returns for a deleted or unreachable connection has not been checked. The scripts answer 400, 401, 403, 404 and 429 with a specific hint, and any other HTTP status with "The service answered with HTTP ..." and the same closing sentence.

### A6. Gateways and Bring-Your-Own-Model: Instructor Extensions Only

A gateway, or **bring your own model** (using a model that someone else hosts), is not part of the learner path. If you add one:

* **Prove every backend** the gateway may use: its model, version and region, whether it speaks the Responses protocol and whether it supports tool calling. Reject opaque routing, automatic fallback and any alias that you cannot map to a named backend.
* Send the gateway's full runtime address, never the backend's. For Responses, Learn says to use a base URL that ends in `/openai/v1`, without the deployment name in the path and without `api-version`.
* Keep **Serverless Model** connections, which are in preview, out of the class unless your team has agreed to that risk.
* Do not build lab steps on a feature that connected models do not support (see the last row of A3).

### A7. What to Write Down

Keep a short record **outside the repository**: the date, the project's name (not its endpoint), the connection's name, source and scope, the destination's owner, the backend model, version and region *as the owner states them*, the retirement date, the protocol you tested, the output of `03_prompt_agent.py`, and what you did not check. Never record keys, tokens, endpoints, tenant or subscription IDs, or learners' real messages.

## Part B: Learner Exercise (Read-Only)

In this exercise you list what your project contains, and work out which models are *native* and which come through a *connection*. You need the setup from [README.md](README.md), steps 1 to 3 (the packages, the sign-in and the environment variables). This script reads only `FOUNDRY_PROJECT_ENDPOINT`, so it works even before you have chosen a deployment.

### B1. Save the Script

Save this as `list_models.py` in this folder, next to `foundry_common.py`:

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

What the script does, in words: it signs in with `DefaultAzureCredential` (your `az login` session), opens your project, and makes two **read** requests, one for deployments and one for connections. Each list sits in its own `try`, so if one list is not allowed, you still see the other. It prints the names and types of the connections and *nothing else about them*: the address, the credentials and the metadata of a connection can hold secrets, and the script never asks the service for credentials.

We ran this script once against a real project. It sent two `GET` requests and printed both lists. The offline tests also run it against a fake service and check that it sends only `GET` requests and never prints a secret.

### B2. Run It

```powershell
python list_models.py
```

The output below comes from the offline fake in `tests/`. The names are made up for the test and are not from a real project. In our live run, the real list had the same columns: one native deployment with its model, version and `GlobalStandard` type, and an empty connections list.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Read the Output

* **name** is what your code puts in `FOUNDRY_MODEL_DEPLOYMENT` for a native deployment.
* **model** and **version** are what your project says is behind that name. `not reported` means that the project did not say, which is not the same as "nothing".
* **deployment type** says how the deployment is hosted and billed. `Standard` and `GlobalStandard` are examples.
* **connection** is `none (native)` for a native deployment. A name means that the deployment comes through that connection.
* **Connections** show only a name and a type. The list does not show which models a connection exposes. Ask your instructor, or open **Models > Connections** in the portal.

Two results are valid and not mistakes:

* `could not list: Sign-in or permission problem ...` means that your role may not read that list. Write "not allowed" in the table below and move on. (Both lists worked in our live run, but the account held broader roles than Foundry User, so which roles may list deployments or connections is UNVERIFIED.)
* An empty connections list means that your project has no connections.

Every service error that these scripts explain ends with the sentence `No other model, connection or endpoint was tried.` Some of those messages mention `FOUNDRY_MODEL_DEPLOYMENT`, which this script does not use. Ignore that part here.

### B4. Fill In the Table and Answer

Copy this table and fill in one row for each deployment you saw:

| Name | Native or connected? | What I would put in `FOUNDRY_MODEL_DEPLOYMENT` | Who owns the model? |
|---|---|---|---|
| | | | |

Then answer in your own words:

1. Which deployments are native, and how can you tell?
2. Does any deployment name a connection? What does that tell you about where its model runs?
3. For each of the two paths, which exact string would you set in `FOUNDRY_MODEL_DEPLOYMENT`, and where would you get each part?
4. Who owns the model behind a connection? Name two things that owner could do that you would not notice from your side.

### B5. Predict, Do Not Run

You set `FOUNDRY_MODEL_DEPLOYMENT` to a connection reference and then run `01_first_response.py`. What does the script print *before* it sends the prompt? Which request does it **not** send? What happens if the service refuses the reference? Write your prediction down, then check it against the answer key.

### Answer Key for Instructors

| Question | Answer |
|---|---|
| B4.1 | The rows where the connection column says `none (native)` |
| B4.2 | A named connection means that the deployment comes through that connection, so the model runs in the destination, not in your resource. An empty result proves nothing: we have not verified that the service lists connected models this way |
| B4.3 | Native: `<your-deployment-name>`. Connection: `<connection-name>/<model-name>`. The model name, or the gateway's alias, comes from the instructor or from **Models > Connections** in the portal, because the listing does not show it |
| B4.4 | The owner of the destination. They could delete the deployment, rotate a key, withdraw the project's access, move an alias to another model or retire the model. A refused request shows up as an error, but an alias that silently points at another model does not, which is why A3 asks for the backend in writing |
| B5 | It prints the note "`FOUNDRY_MODEL_DEPLOYMENT` looks like a project connection ('<connection-name>/<model-name>'), not a deployment name, so this script does not look it up ...". It sends **no** deployment lookup. It then sends the prompt with the reference as the model. If the service refuses it, the script prints the explained error and stops, and says that no other model, connection or endpoint was tried. In our live run, an invented reference was refused with HTTP 400 (connection not found), which shows that the service reads the part before the slash as a connection name. A real connection was not tested |

## What This Guide Did Not Verify

| Not verified | Why it matters |
|---|---|
| That the Responses route on the project endpoint accepts a real `<connection-name>/<model-name>` when you call it directly (`01_first_response.py`) | our project had no connection. An invented reference was read as a connection name and refused (HTTP 400), both on this direct route and when an agent was invoked (`03_prompt_agent.py`). `03_prompt_agent.py` and `04_agent_framework.py` store the reference in an agent, which is the documented use |
| That a deployment that comes through a connection reports its connection name in the list | the SDK has a `connection_name` field, but the real list that we saw had no connected deployment |
| The real status code for a deleted or unreachable connection | an invented connection gave HTTP 400. For a real connection that was deleted or cannot be reached, the scripts handle it safely, but the exact hint may differ |
| Which roles may list deployments and connections | Part B may show `could not list` |
| How usage on a connected model is billed, and which quota applies | ask the destination's owner |
| Which role the destination must grant to the project's managed identity | the Learn page does not name one |

## References

* [Connected models for agents (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Role-based access control for Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Model retirement schedule (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Which SDK and endpoint to use (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Back to the extra's README](README.md)
