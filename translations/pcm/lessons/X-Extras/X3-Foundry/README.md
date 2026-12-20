# Use Microsoft Foundry for Cloud (Extra wey no compulsory)

> **We don check am live against one Foundry project wey get GlobalStandard gpt-5.4-mini deployment, 2026-12-11**, wey get native deployment only. **We never check am live:** project connections, other models, Foundry User as the only role, HTTP 429 limits, wrong tool arguments, and any system wey no be Windows with Python 3.13 (see [Wetín We Test, and Wetín We No Test](#what-we-tested-and-what-we-did-not)).
>
> **You need Azure subscription for this extra, and e fit cost money** (see [Cost](#cost)). If you no get subscription, start with [Foundry Local](../X2-FoundryLocal/README.md), wey dey run model for your own computer without account.

Welcome! For most of this course, your code dey run for your own computer. This optional extra show wetín dey change when the model dey run for the **cloud**, inside **Microsoft Foundry project** wey you or your instructor get. You go send your first request, learn how models dey reach project, create and call small **prompt agent**, then run the same 20 labelling questions through two routes of **Microsoft Agent Framework**, make you fit compare the routes with one fixed rubric.

None of the other lessons depend on this one, so you fit skip am now and come back anytime you like.

| Part | File | Wetín you go do |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Find out which model dey behind your deployment name, then send one short, made-up prompt |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Learn the two ways model dey reach project, and list wetín your project get (read-only) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Create prompt agent with version number and temporary name, call am, then delete am |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Run the same questions and rubric through two Agent Framework routes, then compare them |
| 5 (optional) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Run the same questions with and without small text-only **agent skill**, then see when model load am |

## Wetín You Go Learn

* Wetín Foundry project, project endpoint and model deployment mean
* How to sign in with Microsoft Entra ID instead of API key, and the role wey you need
* How to send request to Responses API with Azure AI Projects SDK, and how to check the real model wey dey behind deployment name
* The difference between native deployment and project connection to model wey dey another resource
* How to create, call and delete prompt agent wey get version number
* How application-owned agent different from service-managed one, using the same task and rubric
* How to score answers with fixed rubric, report the denominator, and check one error by hand
* Wetín agent skill be, how e reach model step by step, and how to check skill before you trust am (optional part 5)
* How much first request, agent run and complete lesson fit cost before you run them

## Wetín Microsoft Foundry Be?

**Microsoft Foundry** na Microsoft cloud platform for building AI apps and agents. You go arrange your work inside **project**. Project hold your **model deployments**, your agents and connections to other resources, and e get one web address wey dem call **project endpoint**. Your code go sign in with **Microsoft Entra ID**, the sign-in service wey dey protect your Azure account, and the service decide wetín your account fit do through **role**.

Some words wey this extra dey use:

| Word | Wetín e mean here |
|---|---|
| Foundry project | workspace inside your Azure subscription wey hold your deployments, agents and connections |
| project endpoint | the web address for your project, in this format `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. E no be secret, but no post am publicly |
| model deployment | named copy of model wey your project fit call. Whoever create am choose the name, so deployment name na nickname, e no prove which model e be |
| Responses API | the request format wey the scripts dey use to send prompt and get answer. For project endpoint, e dey compatible with OpenAI Responses API |
| Microsoft Entra ID | Microsoft sign-in service. You go sign in once with `az login`, and the scripts go reuse that sign-in. No API key dey involved |
| role | set of permissions for Azure. The role wey give only the permissions wey this extra need na **Foundry User** (see [The Role Wey You Need](#the-role-you-need-foundry-user)) |
| token | small piece of text, roughly short word or part of word. Models dey read and write tokens, and service dey usually charge by token |
| prompt agent | model, instructions and optional tools wey dem save for your project under name and version number |
| tool | ordinary function wey model fit *ask* your code to run. Here na read-only lookup for one course lesson |
| Microsoft Agent Framework | Microsoft open-source library for building agents with Python and .NET. This extra dey use the Python package |

Foundry don change name over time. Older pages and screenshots fit show *Azure AI Foundry* or *Azure AI Studio*, and dem don change the roles’ names too. Foundry portal get **New Foundry** toggle. Make sure say e dey on, because the steps below dey talk about the new portal.

## Foundry Local or Hosted Foundry Project?

Both options use the word *Foundry*, but dem no be the same thing. Foundry Local dey run model for your computer. Hosted Foundry project dey run am for cloud.

| | Foundry Local ([the other extra](../X2-FoundryLocal/README.md)) | Hosted Foundry project (this extra) |
|---|---|---|
| Where model dey run | for your own computer | for cloud, inside the Azure region wey your deployment dey |
| Wetín you need | no account, key or payment | Azure subscription, Foundry project, model deployment and role |
| Cost | nothing for the service. E dey use your computer processor and disk | dem dey usually charge by token, so every run cost something |
| Sign-in | nothing | Microsoft Entra ID (`az login`) |
| Which model | the one wey you choose and download | the one wey dey behind your deployment name. Name no be identity, so script 01 go read am back |
| Where your text dey go | dem dey process prompts and answers for your computer | dem dey send your prompts to the service. Use made-up data or data wey people agree to use only |
| Who dey keep the model available | you, as file for your disk | the service and the person wey own the deployment. Dem dey retire models according to published schedule |
| Wetín fit go wrong | big download, slow computer | sign-in or role wahala, quota limits (HTTP 429), deployment wey no dey there or dem don retire, unexpected bill |
| Good for | learning without account | shared class project, agents wey service dey store for you, and practising habits wey real projects need |

If all this na new to you, do the [Foundry Local extra](../X2-FoundryLocal/README.md) first. Na the first step: e no need subscription, and e go teach you scoring ideas wey this extra dey use again.

You fit also call hosted model directly through the address of the Azure resource wey contain am, without project. That option no get agents, evaluations or Foundry platform tools, so this extra no use am, and we never test am.

## Who Own Wetín?

Script 01 na the simplest case: your code dey send prompt straight to deployment for your project, and nothing dey save apart from the response (see [Cost](#cost)). Scripts 03 and 04 add *agents*, and the word *agent* fit mean two different things. Read this table before you run script 04:

| | Route 1: application-owned (`Agent` + `FoundryChatClient`) | Route 2: service-managed (`FoundryAgent`) |
|---|---|---|
| Wetín e be | an `Agent` object wey dey inside your Python process and dey call your deployment | client for agent wey dey stored in your project and tie to name and version number |
| Who own the instructions and rubric | your script | the stored agent version (script 04 dey create temporary one from the same text) |
| Who dey declare the tool | your script | the stored agent version |
| Who dey run the function | your script | your script. The service no dey run `lookup_lesson`; e dey ask your code make e run am |
| Which model | the deployment wey dem name for `FOUNDRY_MODEL_DEPLOYMENT` | the model (or connection) wey dem store inside the agent version. Agent Framework no dey take model setting for this route |
| Wetín dey stored for your project | responses, wey dey stay for 30 days by default | the agent and im versions, plus responses |
| Wetín you need clean up | nothing wey you create by hand | the temporary agent. The scripts dey delete am inside `finally` block |
| Wetín you dey pay for | model tokens | model tokens (dem dey charge for agent run based on im model calls plus any tools; this extra no use service-side tool) |

* **Each question dey start fresh** for both routes. Inside each question, the follow-up request after tool call dey refer to the previous response by im ID: both routes dey send `previous_response_id` for that follow-up. Our live test confirm say real service dey accept this follow-up for script 03 and for both routes of script 04.
* An `Agent` wey dey inside your Python process **no be** agent wey Foundry dey host. Hosting agent, and building systems with plenty agents, no dey inside this extra.
* The scripts no dey use old Assistants API (threads and runs) and no preview-only feature.

## Before You Start

For class, your instructor dey usually prepare the project, deployment and role. If you dey work alone, Microsoft's [quickstart for setting up Foundry resources](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) show you how.

| Wetín you need | Details |
|---|---|
| Azure subscription | your own, your school one or your instructor one. This extra fit cost money, so read [Cost](#cost) first |
| Foundry project | wey dem create for Foundry portal at [ai.azure.com](https://ai.azure.com) with the **New Foundry** toggle on. You need the project endpoint |
| Model deployment inside that project | deployment wey get model wey support Responses API and tool calling, for region wey you get quota. This extra no recommend model: ask your instructor which deployment to use. E suppose still dey available for at least six months after your class, so check the date wey dem go retire am |
| Microsoft Entra sign-in | Azure CLI, signed in with `az login` ([install am](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Role | **Foundry User** for your project or im Foundry resource (see below) |
| Python | 3.11 to 3.14. The scripts go stop with message if the version no dey inside this range. Our live test use Python 3.13.14 for Windows. Our offline tests pass for Windows with Python 3.11, 3.12, 3.13 and 3.14 |
| Disk space | about 110 MB for the Python packages |
| Time | we measure am once for Windows, so e no be promise: script 01 take about 10 seconds, script 03 about 24 (creating the agent take about 11 of those seconds), script 04 with `--limit 5` about 36, and the full script 04 about 78. Sign-in fit add about one second as the sign-in library try other credential sources before e use your `az login` session. The first time each script start fit take longer because Python dey load big packages (30 to 60 seconds for some of our offline tests on busy Windows computer) |

If you never set up Python for the course, start with [How to run the code](../../0-course-setup/how-to-run.md).

### The Role Wey You Need: Foundry User

**Foundry User** na the role with the fewest permissions wey Microsoft Learn recommend for people wey dey build and test agents and use deployed models. Ask for am, no ask for Owner or Contributor. **We never verify say Foundry User dey enough (NOT VERIFIED):** the account wey we use for our live test also get roles with more permissions, so the test no show wetín Foundry User alone fit do.

* **Name:** Dem call Foundry User **Azure AI User** until Microsoft change the Foundry roles’ names. The permissions no change. Older pages, and some places for the portal, fit still show the old name as the change dey roll out.
* **Scope:** Microsoft role page talk say make dem assign am for the **Foundry resource**, and the SDK overview talk say make dem assign am for the **Foundry project**. Ask make dem assign am for the project, and if sign-in or calls still no work, ask make dem assign am for the resource. We never verify which scope dey enough for every call for this extra.
* **Wetin e no fit do:** create projects or accounts, manage model deployments, or publish agents. This extra no need any of those things.
* **The read-only lookups:** scripts 01 and 04 dey read the details of your deployment, and part 2 dey list deployments and connections. These lookups work for our live run, but the account get broader roles, so we never verify whether Foundry User alone fit read them. If lookup no gree, the script go talk say the model identity na `UNVERIFIED` and e go continue with the deployment wey you name. E no go ever switch to another one.
* **Who go grant am:** an owner of the project or the resource. For Foundry portal, an owner go open **Manage**, then **Project details**, then **Users**, then **Add user**.
* **For scripts:** Microsoft Learn advise make you use role definition ID instead of the name while the rename dey roll out. This extra no assign any role for code, so e no need either one.

The scripts no dey ever use API key. Keys dey skip the role checks, so na only Microsoft Entra ID we dey use. The [role page](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) get the details.

### Region and Quota

Deployment dey live for one Azure region, and no be every model dey available for every region. Every deployment dey use some **quota**: na limit wey dem set per subscription, per region and per model, and dem dey measure am in tokens per minute. If plenty learners share one deployment, or you run script 04 several times one after another, the service fit answer **HTTP 429** (too many requests). Then the script go talk say "Rate or quota limit (HTTP 429)". Wait one minute and run am again, or ask your instructor for more quota. For smaller run, use `python 04_agent_framework.py --limit 5`. To view quota, you fit need another role, so ask your instructor.

Read more for Microsoft's pages about [quotas](https://learn.microsoft.com/azure/foundry/how-to/quota) and [region availability](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Cost

> **To run these scripts no be free.** We measure request counts and tokens once, for live run, but we no quote prices and we no fit tell you how much money e cost. Use this section to estimate am before you run anything.

* Standard deployment types dey charge **per token**: the tokens wey dey your prompt plus the tokens for the answer. One *provisioned* deployment type dey charge for reserved capacity by the hour, whether e handle requests or not. Script 01 dey print your deployment type.
* Dem dey charge for agent run based on the model calls, plus any tools wey the service run. This extra no use any service-side tool.
* We no dey quote prices, because dem depend on the model, region and deployment type. Use Microsoft's [guide to estimating costs](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) with your own price list.

| Script | Requests wey e send (at least) | Among them, model calls (at least) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| the listing for part 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (all 20 questions) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (all 20 questions) | 41 | 40 |

*Requests* include the read-only lookups and the create and delete calls for an agent. *Model calls* na the Responses requests wey dey use tokens. The counts na **minimums**: dem assume say the model go call the tool once, for the tool question, and no go ever call am for labelling question. If e call the tool more times, the script go send more requests, up to one fixed limit. For our live run, full script 04 send 49 requests, and 45 of them na model calls, because for Route 2 the model call the tool for one labelling question. For script 05, the minimum na one deployment lookup plus one model call for every question for each of the two runs. Every time the model load the skill or read one of its files, run B go send one extra model call (up to 3 extra for each question), and each of those calls dey repeat the skill text, so the input tokens go increase. For our one live run, `--limit 5` make 13 model calls (5 for run A and 8 for run B), and run B read 6,706 input tokens compared with 624 for run A.

One full run of script 04 dey use about 10,000 to 15,000 tokens. Na rough estimate based on the size of the prompts. Our one live run measure about 12,400 tokens for both routes together. Script 04 go print the real totals when e finish.

* Cost data fit take 8 to 24 hours before e show for Azure. Budget for Azure Cost Management dey send alerts, but e no dey stop spending. See [Manage costs](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Delete wetin you no need again (see [Step 9](#step-9-clean-up)).

## Steps

Run every command from this folder (`lessons/X-Extras/X3-Foundry`), for the same terminal window.

### Step 1: Create virtual environment and install the packages

One **virtual environment** na private folder for Python packages. If you use one, these packages no go mix with the course `ai4beg` environment.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS or Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` dey lock the exact versions wey we test. Newer releases dey available, but we never test them. If you upgrade, run the offline tests first (see [Run the Offline Tests](#run-the-offline-tests)).

### Step 2: Sign in

```text
az login
```

Browser window go open. Choose the account wey get the **Foundry User** role. If you dey belong to plenty tenants (organisations), add `--tenant <your-tenant-id>` to choose the correct one.

The scripts dey use `DefaultAzureCredential`, wey dey look for sign-in on your computer, including your `az login` session. E go try several sources one after another, and the first one na some `AZURE_` environment variables. If you set those variables for other work, e fit sign you in as that identity instead. If permission error surprise you, remove those variables from this terminal, and run `az account show` to see which account `az login` dey use.

### Step 3: Set two environment variables

An **environment variable** na named setting wey your terminal dey pass to the programs wey you start from am. The scripts dey read their settings from these two:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS or Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Replace every placeholder, including the angle brackets.

* **`FOUNDRY_PROJECT_ENDPOINT`:** open [ai.azure.com](https://ai.azure.com) with the **New Foundry** toggle on, choose your project, and copy the project endpoint from the project's welcome page. Some pages dey call that page *Home* or *Overview*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** the *name* of the deployment, no be the model name. Check under **Build**, then **Models** (some pages dey call am **Build**, then **Deployments**). Menu names dey change, so if you no fit find am, ask your instructor.

Na these two settings only the scripts dey read. The sign-in library dey also read its own `AZURE_` variables (see Step 2). The scripts no dey read any `.env` file, and neither setting get default. Na so we plan am: script no fit ever use model wey you no choose. If setting no dey, the script go stop and tell you. No put keys for these variables, and no commit them. You must set them again for every new terminal window.

### Step 4: Send your first response

```text
python 01_first_response.py
```

The script dey do two things:

1. E **look up** your deployment (read-only) and print wetin your project talk say dey behind the name: the publisher, model, its version, the deployment type and the capabilities. Deployment name na just nickname, so read this report before you trust any answer. The report no fit show the cloud, region or upgrade policy: check those for the portal, and check the model [retirement date](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. E dey send one short prompt wey we make up ("Explain what a perceptron is in one sentence.") with `responses.create`, and print the answer, the name wey the service report for the `Model:` line (for our live run na the deployment name, so read the deployment report above am to know the real model), the latency and the token counts. The latency include your first sign-in.

Cost: 2 requests, 1 model call. If lookup no gree, the script go talk say the model identity na **UNVERIFIED** and send the prompt to the deployment wey you name. E no go ever try another deployment.

### Step 5: Read about model connections (optional)

Open [`02_model_connections.md`](02_model_connections.md). Part A na guide for instructor wey dey set up connection. Part B na read-only exercise for learners: you go copy one short script into `list_models.py` and run am to list the deployments and connections for your project (names, models and types only, never addresses or keys).

```text
python list_models.py
```

Cost: 2 requests, no model calls.

### Step 6: Create, call and delete prompt agent

```text
python 03_prompt_agent.py
```

The script dey create prompt agent with unique, disposable name (`ai4beg-disposable-` followed by 12 random characters), read the saved version again to show which model (or connection) e dey use, ask am one labelling question and one tool question, then delete the agent inside one `finally` block, so cleanup go run even if something fail. Cost: 6 requests, 3 model calls. For our live run, e take about 11 seconds to create the agent, so no stop the script while e dey wait.

### Step 7: Compare the two Agent Framework routes

Try small run first, then run the full one:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` dey ask only the first N questions out of 20. Both routes get the same questions, same instructions and same scorer, so any difference dey come from who own the agent (see [Who Owns What?](#who-owns-what)). Route 2 dey create one disposable agent, pinned by name and version, and delete am at the end. If the model or connection wey you name no dey available, or anything else fail, the script go stop and show clear message. E no go fall back to another model.

The script dey also check the tool path. The tool, `lookup_lesson`, dey accept only string wey get 1 to 60 characters, and e no go pass arguments wey no fit the function to the function.

### Step 8: Run the same questions with and without agent skill (optional)

```text
python 05_agent_skill.py --limit 5
```

An **agent skill** na folder wey get file named `SKILL.md`: one short description for the top, and instructions underneath. The format na open specification (the Agent Skills specification, wey link from the Agent Framework page under [References](#references)), and Microsoft Agent Framework dey read this kind folder from your own disk. The skill for this folder na [`skills/support-triage/`](skills/support-triage/SKILL.md): plain text wey get tie-breaker advice for the five labels. The script dey print each step:

1. **Discover.** Your code dey read the folder. The model go only hear the skill name and description.
2. **Load.** When question fit, the model go ask for the skill by name (the `load_skill` tool). Your code go return the text of `SKILL.md`. Your code dey run the tool, no be the service.
3. **Read more.** The model fit ask for one extra file inside the folder (the `read_skill_resource` tool).

Run A dey use the course rubric alone. Run B dey use the same rubric, same questions and same scorer, plus the skill. The script dey print both scores with their denominators, how many questions make the model load the skill, and the extra requests and tokens wey the skill cost. Model fit no load the skill at all, and the script go talk so if that one happen. **One run of 5 or 20 questions no fit show whether skill dey help**, and skill dey add tokens and requests.

**Nothing dey stored for your project.** Route 1 na the application wey own am, so the skill dey inside your Python process and the script no dey create agent, skill, or any other object for the project. Nothing dey wey you need delete. This extra no dey use Foundry service-side skills feature, wey Microsoft Learn describe as preview; the skills support wey we dey use here dey inside the stable `agent-framework-core` package wey you don install already, so `requirements.txt` no change.

The script dey run the offline review below on the folder before e send any request, and e dey stop if the skill fail am.

#### Review Skill Before You Use Am

Skill na text wey model go follow, so treat am like code wey you download. Use skills only from sources wey you trust, and read every file. Agent Framework documentation give the same advice. The checklist wey `skill_review.py` dey apply by itself:

* The folder name match `name` inside `SKILL.md` (small letters, numbers and single hyphens, up to 64 characters), and the `description` dey present and get up to 1024 characters.
* Na only fields wey dey for Agent Skills specification dey show. `allowed-tools`, wey dey approve tools before time, no dey allowed.
* Na only `.md` and `.txt` files, maximum 10 files, 8,000 bytes each and 20,000 bytes total. No scripts, hidden files, links or strange bytes.
* No web addresses and no code blocks. Skill wey get text only no get either one.
* No wording wey dey try take over from the application, like "ignore the previous instructions" or "reveal your instructions".
* Every file wey `SKILL.md` names dey exist.

After that **you** read the text: e only talk wetin the description talk? E dey ask the model to do, hide or send anything? Script no fit judge that. The script dey turn off confirmation prompts for the two read-only skill tools, and that one okay only for folder wey don pass this review. Skill wey get scripts go need the prompts on, and this extra no get any.

### Step 9: Clean up

* Scripts 03 and 04 dey delete the agent wey dem create. Script 05 no dey create anything for your project. Still, open your project's agent list for Foundry portal, find names wey start with `ai4beg-disposable-`, and delete any one wey remain. If you no fit find the list, ask your instructor.
* Microsoft Learn talk say dem dey keep response data for 30 days by default, and the scripts no dey delete am. You fit [delete response wey dem store with its ID](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* If you create resource group only for this lesson, ask the owner make e delete am; that one go remove everything inside. Do this only when nothing else dey there, because deleting resource group dey also delete the deployments inside am.
* Close the terminal window to remove the environment variables from inside am.

## How to Read the Output

Scripts 01, 03, 04 and 05 each dey print one **Live-validated** line first (e dey talk wetin dem run live and wetin dem no run). After that:

* **The deployment report** (script 01, and the beginning of script 04) dey show the publisher, model, version, deployment type and capabilities. If e talk say **UNVERIFIED**, dem never confirm the model identity: check the deployment for the portal and write down wetin you see.
* **`Score: N of M correct; ...`** dey always show the denominator. One **confusion table** go follow. Each row na the label we expect, and each column na wetin the model talk, so any number wey no dey for the diagonal na mistake.
* **`Review one error by hand`** dey name the first wrong answer, so you fit read am (see [Evaluation exercise](#evaluation-exercise)).
* **`Usage`:** for script 03, *calls* dey count model requests. For script 04, *questions* dey count agent runs, including the tool question, so e pass the number of labelled questions by one. The tokens cover every request, including the extra request after tool call.
* **`Tool check`** dey show the arguments wey the model send, the result, and one last line wey talk say `The answer contains the lesson path the tool returned: yes` or `no`. One `no` fit mean say the model never call the tool, or say e ignore the result.
* **`Side by side`** (script 04) dey put the two routes side by side: the score, answers wey no be label, average latency, tokens and the tool line.
* For Route 2, Agent Framework dey log one notice say dem no dey send tool declarations with agent request. Na wetin suppose happen: the version wey dem store don declare the tool already, and na only the call your code dey run.
* **Script 05** dey print, for every run, the score with its denominator, the usage and `Model calls counted from the responses`, wey dem read from the responses, no be estimate. Run B dey add `The model loaded the skill for N of M questions` and the skill tool calls, like `load_skill(support-triage)`. If e talk say `The model never called a skill tool`, the skill no affect that run. The side-by-side table dey show the cost of the skill in model calls and tokens.

## Evaluation exercise

Script 04 na small evaluation too. You dey measure how well each route dey label questions, and you dey practise how to report the result honestly. The questions na the fixed set of 20 made-up ones inside [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), four for each label: `setup`, `notebook`, `concept`, `ethics` and `other`. Na the same file wey dey for Foundry Local extra, so you fit compare the two later.

1. **Make prediction first.** Before you run script 04, write down how many out of the 20 questions you expect each route to answer correct, and which label you think go cause confusion pass.
2. **Run am.** Run `python 04_agent_framework.py --limit 5`, then run everything.
3. **Read the rubric.** Na plain Python dey calculate the score, and no model dey involved. E dey take the model answer, make am lower case, keep only the first word (letters only), and compare am with the **gold label**, the answer we decide say correct before any model see the question. If the word no dey among the five labels, or the answer empty, e go count as `invalid`. If na another label, na wrong answer.
4. **Write the denominator.** Report am as "N out of 20", no be percentage by itself. If you use `--limit`, N go smaller.
5. **Read the confusion table.** Find the biggest number wey no dey for the diagonal.
6. **Check one error yourself.** Script 04 dey print the first wrong answer for each route, if one dey. Decide whether na *model error*, one *label wey person fit argue about* (person fit also choose the model label), or na *scorer problem*. For example, the answer "I think this is a setup question" get score `invalid` because the first word na "i". The model fit dey correct, but the scorer no dey bend.
7. **Check latency and usage.** Compare the average latency and tokens for the two routes. The first call include your sign-in, and the tool question dey cost one extra request, so read these numbers with care. Tool fit also pull model away from the labelling work: for our live run, dem score one Route 2 answer as `invalid` because the model call `lookup_lesson` for a labelling question and answer with lesson path instead of label.
8. **Write am down.** Record the score with its denominator, the model and version from the deployment report, the deployment type, the date, and any change wey you make to the instructions. No write score wey your own run no print. This README no get any score, and na by choice.

Remember two limits. Difference of one or two answers between the routes no show which route better: 20 questions no plenty, and model fit answer different each time. The scripts no dey turn on tracing or service-side evaluation too. Foundry get both. If your instructor want make you try dem, use made-up data or data wey people agree to share, remove personal details first, and keep the run small. No use model as the grader here, because we want score wey you fit check yourself.

Optional exercises:

* Run the full script two times without any changes. Did the scores change? Wetin that one tell you about one run?
* Before you run am, estimate the tokens and cost from the [Cost](#cost) table and your price list. One day later, compare your estimate with Azure Cost Management.
* Add keyword to one lesson inside `LESSONS` inside `foundry_common.py`, so `lookup_lesson` fit find topic wey you care about. Then run the offline tests.

## Responsible Use

* **Your text dey comot from your computer.** Prompt dey go to cloud service. Send only made-up text or text wey people agree to share, and no ever send secrets or personal data. The 20 questions here na made-up ones.
* **Score from 20 questions no be benchmark.** Report am with its denominator, model version, deployment type, date and any change wey you make to the instructions.
* **Check the model text, even after tool call.** The tool dey return lesson path from fixed table, but the sentence around am still come from the model.
* **Skill na text wey model dey follow.** Use only skills wey you trust, read every file before you use am, and leave scripts and approval prompts off unless you don review wetin dem go run (see [Review Skill Before You Use Am](#review-a-skill-before-you-use-it)). Skill no dey make answers correct: e fit add tokens, cost and new mistakes too.
* **Tools need guard rails.** `lookup_lesson` dey accept one short string, read fixed table wey dey memory, and no ever touch files or network. Bad arguments no go run am. Give model tool only if you go dey okay to run any arguments wey e send.
* **No secrets inside files.** The scripts dey use Microsoft Entra ID, no be keys. Keep keys, tokens and `.env` files out of git. The project endpoint no be secret, but no post am for public issues.
* **Shared cost and quota.** Everybody wey fit call deployment dey share its quota and bill. Tell your instructor before you run script 04 for class, and delete wetin you create.
* **Least privilege.** Use Foundry User, and no ever share Owner account.
* **Models dey retire.** Deployment wey dey work today fit stop on date wey dem publish. Check the [retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) before you build on top of model.

To learn more about how to build AI responsibly, see the course [AI Ethics lesson](../../7-Ethics/README.md).

## Troubleshooting

When the service answer with error, the scripts dey print short explanation on purpose. Dem no ever print your endpoint, request body or raw error text, and the explanation dey end with "No other model, connection or endpoint was tried."

| Wetin you see | Wetin e mean | Wetin to try |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (or the same thing for `FOUNDRY_MODEL_DEPLOYMENT`) | one setting no dey for this terminal | do [Step 3](#step-3-set-two-environment-variables) for the same window |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | the virtual environment no dey active, or the installation no finish | do am again [Step 1](#step-1-create-a-virtual-environment-and-install-the-packages) and activate the environment for this window |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | your Python dey outside the range we support | create the virtual environment with Python 3.11 to 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 or 403, or e no find sign-in | run `az login`, ask owner make e check your role, and check for extra `AZURE_` variables (Step 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | the endpoint or deployment name no correct | copy both again from the portal. The name na the deployment name, no be the model name |
| `The service rejected the request (HTTP 400). ...` | the deployment fit dey missing, unavailable or no fit work for this call. For our live run, one made-up `<connection-name>/<model-name>` reference get the same answer too | ask your instructor, and check say its model dey work with Responses API and tools |
| `Rate or quota limit (HTTP 429). ...` | the deployment quota don finish | wait one minute and run am again, use `--limit 5`, or ask for more quota |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | the request no get any answer | check your network, any VPN or proxy, and the project endpoint |
| message wey talk say *connection* instead of *deployment* | you set am `FOUNDRY_MODEL_DEPLOYMENT` to a project connection, and e no dey, no dey available, or dem no allow am | read [`02_model_connections.md`](02_model_connections.md). The script go stop and e no go fall back to native deployment |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | the lookup no get any answer wey fit use. HTTP 404 mean say your project no get deployment with that name. HTTP 401 or 403 mean say your account fit no get permission to read deployments | the run go continue. For 404, check the name. For 401 or 403, ask your instructor. Either way, check the deployment for the portal and write wetin you find |
| `Stopped during <stage>.` | script 04 go name the step wey e stop for, then explain the reason as above | fix the reason, then run am again |
| `The skill folder failed the offline review, so no request was sent (N problems)` | script 05 find problem for `skills/support-triage/`, like name wey change, link or script. Dem no send anything go the service | read each problem wey e print, fix the file, or restore am with `git checkout -- skills`. No turn off the checks |
| `The model never called a skill tool, so the skill had no effect on this run.` | the model answer from the rubric alone, and na so e suppose be. Dem offer skill, dem no force am | nothing spoil. Read the score as a run without skill. Try again, or read the question make you see whether e match wetin the skill describe |
| `WARNING: could not delete the disposable agent '<name>' ...` | the cleanup no work, so the agent fit still dey there | delete am for the Foundry portal. Agents wey come from this extra start with `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (script 04) or `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (script 03) | the model answer without the tool | sometimes models dey do this. Run am again and report the result as e be. Model wey no ever call tools no suit this lab |
| `N answers did not end normally: ...` | the service stop some answers early, so the score fit count less than e suppose | read the reason wey e print, then try again |
| Agent Framework dey log notice about tool declarations (Route 2) | na wetin dem expect, see [How to Read the Output](#how-to-read-the-output) | nothing to do |
| PowerShell no allow am to run `Activate.ps1` | dem restrict script execution for your computer | run Python directly from the environment: `.venv\Scripts\python.exe 01_first_response.py` |
| the first start dey slow | the packages big | wait. For some of our offline runs, each start take 30 to 60 seconds for busy Windows computer. For our live run, script 01 take about 10 seconds altogether |

## Wetin We Test, and Wetin We No Test

| Wetin | Status | Details |
|---|---|---|
| The offline tests for `tests/` | **Run am** | all of dem pass for Windows with Python 3.11, 3.12, 3.13 and 3.14: for 3.13.14 inside our lab environment, and for the others inside new virtual environment wey dem create from `requirements.txt`. Dem check the request shapes, the scorer, the tool guard rails, the cleanup and this README against fake service. One test, the dataset comparison with the Foundry Local extra, dey skip if that folder no dey |
| Script 01, the first response | **Run am finish** | one live run against Foundry project with GlobalStandard gpt-5.4-mini deployment, 2026-12-11, using native deployment: 2 requests, 1 model call, about 10 seconds, response status `completed`. The deployment report match the deployment, and the `Model:` line print the deployment name |
| The listing for part 2 of `02_model_connections.md` | **Run am finish** | 2 read-only requests. The deployment list show our deployment with the model, version and type, and the connections list empty. The account get wider roles than Foundry User, so this no show wetin Foundry User alone fit read |
| Script 03, the prompt agent | **Run am finish** | 6 requests, 3 model calls, about 24 seconds (creating the agent take about 11 seconds). The saved version use the deployment, the tool round trip work, dem delete the agent, and later lookup no find any of our agents wey remain |
| Script 04 with `--limit 5` | **Run am (smoke)** | 18 requests, 14 model calls, about 36 seconds. Both routes get 4 correct out of 5 |
| Script 04, all 20 questions | **Run am finish** | 49 requests, 45 model calls (the cost table show minimum amounts), about 78 seconds, about 12,400 tokens. Route 1 get 18 correct out of 20 and Route 2 get 17 out of 20, with one `invalid` answer (see [Evaluation exercise](#evaluation-exercise)). Na only one run be this: the scores no show which route better |
| Script 05 with `--limit 5` | **Run am (smoke)** | one live run for Python 3.13.14 against the same kind of deployment, 2026-12-12, about 32 seconds: 13 model calls (5 for run A, 8 for run B) plus the deployment lookup, and nothing remain for the project's agent list afterwards. The model load the skill for 3 out of 5 questions. Both runs get 4 correct out of 5 and make the same mistake, so this run no show whether the skill help. Run B use 6,706 input tokens compared with 624 for run A. Dem no run script 05 for all 20 questions **no run am** |
| Wrong deployment name or connection reference wey person make up | **Run am** | unknown deployment name give HTTP 404 and the made-up `<connection-name>/<model-name>` reference give HTTP 400 (connection no dey). Scripts 01, 03 and 04 stop with the messages for [Troubleshooting](#troubleshooting). Script 03 still delete its agent, and script 04 no try Route 2 or another model |
| Real project connection, and part A of `02_model_connections.md` | **No run am** | our project no get connection, so dem only try made-up reference |
| Foundry User as the only role | **No verify** | the account wey we use for the live run also get wider roles. Na only Microsoft Learn recommendation show say Foundry User dey enough |
| Malformed tool arguments, live | **No run am** | we no fit make real model send them. The offline tests check say dem no ever run the tool |
| HTTP 429 (quota) | **No run am** | e need deployment wey get low quota |
| Any other model or deployment type | **No run am** | the live run use one deployment |
| The lifecycle check for the model we use for our live run | **Reject am** | on 2026-12-11, the course lifecycle check (`etc/model-preflight`) reject this deployment as sample wey go last long. Microsoft Learn give the model retirement date (2027-09-21) but e no give deprecation date, and the policy put the deprecation stage, after which only existing customers fit use model, 12 months after launch, around 2027-03-17. This dey inside the six months wey this course ask for. We also no check the deployment upgrade policy. Na why this extra no name any model for you to deploy: run the check for the model wey you choose |
| Everything else wey describe live behaviour | **No run am** | e come from Microsoft Learn and the source code for the installed package |
| The scripts against real project for Python 3.11, 3.12 and 3.14 | **No run am** | we run the offline tests for there, but no run the scripts. Our live run use Python 3.13.14 for Windows |
| macOS and Linux | **No run am** | dem write the bash commands from the PowerShell ones, and dem never run am |
| The portal steps and role names | **No run am** | dem come from Microsoft Learn as we understand am. We no click through the portal, and menu names dey change place |
| Newer package releases | **No run am** | newer releases dey apart from the ones we pin for `requirements.txt`. Upgrade only after you run the offline tests again |

## Run the Offline Tests

The tests for `tests/` no need account, sign-in or network. Dem use fake credentials and fake service inside the same process, and dem check every request wey the scripts build: the endpoint path, body fields, say the project's Responses route no carry `api-version`, the tool schema and the agent version pin. Dem also check the scorer, the tool guard rails and the cleanup, and say this README and `02_model_connections.md` match the code: the messages wey dem quote, the cost table, the pinned versions and the listing script for part 2.

```text
python -m unittest discover -s tests
```

Run am from this folder, with the virtual environment active. For our runs e take about 8 seconds for quiet computer and some minutes for very busy one, mostly because Python dey load the big packages. You suppose see `OK` for the end. One test, wey compare the dataset with the copy from Foundry Local extra, dey skip if that folder no dey.

If these tests pass, e show say the *code* dey build the requests we expect. E **no** show say real Foundry service go accept them: the live run for the table above na separate check, and e only cover wetin the table talk.

## Files for This Folder

| File | Wetin e be |
|---|---|
| `README.md` | this lesson |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | dey look up deployment, then send one prompt through Responses API |
| [`02_model_connections.md`](02_model_connections.md) | instructor guide and read-only learner exercise about native deployments and project connections |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | dey create, call and delete temporary prompt agent |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | dey run the same questions through two Agent Framework routes and compare them |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | optional: dey run the same questions with and without text-only agent skill |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | the offline checks for skill folder (standard library only, no network). Script 05 dey run am before any request |
| [`skills/`](skills/support-triage/SKILL.md) | the skill wey script 05 dey use: `support-triage/SKILL.md` and `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | helpers wey the scripts share: instructions, scorer, tool and error messages. E no make any network call |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 made-up questions with gold labels, the same file wey dey inside Foundry Local extra |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | the exact package versions wey we test |
| `tests/` | the offline tests |

## References

* [Set up Microsoft Foundry resources](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Role-based access control for Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Foundry SDK overview](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Responses API quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Prompt agent quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Connected models](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry as model provider](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: agent skills](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), wey link go the open Agent Skills specification
* [Quotas](https://learn.microsoft.com/azure/foundry/how-to/quota) and [region availability](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Deployment types](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) and [provisioned throughput billing](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Billing concepts](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [estimate costs](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) and [manage costs](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Install the Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Wetin to Do Next

* Read [`02_model_connections.md`](02_model_connections.md) if you skip am.
* See how model for your own computer compare, with [Foundry Local](../X2-FoundryLocal/README.md).
* Read di course own [AI Ethics lesson](../../7-Ethics/README.md), and make you keep the habits from the Evaluation exercise: report the denominator, check one error by hand, and no ever make up any score.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->