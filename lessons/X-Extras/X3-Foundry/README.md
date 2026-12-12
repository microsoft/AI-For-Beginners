# Use Microsoft Foundry in the Cloud (Optional Extra)

> **Live-validated against a Foundry project with a GlobalStandard gpt-5.4-mini deployment, 2026-12-11**, with a native deployment only. **Not validated live:** project connections, other models, Foundry User as the only role, HTTP 429 limits, malformed tool arguments, and any system other than Windows with Python 3.13 (see [What We Tested, and What We Did Not](#what-we-tested-and-what-we-did-not)).
>
> **This extra needs an Azure subscription, and it can cost money** (see [Cost](#cost)). If you do not have a subscription, start with [Foundry Local](../X2-FoundryLocal/README.md), which runs a model on your own computer with no account.

Welcome! In most of the course, your code runs on your own computer. This optional extra shows what changes when the model runs in the **cloud**, inside a **Microsoft Foundry project** that you or your instructor own. You will send a first request, learn how models reach a project, create and call a small **prompt agent**, and then run the same 20 labelling questions through two routes of the **Microsoft Agent Framework**, so that you can compare the routes with one fixed rubric.

None of the other lessons depends on this one, so you can skip it now and come back whenever you like.

| Part | File | What you do |
|---|---|---|
| 1 | [`01_first_response.py`](01_first_response.py) | Look up which model sits behind your deployment name, then send one short, made-up prompt |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Learn the two ways a model reaches a project, and list what your project has (read-only) |
| 3 | [`03_prompt_agent.py`](03_prompt_agent.py) | Create a versioned prompt agent with a disposable name, call it, and delete it |
| 4 | [`04_agent_framework.py`](04_agent_framework.py) | Run the same questions and the same rubric through two Agent Framework routes, and compare them |
| 5 (optional) | [`05_agent_skill.py`](05_agent_skill.py) | Run the same questions with and without a small text-only **agent skill**, and see when the model loads it |

## What You Will Learn

* What a Foundry project, a project endpoint and a model deployment are
* How to sign in with Microsoft Entra ID instead of an API key, and which role you need
* How to send a request to the Responses API with the Azure AI Projects SDK, and how to check which model is really behind a deployment name
* The difference between a native deployment and a project connection to a model in another resource
* How to create, call and delete a versioned prompt agent
* How an application-owned agent differs from a service-managed one, using the same task and the same rubric
* How to score answers with a fixed rubric, report the denominator, and review one error by hand
* What an agent skill is, how it reaches a model step by step, and how to review a skill before you trust it (optional part 5)
* What a first request, an agent run and a full lesson can cost, before you run them

## What Is Microsoft Foundry?

**Microsoft Foundry** is Microsoft's cloud platform for building AI apps and agents. You organise your work in a **project**. A project holds your **model deployments**, your agents and your connections to other resources, and it has one web address, the **project endpoint**. Your code signs in with **Microsoft Entra ID**, the sign-in service that protects your Azure account, and the service decides what your account may do through a **role**.

A few words that this extra uses:

| Word | What it means here |
|---|---|
| Foundry project | a workspace in your Azure subscription that holds your deployments, agents and connections |
| project endpoint | the web address of your project, in the form `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. It is not a secret, but do not post it publicly |
| model deployment | a named copy of a model that your project can call. Whoever creates it chooses its name, so a deployment name is a nickname, not proof of which model it is |
| Responses API | the request format that the scripts use to send a prompt and get an answer. On a project endpoint it is compatible with the OpenAI Responses API |
| Microsoft Entra ID | Microsoft's sign-in service. You sign in once with `az login`, and the scripts reuse that sign-in. No API key is involved |
| role | a set of permissions in Azure. The least-privilege role for this extra is **Foundry User** (see [The Role You Need](#the-role-you-need-foundry-user)) |
| token | a small piece of text, roughly a short word or a part of a word. Models read and write tokens, and the service usually bills by the token |
| prompt agent | a model, instructions and optional tools that are saved in your project under a name and a version number |
| tool | an ordinary function that the model may *ask* your code to run. Here it is a read-only lookup of a course lesson |
| Microsoft Agent Framework | Microsoft's open-source library for building agents in Python and .NET. This extra uses its Python package |

Foundry has been renamed over time. Older pages and screenshots may say *Azure AI Foundry* or *Azure AI Studio*, and the roles were renamed too. The Foundry portal has a **New Foundry** toggle. Make sure it is on, because the steps below refer to the new portal.

## Foundry Local or a Hosted Foundry Project?

Both routes use the word *Foundry*, but they are different things. Foundry Local runs a model on your computer. A hosted Foundry project runs it in the cloud.

| | Foundry Local ([the other extra](../X2-FoundryLocal/README.md)) | Hosted Foundry project (this extra) |
|---|---|---|
| Where the model runs | on your own computer | in the cloud, in the Azure region of your deployment |
| What you need | no account, key or payment | an Azure subscription, a Foundry project, a model deployment and a role |
| Cost | none for the service. It uses your computer's processor and disk | usually billed by the token, so every run costs something |
| Sign-in | none | Microsoft Entra ID (`az login`) |
| Which model | the one you choose and download | the one behind your deployment name. A name is not an identity, so script 01 reads it back |
| Where your text goes | prompts and answers are processed on your computer | your prompts are sent to the service. Use made-up or consented data only |
| Who keeps the model available | you, as a file on your disk | the service and the owner of the deployment. Models are retired on a published schedule |
| What can go wrong | a large download, a slow computer | sign-in or role problems, quota limits (HTTP 429), a missing or retired deployment, an unexpected bill |
| Good for | learning with no account | a shared class project, agents that a service stores for you, and practising the habits that real projects need |

If you are new to all of this, do the [Foundry Local extra](../X2-FoundryLocal/README.md) first. It is the first rung: it needs no subscription, and it teaches the scoring ideas that this extra reuses.

A hosted model can also be called directly through the address of the Azure resource that contains it, without a project. That route has no agents, evaluations or Foundry platform tools, so this extra does not use it, and we have not tested it.

## Who Owns What?

Script 01 is the simplest case: your code sends a prompt straight to a deployment in your project, and nothing is saved except the response (see [Cost](#cost)). Scripts 03 and 04 add *agents*, and the word *agent* can mean two different things. Read this table before you run script 04:

| | Route 1: application-owned (`Agent` + `FoundryChatClient`) | Route 2: service-managed (`FoundryAgent`) |
|---|---|---|
| What it is | an `Agent` object that lives in your Python process and calls your deployment | a client for an agent that is stored in your project and pinned to a name and a version number |
| Who owns the instructions and the rubric | your script | the stored agent version (script 04 creates a disposable one from the same text) |
| Who declares the tool | your script | the stored agent version |
| Who runs the function | your script | your script. The service never runs `lookup_lesson`; it asks your code to run it |
| Which model | the deployment named in `FOUNDRY_MODEL_DEPLOYMENT` | the model (or connection) stored inside the agent version. Agent Framework takes no model setting for this route |
| What is stored in your project | responses, kept for 30 days by default | the agent and its versions, plus responses |
| What you must clean up | nothing that you created by hand | the disposable agent. The scripts delete it in a `finally` block |
| What you pay for | model tokens | model tokens (an agent run is billed for its model calls plus any tools; this extra uses no service-side tool) |

* **Each question starts fresh** in both routes. Within one question, the follow-up request after a tool call refers to the previous response by its ID: both routes send `previous_response_id` for that follow-up. Our live run confirmed that a real service accepts this follow-up in script 03 and in both routes of script 04.
* An `Agent` in your Python process is **not** a Foundry-hosted agent. Deploying a hosted agent, and building systems of several agents, are out of scope for this extra.
* The scripts use no older Assistants API (threads and runs) and no preview-only feature.

## Before You Start

In a class, your instructor usually prepares the project, the deployment and the role. If you work alone, Microsoft's [quickstart for setting up Foundry resources](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) shows how.

| What you need | Details |
|---|---|
| An Azure subscription | your own, your school's or your instructor's. This extra can cost money, so read [Cost](#cost) first |
| A Foundry project | created in the Foundry portal at [ai.azure.com](https://ai.azure.com) with the **New Foundry** toggle on. You need its project endpoint |
| A model deployment in that project | a deployment whose model supports the Responses API and tool calling, in a region where you have quota. This extra does not recommend a model: ask your instructor which deployment to use. It should stay available for at least six months after your class, so check its retirement date |
| Microsoft Entra sign-in | the Azure CLI, signed in with `az login` ([install it](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| A role | **Foundry User** on your project or its Foundry resource (see below) |
| Python | 3.11 to 3.14. The scripts stop with a message outside this range. Our live run used Python 3.13.14 on Windows. Our offline tests pass on Windows with Python 3.11, 3.12, 3.13 and 3.14 |
| Disk space | about 110 MB for the Python packages |
| Time | measured once on Windows, so not a promise: script 01 took about 10 seconds, script 03 about 24 (creating the agent took about 11 of them), script 04 with `--limit 5` about 36, and the full script 04 about 78. Signing in can add about a second while the sign-in library tries other credential sources before it uses your `az login` session. The first start of each script can take longer because Python loads large packages (30 to 60 seconds in some of our offline runs on a busy Windows computer) |

If you have not set up Python for the course yet, start with [How to run the code](../../0-course-setup/how-to-run.md).

### The Role You Need: Foundry User

**Foundry User** is the least-privilege role that Microsoft Learn recommends for people who build and test agents and use deployed models. Ask for it, not for Owner or Contributor. **We have not verified that Foundry User is enough (UNVERIFIED):** the account that we used for our live run also held broader roles, so the run does not show what Foundry User alone can do.

* **Name:** Foundry User was called **Azure AI User** until Microsoft renamed the Foundry roles. The permissions did not change. Older pages, and some places in the portal, may still show the old name while the rename rolls out.
* **Scope:** Microsoft's role page says to assign it on the **Foundry resource**, and the SDK overview says on the **Foundry project**. Ask for it on the project, and if sign-in or calls still fail, ask for it on the resource. We have not verified which scope is enough for every call in this extra.
* **What it cannot do:** create projects or accounts, manage model deployments, or publish agents. This extra needs none of those.
* **The read-only lookups:** scripts 01 and 04 read your deployment's details, and part 2 lists deployments and connections. These lookups worked in our live run, but the account held broader roles, so we have not verified that Foundry User alone may read them. If a lookup is refused, the script says that the model identity is `UNVERIFIED` and carries on with the deployment you named. It never switches to another one.
* **Who grants it:** an owner of the project or the resource. In the Foundry portal, an owner opens **Manage**, then **Project details**, then **Users**, then **Add user**.
* **In scripts:** Microsoft Learn advises using a role's definition ID instead of its name while the rename rolls out. This extra assigns no roles in code, so it needs neither.

The scripts never use an API key. Keys skip the role checks, so we use Microsoft Entra ID only. The [role page](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) has the details.

### Region and Quota

A deployment lives in one Azure region, and not every model is offered in every region. Each deployment draws on a **quota**: a limit that is set per subscription, per region and per model, and measured in tokens per minute. If many learners share one deployment, or you run script 04 several times in a row, the service may answer **HTTP 429** (too many requests). The script then says "Rate or quota limit (HTTP 429)". Wait a minute and run it again, or ask your instructor for more quota. For a smaller run, use `python 04_agent_framework.py --limit 5`. Viewing quota may need another role, so ask your instructor.

Read more in Microsoft's pages on [quotas](https://learn.microsoft.com/azure/foundry/how-to/quota) and [region availability](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Cost

> **Running these scripts is not free.** We measured request counts and tokens once, in a live run, but we quote no prices and cannot tell you what it cost in money. Use this section to estimate it before you run anything.

* Standard deployment types bill **per token**: the tokens in your prompt plus the tokens in the answer. A *provisioned* deployment type bills for reserved capacity by the hour, whether or not it handles requests. Script 01 prints your deployment's type.
* An agent run is billed for its model calls, plus any tools that the service runs. This extra uses no service-side tool.
* We quote no prices, because they depend on the model, the region and the deployment type. Use Microsoft's [guide to estimating costs](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) with your own price list.

| Script | Requests it sends (at least) | Of which model calls (at least) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| the listing in part 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (all 20 questions) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (all 20 questions) | 41 | 40 |

*Requests* include the read-only lookups and the create and delete calls for an agent. *Model calls* are the Responses requests that use tokens. The counts are **minimums**: they assume that the model calls the tool once, for the tool question, and never on a labelling question. If it calls the tool more often, the script sends more requests, up to a fixed limit. In our live run the full script 04 sent 49 requests, 45 of them model calls, because in Route 2 the model called the tool on one labelling question. For script 05 the minimum is one deployment lookup plus one model call per question in each of the two runs. Every time the model loads the skill or reads one of its files, run B sends one more model call (up to 3 more per question), and each of those calls repeats the skill's text, so the input tokens grow. In our one live run, `--limit 5` made 13 model calls (5 in run A and 8 in run B), and run B read 6,706 input tokens against 624 in run A.

A full run of script 04 uses roughly 10,000 to 15,000 tokens. That is a rough estimate from the size of the prompts. Our one live run measured about 12,400 tokens, both routes together. Script 04 prints the real totals when it finishes.

* Cost data can take 8 to 24 hours to show up in Azure. A budget in Azure Cost Management sends alerts, but it does not stop spending. See [Manage costs](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Delete what you no longer need (see [Step 9](#step-9-clean-up)).

## Steps

Run every command from this folder (`lessons/X-Extras/X3-Foundry`), in the same terminal window.

### Step 1: Create a virtual environment and install the packages

A **virtual environment** is a private folder of Python packages. Using one keeps these packages away from the course's `ai4beg` environment.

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

`requirements.txt` pins the exact versions that we tested. Newer releases exist, and we have not tested them. If you upgrade, run the offline tests first (see [Run the Offline Tests](#run-the-offline-tests)).

### Step 2: Sign in

```text
az login
```

A browser window opens. Choose the account that has the **Foundry User** role. If you belong to several tenants (organisations), add `--tenant <your-tenant-id>` to choose the right one.

The scripts use `DefaultAzureCredential`, which looks for a sign-in on your computer, including your `az login` session. It tries several sources in order, and the first one is a set of `AZURE_` environment variables. If you set such variables for other work, it may sign you in as that identity instead. If a permission error surprises you, remove those variables from this terminal, and run `az account show` to see which account `az login` is using.

### Step 3: Set two environment variables

An **environment variable** is a named setting that your terminal passes to the programs you start from it. The scripts read their settings from these two:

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

Replace each placeholder, including the angle brackets.

* **`FOUNDRY_PROJECT_ENDPOINT`:** open [ai.azure.com](https://ai.azure.com) with the **New Foundry** toggle on, select your project, and copy the project endpoint from the project's welcome page. Some pages call that page *Home* or *Overview*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** the *name* of the deployment, not the name of the model. Look under **Build**, then **Models** (some pages say **Build**, then **Deployments**). Menu names move around, so if you cannot find it, ask your instructor.

These are the only two settings that the scripts read. The sign-in library also reads its own `AZURE_` variables (see Step 2). The scripts read no `.env` file, and neither setting has a default. That is on purpose: a script can never use a model that you did not choose. If a setting is missing, the script stops and tells you. Do not put keys in these variables, and do not commit them. You must set them again in each new terminal window.

### Step 4: Send your first response

```text
python 01_first_response.py
```

The script does two things:

1. It **looks up** your deployment (read-only) and prints what your project says is behind the name: the publisher, the model, its version, the deployment type and the capabilities. A deployment name is only a nickname, so read this report before you trust any answer. The report cannot show the cloud, the region or the upgrade policy: check those in the portal, and check the model's [retirement date](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. It sends one short, made-up prompt ("Explain what a perceptron is in one sentence.") with `responses.create`, and prints the answer, the name that the service reports in the `Model:` line (in our live run it was the deployment name, so read the deployment report above it to learn the real model), the latency and the token counts. The latency includes your first sign-in.

Cost: 2 requests, 1 model call. If the lookup is refused, the script says that the model identity is **UNVERIFIED** and sends the prompt to the deployment you named. It never tries another deployment.

### Step 5: Read about model connections (optional)

Open [`02_model_connections.md`](02_model_connections.md). Part A is a guide for an instructor who sets up a connection. Part B is a read-only exercise for learners: you copy a short script into `list_models.py` and run it to list the deployments and connections of your project (names, models and types only, never addresses or keys).

```text
python list_models.py
```

Cost: 2 requests, no model calls.

### Step 6: Create, call and delete a prompt agent

```text
python 03_prompt_agent.py
```

The script creates a prompt agent with a unique, disposable name (`ai4beg-disposable-` followed by 12 random characters), reads the stored version back to show which model (or connection) it uses, asks it one labelling question and one tool question, and then deletes the agent in a `finally` block, so the cleanup runs even when something fails. Cost: 6 requests, 3 model calls. Creating the agent took about 11 seconds in our live run, so do not stop the script while it waits.

### Step 7: Compare the two Agent Framework routes

Try a small run first, then the full one:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` asks only the first N of the 20 questions. Both routes get the same questions, the same instructions and the same scorer, so any difference comes from who owns the agent (see [Who Owns What?](#who-owns-what)). Route 2 creates one disposable agent, pinned by name and version, and deletes it at the end. If the model or connection you named is unavailable, or anything else fails, the script stops with a clear message. It does not fall back to another model.

The script also checks the tool path. The tool, `lookup_lesson`, accepts only a string of 1 to 60 characters, and arguments that do not fit are never passed to the function.

### Step 8: Run the same questions with and without an agent skill (optional)

```text
python 05_agent_skill.py --limit 5
```

An **agent skill** is a folder with a file named `SKILL.md`: a short description at the top, and instructions below it. The format is an open specification (the Agent Skills specification, linked from the Agent Framework page in [References](#references)), and Microsoft Agent Framework reads such folders from your own disk. The skill in this folder is [`skills/support-triage/`](skills/support-triage/SKILL.md): plain text with tie-breaker advice for the five labels. The script prints each step:

1. **Discover.** Your code reads the folder. The model is told only the skill's name and description.
2. **Load.** When a question fits, the model asks for the skill by name (the `load_skill` tool). Your code returns the text of `SKILL.md`. Your code runs the tool, never the service.
3. **Read more.** The model may ask for one extra file of the folder (the `read_skill_resource` tool).

Run A uses the course rubric alone. Run B uses the same rubric, the same questions and the same scorer, plus the skill. The script prints both scores with their denominators, how many questions made the model load the skill, and the extra requests and tokens that the skill cost. A model may never load the skill, and the script says so when that happens. **One run of 5 or 20 questions cannot show that a skill helps**, and a skill adds tokens and requests.

**Nothing is stored in your project.** Route 1 is application-owned, so the skill lives in your Python process and the script creates no agent, no skill and no other object in the project. There is nothing to delete. This extra does not use Foundry's service-side skills feature, which Microsoft Learn describes as a preview; the skills support used here is in the stable `agent-framework-core` package that you already installed, so `requirements.txt` did not change.

The script runs the offline review below on the folder before it sends any request, and stops if the skill fails it.

#### Review a Skill Before You Use It

A skill is text that a model will follow, so treat it like code that you downloaded. Only use skills from sources you trust, and read every file. The Agent Framework documentation gives the same advice. The checklist that `skill_review.py` applies automatically:

* The folder name equals the `name` in `SKILL.md` (lowercase letters, digits and single hyphens, up to 64 characters), and the `description` is present and up to 1024 characters.
* Only the fields of the Agent Skills specification appear. `allowed-tools`, which pre-approves tools, is refused.
* Only `.md` and `.txt` files, at most 10 files, 8,000 bytes each and 20,000 bytes in all. No scripts, hidden files, links or odd bytes.
* No web addresses and no code blocks. A text-only skill has neither.
* No wording that tries to take over from the application, such as "ignore the previous instructions" or "reveal your instructions".
* Every file that `SKILL.md` names exists.

Then **you** read the text: does it only say what its description says? Does it ask the model to do, hide or send anything? A script cannot judge that. The script turns off the confirmation prompts for the two read-only skill tools, which is acceptable only for a folder that has passed this review. A skill with scripts would need the prompts on, and this extra ships none.

### Step 9: Clean up

* Scripts 03 and 04 delete the agent that they create. Script 05 creates nothing in your project. Open your project's agent list in the Foundry portal anyway, look for names that start with `ai4beg-disposable-`, and delete any that are left. If you cannot find the list, ask your instructor.
* Microsoft Learn says that response data is kept for 30 days by default, and the scripts do not delete it. You can [delete a stored response by its ID](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* If you created a resource group only for this lesson, ask its owner to delete it, which removes everything inside it. Do this only when nothing else lives there, because deleting a resource group also deletes the deployments in it.
* Close the terminal window to remove the environment variables from it.

## How to Read the Output

Scripts 01, 03, 04 and 05 each print a **Live-validated** line first (it says what was and was not run live). After that:

* **The deployment report** (script 01, and the start of script 04) shows the publisher, the model, the version, the deployment type and the capabilities. If it says **UNVERIFIED**, the model identity is not confirmed: check the deployment in the portal and write down what you find.
* **`Score: N of M correct; ...`** always shows its denominator. A **confusion table** follows. Each row is the label we expected, and each column is what the model said, so a number off the diagonal is a mistake.
* **`Review one error by hand`** names the first wrong answer, so that you can read it (see [Evaluation exercise](#evaluation-exercise)).
* **`Usage`:** in script 03, *calls* counts model requests. In script 04, *questions* counts agent runs, including the tool question, so it is one more than the number of labelled questions. The tokens cover every request, including the extra request after a tool call.
* **`Tool check`** shows the arguments that the model sent, the result, and a last line that says `The answer contains the lesson path the tool returned: yes` or `no`. A `no` can mean that the model never called the tool, or that it ignored the result.
* **`Side by side`** (script 04) puts the two routes next to each other: the score, the answers that were not a label, the mean latency, the tokens and the tool line.
* In Route 2, Agent Framework logs one notice that tool declarations are not sent with an agent request. That is expected: the stored version already declares the tool, and your code only runs the call.
* **Script 05** prints, for each run, the score with its denominator, the usage and `Model calls counted from the responses`, which is read from the responses, not estimated. Run B adds `The model loaded the skill for N of M questions` and the skill tool calls, such as `load_skill(support-triage)`. If it says `The model never called a skill tool`, the skill had no effect on that run. The side-by-side table shows what the skill cost in model calls and tokens.

## Evaluation exercise

Script 04 is also a small evaluation. You measure how well each route labels questions, and you practise reporting the result honestly. The questions are the fixed set of 20 made-up ones in [`support_questions.json`](support_questions.json), four for each label: `setup`, `notebook`, `concept`, `ethics` and `other`. It is the same file as in the Foundry Local extra, so you can compare the two later.

1. **Predict first.** Before you run script 04, write down how many of the 20 questions you expect each route to get right, and which label you expect to be confused most often.
2. **Run it.** Run `python 04_agent_framework.py --limit 5`, and then the full run.
3. **Read the rubric.** The score is plain Python, and no model is involved. It takes the model's answer, makes it lower case, keeps the first word (letters only), and compares it with the **gold label**, the answer we decided was right before any model saw the question. If the word is not one of the five labels, or the answer is empty, it counts as `invalid`. If it is another label, it is a wrong answer.
4. **Write the denominator.** Report "N of 20", never a bare percentage. If you used `--limit`, N is smaller.
5. **Read the confusion table.** Look for the largest number off the diagonal.
6. **Review one error by hand.** Script 04 prints the first wrong answer for each route, if there is one. Decide whether it is a *model error*, an *arguable label* (a person could also choose the model's label), or a *scorer problem*. For example, the answer "I think this is a setup question" is scored `invalid` because its first word is "i". The model may be right, but the scorer is strict.
7. **Look at latency and usage.** Compare the mean latency and the tokens of the two routes. The first call includes your sign-in, and the tool question costs an extra request, so read these numbers with care. A tool can also pull a model away from the labelling job: in our live run, one Route 2 answer was scored `invalid` because the model called `lookup_lesson` on a labelling question and answered with a lesson path instead of a label.
8. **Write it down.** Record the score with its denominator, the model and version from the deployment report, the deployment type, the date, and any change you made to the instructions. Do not write a score that your own run did not print. This README contains none, on purpose.

Two limits to remember. A difference of one or two answers between the routes says nothing about which route is better: 20 questions are too few, and a model can answer differently each time. And the scripts do not turn on tracing or service-side evaluation. Foundry offers both. If your instructor wants you to try them, use made-up or consented data, remove personal details first, and keep the run small. Do not use a model as the grader here, because we want a score that you can check by hand.

Optional exercises:

* Run the full script twice with no changes. Did the scores change? What does that tell you about a single run?
* Before you run it, estimate the tokens and the cost from the [Cost](#cost) table and your price list. A day later, compare your estimate with Azure Cost Management.
* Add a keyword to a lesson in `LESSONS` in `foundry_common.py`, so that `lookup_lesson` finds a topic you care about. Then run the offline tests.

## Responsible Use

* **Your text leaves your computer.** A prompt goes to a cloud service. Send only made-up or consented text, and never secrets or personal data. The 20 questions here are made up.
* **A score on 20 questions is not a benchmark.** Report it with its denominator, the model version, the deployment type, the date and any change you made to the instructions.
* **Check the model's text, even after a tool call.** The tool returns a lesson path from a fixed table, but the sentence around it is still the model's.
* **A skill is text that a model follows.** Use only skills you trust, read every file before you use it, and keep the script and approval prompts off unless you have reviewed what they run (see [Review a Skill Before You Use It](#review-a-skill-before-you-use-it)). A skill does not make answers correct: it can also add tokens, cost and new mistakes.
* **Tools need guard rails.** `lookup_lesson` accepts one short string, reads a fixed table in memory, and never touches files or the network. Malformed arguments never run it. Give a model a tool only when you would be happy to run whatever arguments it sends.
* **No secrets in files.** The scripts use Microsoft Entra ID, not keys. Keep keys, tokens and `.env` files out of git. The project endpoint is not a secret, but do not post it in public issues.
* **Shared cost and quota.** Everyone who can call a deployment shares its quota and its bill. Tell your instructor before you run script 04 in a class, and delete what you create.
* **Least privilege.** Use Foundry User, and never share an Owner account.
* **Models retire.** A deployment that works today may stop on a published date. Check the [retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) before you build on a model.

For more on building AI responsibly, see the course's [AI Ethics lesson](../../7-Ethics/README.md).

## Troubleshooting

When the service answers with an error, the scripts print a short explanation on purpose. They never print your endpoint, a request body or the raw error text, and the explanation ends with "No other model, connection or endpoint was tried."

| What you see | What it means | What to try |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (or the same for `FOUNDRY_MODEL_DEPLOYMENT`) | a setting is missing in this terminal | do [Step 3](#step-3-set-two-environment-variables) in the same window |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | the virtual environment is not active, or the install did not finish | repeat [Step 1](#step-1-create-a-virtual-environment-and-install-the-packages) and activate the environment in this window |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | your Python is outside the supported range | create the virtual environment with Python 3.11 to 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 or 403, or no sign-in was found | run `az login`, ask an owner to check your role, and check for stray `AZURE_` variables (Step 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | the endpoint or the deployment name is wrong | copy both from the portal again. The name is the deployment's name, not the model's |
| `The service rejected the request (HTTP 400). ...` | the deployment may be missing, unavailable or not usable for this call. In our live run, an invented `<connection-name>/<model-name>` reference also got this answer | ask your instructor, and check that its model works with the Responses API and with tools |
| `Rate or quota limit (HTTP 429). ...` | the deployment's quota is used up | wait a minute and run again, use `--limit 5`, or ask for more quota |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | the request never got an answer | check your network, any VPN or proxy, and the project endpoint |
| a message that says *connection* instead of *deployment* | you set `FOUNDRY_MODEL_DEPLOYMENT` to a project connection, and it is missing, unavailable or not allowed | read [`02_model_connections.md`](02_model_connections.md). The script stops and does not fall back to a native deployment |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | the lookup got no usable answer. HTTP 404 means that your project has no deployment with that name. HTTP 401 or 403 means that your account may not be allowed to read deployments | the run goes on. For a 404, check the name. For a 401 or 403, ask your instructor. Either way, check the deployment in the portal and write down what you find |
| `Stopped during <stage>.` | script 04 names the step where it stopped, then explains the cause as above | fix the cause, then run again |
| `The skill folder failed the offline review, so no request was sent (N problems)` | script 05 found a problem in `skills/support-triage/`, such as a changed name, a link or a script. Nothing was sent to the service | read each problem that is printed, fix the file, or restore it with `git checkout -- skills`. Do not turn the checks off |
| `The model never called a skill tool, so the skill had no effect on this run.` | the model answered from the rubric alone, which is allowed. A skill is offered, not forced | nothing is broken. Read the score as a run without a skill. Try again, or read the question to see whether it fits the skill's description |
| `WARNING: could not delete the disposable agent '<name>' ...` | the cleanup failed, so the agent may still exist | delete it in the Foundry portal. Agents from this extra start with `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (script 04) or `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (script 03) | the model answered without the tool | models do this sometimes. Run again and report the result as it is. A model that never calls tools does not suit this lab |
| `N answers did not end normally: ...` | the service stopped some answers early, so the score may undercount | read the reason that is printed, and try again |
| Agent Framework logs a notice about tool declarations (Route 2) | expected, see [How to Read the Output](#how-to-read-the-output) | nothing to do |
| PowerShell refuses to run `Activate.ps1` | script execution is restricted on your computer | run Python straight from the environment: `.venv\Scripts\python.exe 01_first_response.py` |
| a slow first start | the packages are large | wait. In some of our offline runs each start took 30 to 60 seconds on a busy Windows computer. In our live run script 01 took about 10 seconds in all |

## What We Tested, and What We Did Not

| What | Status | Details |
|---|---|---|
| The offline tests in `tests/` | **Executed** | all of them pass on Windows with Python 3.11, 3.12, 3.13 and 3.14: on 3.13.14 in our lab environment, and on the others in a new virtual environment made from `requirements.txt`. They check the request shapes, the scorer, the tool guard rails, the cleanup and this README against a fake service. One test, the dataset comparison with the Foundry Local extra, is skipped when that folder is missing |
| Script 01, the first response | **Executed in full** | one live run against a Foundry project with a GlobalStandard gpt-5.4-mini deployment, 2026-12-11, with a native deployment: 2 requests, 1 model call, about 10 seconds, response status `completed`. The deployment report matched the deployment, and the `Model:` line printed the deployment name |
| The listing in part 2 of `02_model_connections.md` | **Executed in full** | 2 read-only requests. The deployment list showed our deployment with its model, version and type, and the connections list was empty. The account held broader roles than Foundry User, so this does not show what Foundry User alone can read |
| Script 03, the prompt agent | **Executed in full** | 6 requests, 3 model calls, about 24 seconds (creating the agent took about 11 of them). The stored version used the deployment, the tool round trip worked, the agent was deleted, and a later look-up found no agent of ours left over |
| Script 04 with `--limit 5` | **Executed (smoke)** | 18 requests, 14 model calls, about 36 seconds. Both routes got 4 of 5 right |
| Script 04, all 20 questions | **Executed in full** | 49 requests, 45 model calls (the cost table gives minimums), about 78 seconds, about 12,400 tokens. Route 1 got 18 of 20 right and Route 2 got 17 of 20, with one `invalid` answer (see [Evaluation exercise](#evaluation-exercise)). This is one run: the scores do not show which route is better |
| Script 05 with `--limit 5` | **Executed (smoke)** | one live run on Python 3.13.14 against the same kind of deployment, 2026-12-12, about 32 seconds: 13 model calls (5 in run A, 8 in run B) plus the deployment lookup, and nothing left in the project's agent list afterwards. The model loaded the skill for 3 of 5 questions. Both runs got 4 of 5 right and made the same mistake, so this run does not show whether the skill helps. Run B used 6,706 input tokens against 624 in run A. Script 05 on all 20 questions was **not run** |
| A wrong deployment name or an invented connection reference | **Executed** | an unknown deployment name gave HTTP 404 and an invented `<connection-name>/<model-name>` reference gave HTTP 400 (connection not found). Scripts 01, 03 and 04 stopped with the messages in [Troubleshooting](#troubleshooting). Script 03 still deleted its agent, and script 04 tried neither Route 2 nor another model |
| A real project connection, and part A of `02_model_connections.md` | **Not run** | our project had no connection, so only an invented reference was tried |
| Foundry User as the only role | **Unverified** | the account that we used for the live run also held broader roles. Microsoft Learn's recommendation is the only evidence that Foundry User is enough |
| Malformed tool arguments, live | **Not run** | we could not make a real model send them. The offline tests check that they never run the tool |
| HTTP 429 (quota) | **Not run** | it needs a deployment with a low quota |
| Any other model or deployment type | **Not run** | the live run used one deployment |
| The lifecycle check of the model in our live run | **Rejected** | on 2026-12-11 the course's lifecycle check (`etc/model-preflight`) rejected this deployment as a long-lived sample. Microsoft Learn gives the model's retirement date (2027-09-21) but no deprecation date, and its policy puts the deprecation stage, after which only existing customers can use a model, 12 months after launch, about 2027-03-17. That is inside the six months that this course asks for. We also did not read the deployment's upgrade policy. This is why the extra names no model for you to deploy: run the check on the model that you choose |
| Everything else that describes live behaviour | **Not run** | it comes from Microsoft Learn and from the installed package source |
| The scripts against a real project on Python 3.11, 3.12 and 3.14 | **Not run** | we ran the offline tests there, but not the scripts. Our live run used Python 3.13.14 on Windows |
| macOS and Linux | **Not run** | the bash commands are written from the PowerShell ones and have not been run |
| The portal steps and role names | **Not run** | they come from Microsoft Learn as we read it. We did not click through the portal, and menu names move |
| Newer package releases | **Not run** | newer releases exist than the ones pinned in `requirements.txt`. Upgrade only after you re-run the offline tests |

## Run the Offline Tests

The tests in `tests/` need no account, no sign-in and no network. They use fake credentials and a fake service in the same process, and they check every request that the scripts build: the endpoint path, the body fields, that the project's Responses route carries no `api-version`, the tool schema and the agent version pin. They also check the scorer, the tool guard rails and the cleanup, and that this README and `02_model_connections.md` agree with the code: the messages they quote, the cost table, the pinned versions and the listing script in part 2.

```text
python -m unittest discover -s tests
```

Run it from this folder, with the virtual environment active. In our runs it took about 8 seconds on a quiet computer and several minutes on a very busy one, mostly because Python loads the large packages. You should see `OK` at the end. One test, which compares the dataset with the Foundry Local extra's copy, is skipped when that folder is missing.

Passing these tests shows that the *code* builds the requests that we expect. It does **not** show that a real Foundry service accepts them: the live run in the table above is a separate check, and it covers only what the table says.

## Files in This Folder

| File | What it is |
|---|---|
| `README.md` | this lesson |
| [`01_first_response.py`](01_first_response.py) | looks up a deployment, then sends one prompt through the Responses API |
| [`02_model_connections.md`](02_model_connections.md) | instructor guide and read-only learner exercise on native deployments and project connections |
| [`03_prompt_agent.py`](03_prompt_agent.py) | creates, calls and deletes a disposable prompt agent |
| [`04_agent_framework.py`](04_agent_framework.py) | runs the same questions through two Agent Framework routes and compares them |
| [`05_agent_skill.py`](05_agent_skill.py) | optional: runs the same questions with and without a text-only agent skill |
| [`skill_review.py`](skill_review.py) | the offline checks for a skill folder (standard library only, no network). Script 05 runs it before any request |
| [`skills/`](skills/support-triage/SKILL.md) | the skill that script 05 uses: `support-triage/SKILL.md` and `support-triage/references/examples.md` |
| [`foundry_common.py`](foundry_common.py) | helpers that the scripts share: the instructions, the scorer, the tool, the error messages. It makes no network calls |
| [`support_questions.json`](support_questions.json) | 20 made-up questions with gold labels, the same file as in the Foundry Local extra |
| [`requirements.txt`](requirements.txt) | the exact package versions that we tested |
| `tests/` | the offline tests |

## References

* [Set up Microsoft Foundry resources](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Role-based access control for Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Foundry SDK overview](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Responses API quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Prompt agent quickstart](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Connected models](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry as a model provider](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: agent skills](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), which links to the open Agent Skills specification
* [Quotas](https://learn.microsoft.com/azure/foundry/how-to/quota) and [region availability](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Deployment types](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) and [provisioned throughput billing](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Billing concepts](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [estimate costs](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) and [manage costs](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Install the Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Where to Go Next

* Read [`02_model_connections.md`](02_model_connections.md) if you skipped it.
* See how a model on your own computer compares, with [Foundry Local](../X2-FoundryLocal/README.md).
* Read the course's [AI Ethics lesson](../../7-Ethics/README.md), and keep the habits from the Evaluation exercise: report the denominator, review one error by hand, and never invent a score.
