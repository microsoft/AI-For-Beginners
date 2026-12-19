# Model preflight check

Two small checks wey go help contributor show, with date evidence, say dem fit use
model for lesson. Run one before dem merge or publish sample wey depend on model,
and keep the result with the pull request.

| Tool | Question wey e dey answer | File |
|---|---|---|
| Lifecycle preflight check | This cloud model, for this exact version, region and deployment type, go still dey served six calendar months after the review date? | `lifecycle_preflight.py` |
| Foundry Local preflight check | Dem fit use this Foundry Local alias for lesson on machine wey get the pinned SDK? | `foundry_local_preflight.py` |

Both tools use only the Python standard library. Each one na set of plain
functions wey collect reference date and data, then return decision with
reasons, plus small command line. The lifecycle preflight check dey read two JSON files
wey you give am, and e no dey make network call. The Foundry Local preflight check dey read
saved catalog files; na only the optional `--live` probe dey use the installed SDK.
No one of the tools dey download model or start Foundry Local service.

| Exit code | Decision | Wetín e mean |
|---|---|---|
| 0 | ACCEPTED | Every item pass every rule. |
| 1 | REJECTED | At least one rule reject one item. |
| 2 | NOT EXECUTED | Dem no prove anything: data, tool or sign-in no dey. This no be failure and e no mean say dem approve am. If command line no fit parse, e still exit with 2. |

Each tool dey print im JSON result to stdout and short summary to stderr. For
PowerShell, read the exit code from `$LASTEXITCODE`. `--output PATH` e dey also write
the JSON to UTF-8 file.

Accepted result na record with date, no be guarantee. Providers fit change
schedule, even with emergency retirement. Run the preflight check again
before merge and before publication, every month after that, and sharp sharp
after lifecycle notice. Dem no put any list of "safe" models on purpose: the
evidence na the decision. The preflight checks no dey check permissions, quota,
connections or tool support for cloud deployment.

## Run the tests

From the repository root:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

The tests no need network, Azure subscription or Foundry Local. Dem use
the files inside `fixtures/` and test doubles, and dem go fail if any preflight check open
network connection. Dem pass on Python 3.10, 3.11, 3.12, 3.13, 3.14 and 3.15.2
(run only on Windows, for 2026-12-12). Some tests dey write small-time `scratch-*`
folders beside the test files and remove dem; delete any wey remain after
run wey stop midway.

## Lifecycle preflight check

### Wetín e dey decide

For every sample wey dem ship, the preflight check dey take the model, exact version,
location, deployment type and upgrade policy, then check dem against lifecycle
record. Hidden dependencies (like grader, tool model, agent definition or
router) dey follow the same rules, and any dependency wey fail go reject the sample. A
deployment name or environment variable no be model identity: write down
wetín e resolve to.

The cutoff na the reference date plus six calendar months, adjusted to month end
: 2026-12-11 gives 2027-06-11 and 2026-08-31 gives 2027-02-28. Dem go accept
sample only when both deprecation and retirement dates dey
after the cutoff. Dem go reject milestone wey fall on the cutoff. After
retirement, requests to the model go return `410 Gone`.

The tool dey fail closed. Rejection get one of two types:

| Type | When | Wetín contributor fit do |
|---|---|---|
| excluded | The evidence show say the model no fit: e dey preview, legacy, deprecating, deprecated or retired stage, milestone dey inside the window, or upgrade policy or deployment fit move to another version. | Choose another model. |
| unverified | Evidence no dey, e don old, e contradict itself, or e concern another region, deployment type or version; or date na only lower bound wey no dey after the cutoff. | Fix the evidence, or offer only the local exercise. |

### Lower bounds and stages

Record fit mark date as lower bound, wey mean "no earlier than". Lower
bound wey come after the cutoff pass; one wey fall on or before am no dey verified because
nobody know whether the real date dey after. Dem allow lower bounds only when the
record talk say `cloud` na `public` and `fine_tuned` na `false`. Whether
publisher go follow exceptional lifecycle na the reviewer's decision, no be
the tool own.

No derive lower bound from policy maths alone. The published
retirement date for `gpt-5.2` version `2025-12-11` na 2027-06-08, three days before
the version date plus 18 months (2027-06-11), so date wey you calculate from
the policy fit come later than the real one. Record lower bound only when one
document guarantee am, and mention that document for the evidence.

Na only `GenerallyAvailable` (or `GA`) go pass. The Models API fit also report
`Stable`, wey the preflight check dey treat as unverified: confirm the stage for the
retirement schedule and record `GenerallyAvailable` together with the evidence.

### Inputs

Two JSON files. The fixtures inside `fixtures/lifecycle/` show every field.

The inventory na object wey get `samples` list (bare list fit work too), one
entry for every sample wey dem ship:

| Field | Wetín e mean |
|---|---|
| `sample_path` | The notebook, script or lesson file wey dey use the model. |
| `publisher` | Optional. The model publisher. |
| `model` | The model name as provider publish am. |
| `version` | The exact version wey dem review. `latest`, `default`, `auto` and empty value no dey allowed. |
| `location` | The Azure region wey deployment dey use. |
| `deployment_type` | The deployment SKU, for example `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` dem accept)too. Dem go reject policy wey fit move deployment go another version. |
| `resolved_version` | Optional. The version wey deployment dey serve now. If value no be the same as `version` dem go reject am as alias wey don move. |
| `dependencies` | Optional. Hidden dependencies, each one with `role` and the same tuple fields, for example grader model. |

The lifecycle data na object wey get `records` list (bare list fit work too)
and `authenticated`:

| Field | Wetín e mean |
|---|---|
| `model`, `version`, `location`, `deployment_type` | The tuple wey the record dey describe. Record for another region or deployment type no be evidence for this one. |
| `cloud`, `fine_tuned` | Dem need both before lower bound fit work: `public` and `false`. |
| `stage` | `GenerallyAvailable` or `GA` go pass. `Preview` and `Legacy` dem go exclude, and dem go also exclude `Deprecating`, `Deprecated` and `Retired`. |
| `deprecation_date`, `retirement_date` | Date like `2027-06-08` or date and time. If value no dey or e no valid, e no dey verified. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` when date na only lower bound. |
| `deprecation_evidence`, `retirement_evidence` | Text wey talk where each date come from. Dem must provide am. |
| `sources` | At least one source: documentation link or the command wey dem run. |
| `checked_utc` | The UTC date wey dem read the data. Check wey older than reference date by more than one calendar month don stale. |
| `authenticated` | Na person declare am: the preflight check no fit verify am. `false` mean say dem export the data without signing in; e no be evidence and the run na NOT EXECUTED. |

### Run am

Pass `--reference-date` make the output remain the same every day; leave am out
make e use today's date for UTC.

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

The regression inventory get `gpt-5.2` version `2025-12-11`, `gpt-4o-mini`
version `2024-07-18` and one Mistral model wey deprecation dey only for one
schedule footnote. Dem reject all three for that date:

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

Data wey dem export without signing in no be evidence. The run na NOT
EXECUTED and e no make network call:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

To review your own samples, point the same command to your own files:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Empty inventory, missing or unreadable file, and lifecycle file wey no get
records na also NOT EXECUTED, because dem no check anything.

### Read the result

Every sample get one review record for the JSON `review_records` list. Paste
the record inside the pull request.

| Review record field | JSON key |
|---|---|
| Sample path | `sample_path` |
| Model and version | `model`, `version` and `resolved_version` |
| Location | `location` and `deployment_type` |
| Stage | `stage` |
| Evidence for both milestones | `deprecation.evidence` and `retirement.evidence`, each one with im `date` and `basis` (`exact` or `lower_bound`) |
| Sources | `sources` |
| UTC check date | `checked_utc` |
| Reviewer | `reviewer` |
| Cutoff | `cutoff` |
| Decision | `decision`, `rejection_kind` and `reasons` |
| Next review | `next_review`: one month after the reference date, or earlier if milestone dey nearly enter the window. Na only accepted sample get one. |

The top-level key `network_calls` na always `0`. E be constant, no be
measurement: guard tests dey check say neither tool import networking module
and say no run open socket.

### Collect the data without changing am

Use read-only sources and mention dem inside `sources`:

- The model retirement schedule and retirement policy for Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  and
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- The regional model list (Models - List, API 2024-10-01), wey dey report
  `lifecycleStatus` and `deprecation.inference`, the retirement date:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  The Azure CLI query `az cognitiveservices model list --location <region>`
  dey read regional model metadata. Dem never verify the output format for this
  tool, so copy the values enter JSON by hand and mention the command as the
  source.

According to the Learn permissions reference, you need
`Microsoft.CognitiveServices/locations/models/read` to list models and
to list deployments `Microsoft.CognitiveServices/accounts/deployments/read`. The built-in
Reader role get `*/read` for the control plane, so e cover both. This information come
from the documentation; dem no run am against any subscription.

No ever put keys, tokens, tenant or subscription IDs, or endpoints inside these files.
The tests dey scan files for this folder to find GUIDs, Azure resource paths and
endpoint host names, bearer tokens, strings wey look like keys and user-profile paths,
but dem no fit scan your own files.

### Validate shared deployment (instructors)

Shared deployment na one wey class dey reach through project connection or
gateway. These steps only dey read metadata:

1. Read model name, version and publisher wey deployment use (`properties.model`),
   im SKU (`sku.name`) and im upgrade option (`properties.versionUpgradeOption`).
   The Deployments - List reference (API 2024-10-01) talk about dem:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Dem never verify Azure CLI command wey dey list deployments for here.
2. Write one inventory entry. `deployment_type` na the SKU name. Put the
   version wey you review for `version` and the version wey deployment dey serve now
   for `resolved_version`; dem go reject am if dem no match. The upgrade policy suppose be
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` and
   `OnceCurrentVersionExpired` fit move deployment go another version, and
   deployment wey no get explicit version go get default wey fit change.
3. List the hidden dependencies (graders, tool models, agent definitions,
   routers) as `dependencies`.
4. When project connection or gateway dey in front of the model, check
   both ends and the real backend version. Connection wey dey work no mean say model
   don get approval.
5. Run preflight again after any version, region or SKU change, after
   provider notice, and every month.

## Foundry Local preflight

### Wetin e dey check

The checks dey run for this order. Python and SDK come from the environment, the
catalog checks come from two saved catalog files, and probe come from live run:

1. Python na 3.11 go 3.14, the range for the pinned SDK.
2. The installed `foundry-local-sdk` na exactly the pinned release.
3. The alias dey inside catalog. Dem no dey use any other model instead.
4. The alias and im CPU variant come from the `Public` source wey get
   `apache-2.0` or `MIT` licence, and the CPU variant dey show download size. The
   size dey show so learner fit see am before any download.
5. Agent lesson need make catalog tool-calling flag be true. If flag na false
   or catalog no report am, dem no fit use am.
6. Probe pass. Dem dey allow model based on wetin e do, no be based on flag: model
   fit report say flag na true and still fail the tool round trip. Chat lesson
   need short reply, and agent lesson need tool round trip.

Without `--live` probe no dey, so the best result na NOT EXECUTED
(`probe_not_run`, or `sdk_not_installed` if SDK no dey). Na only probe wey pass
be ACCEPTED. Rejection always pass NOT EXECUTED reason, and dem list both
of dem.

If alias no dey, dem go reject am for here. For lesson, resolve alias for code wen
e dey run, then skip am wit clear message; no ever use another model instead.

### Save the catalog

The tool dey read catalog from two files wey dem save from Foundry Local CLI:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

The first time dem run that CLI, e go start Foundry Local service and e fit download
execution providers. Preflight no dey run CLI. Windows PowerShell 5.1
dey write UTF-16 wen you redirect output wit `>`; the tool dey read UTF-8 only and dey report
`catalog_unreadable` instead of just guessing.

### Run am

Agent lesson wey dey use alias wey catalog flag for am na false:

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

The checked date na today's date for UTC. Foundry Local no dey on this machine, so
dem list the rejection next to NOT EXECUTED reason. Alias wey pass
all catalog checks for machine wey no get Foundry Local na NOT EXECUTED, wey
no be failure and no be download ever:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python and SDK

| Python | SDK wey dem install | Result |
|---|---|---|
| 3.11 go 3.14 | `foundry-local-sdk` 2.4.1 | Continue wit catalog checks. |
| 3.11 go 3.14 | Any other version | REJECTED, `sdk_outside_pin`. |
| 3.11 go 3.14 | None | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 or later, or below 3.11 | Anything | REJECTED, `python_version_unsupported`. |

Pin SDK inside lesson requirements like this:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

The 2.4.1 and 2.5.0 wheels dey declare `Requires-Python: <3.15,>=3.11`. Without the
marker, pip for Python 3.15 go quietly resolve to the old 1.2.x line (dem don
see 1.2.4) instead of failing. With am, pip go fail loudly. No ever run
`pip install foundry-local`: that name na unrelated third-party placeholder.
Install from the package source wey your organization approve. Preflight dey
stricter pass pip `==`: pre-release, post-release or local version like
`2.4.1+cpu` na `sdk_outside_pin`.

Smoke tests wey dem record wen dem choose the pin show say official weather tool
flow dey answer correct with `qwen2.5-0.5b` for SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
and 2.4.1, but SDK 2.5.0 no gree use am. Run live probe before you change the
pin.

### Live probe

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

With `--live` and no catalog files, alias and variant lists dey come from the
SDK wey dem install. If both catalog files dey, the files provide catalog and SDK
na only for the probe. `--cache-dir` dey point SDK to model cache.

- The variant suppose don already dey inside local cache. If variant no dey cache, dem go
  skip am (NOT EXECUTED, `probe_skipped`) and dem no go download am.
- Chat lesson pass if e get reply of 1 to 40 words.
- Agent lesson pass if read-only tool round trip work,
  `lookup_course_topic`: model suppose call the tool, use the correct name and
  valid arguments, the lookup suppose find the topic, and the final answer suppose
  use the result.
- Dem dey cut probe error text to 500 characters. E fit get local paths, so
  read am before you share am.
- Preflight no dey call SDK functions wey dey download model or
  execution providers, register model or start web service. Test go fail if
  any of those names show for the code.
- Dem never run the live path against real SDK. See the end of this file.

### Local-model lifecycle

Dem no find any Foundry Local lifecycle or retirement policy. Record "no notice
found" wit the date and the sources wey you check for pull request, then
check again before publication and every month. Preflight no fit do this for
you. E fit only notice when alias don comot from catalog (`alias_missing`).

A `phi-3` alias dey add warning `older_family`: prefer newer family for new
samples. This na preference for freshness, no be retirement notice, and warning
no dey ever change the decision.

## Rules and their tests

Every rule, NOT EXECUTED reason and warning get test wey dem name `test_` plus im
code. Guard test inside `tests/test_guards.py` go fail if these tables and the
code no agree.

### Lifecycle rules

| Rule | Kind | Wetin e mean | Test |
|---|---|---|---|
| `inventory_incomplete` | unverified | Sample path, model, location or deployment type no dey. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | unverified | Version empty, latest, default or auto, no be the exact version wey dem review. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | excluded | The deployment resolve to version wey different from the one dem review. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | excluded | The upgrade policy fit move deployment go another version. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | unverified | Dem no record upgrade policy. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | unverified | No lifecycle record dey for the model and version. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | unverified | The records cover another location, so no evidence dey for this one. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | unverified | The records cover another deployment type, so no evidence dey for this one. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | unverified | Two records for the same tuple no agree on stage or dates. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | excluded | The stage na preview. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | excluded | The stage na legacy. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | excluded | The stage dey deprecated, don deprecate or dem don retire am. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | unverified | The stage no dey generally available and no be one wey preflight sabi (for example Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | unverified | Deprecation date no dey or no be date. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | unverified | Retirement date no dey or no be date. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | excluded | Deprecation dey on or before cutoff (unverified wen date na lower bound). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | excluded | Retirement dey on or before cutoff (unverified wen date na lower bound). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | unverified | Lower bound dey valid only for public cloud and model wey dem no fine-tune. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | unverified | Milestone no get evidence text wey talk where im date come from. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | unverified | The record no list any source. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | unverified | UTC check date no dey, no be date or e pass reference date. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | unverified | The check old pass one calendar month from reference date. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | excluded, or unverified wen the dependency na | Hidden dependency (grader, tool model, agent definition, router) no pass the same rules. | `LifecycleRuleTests.test_ineligible_dependency` |

### Lifecycle: NOT EXECUTED

| Reason | Kind | Wetin e mean | Test |
|---|---|---|---|
| `no_inventory` | not executed | Inventory no list any shipped sample, so dem no check anything. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | not executed | No lifecycle records dey, so dem no fit show any evidence. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | not executed | Dem export lifecycle data without signing in; e no be evidence. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | not executed | Data file no dey, no be UTF-8 JSON or get wrong shape. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local rules

| Rule | Kind | Wetin e mean | Test |
|---|---|---|---|
| `python_version_unsupported` | rejected | Python dey outside 3.11 go 3.14, the pinned SDK range. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | rejected | The installed foundry-local-sdk no be exactly the pinned release. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | rejected | Alias no dey inside catalog. Dem no dey use any other model instead. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | rejected | Alias record or im CPU variant no come from Public source. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | rejected | Licence no dey or e no be apache-2.0 or MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | rejected | Alias no get CPU variant. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | rejected | CPU variant no dey show download size. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | dem reject am | Agent lesson need tool calling, and catalog flag na false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | dem reject am | Agent lesson need tool calling, and catalog no get flag. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | dem reject am | Dem run the probe and model no pass am, no matter wetin the flag talk. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: DEM NO RUN AM

| Reason | Type | Wetin e mean | Test |
|---|---|---|---|
| `sdk_not_installed` | dem no run am | foundry-local-sdk no dey installed, so Foundry Local no dey here. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | dem no run am | Dem no give catalog data. Pass both catalog files or use --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | dem no run am | Catalog file dey miss, no be UTF-8 JSON, or get wrong shape. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | dem no run am | Nobody ask for live probe. Pass --live with the variant wey dey cached. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | dem no run am | The variant no dey inside local model cache; this preflight no dey download am. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | dem no run am | Dem no fit open the live runtime. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: warnings

| Warning | Type | Wetin e mean | Test |
|---|---|---|---|
| `older_family` | warning | The phi-3 family don old; new samples suppose use newer family. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | warning | The probe finish, but SDK no close well. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Other cases and their tests

| Case | Test |
|---|---|
| Dem accept eligible tuple wey get evidence, if both milestones come later | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Dem reject milestone wey dey on the cutoff | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Dem accept lower bound wey come one day after the cutoff | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| If either milestone dey inside the window, dem reject the sample | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| The cutoff no go pass the end of the month | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` version 2025-12-11 retiring 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` version 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Deprecation wey na footnote alone show | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Each rejection fixture trigger its own rule | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Grader wey don already deprecate go reject the sample | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Dem NO RUN unauthenticated export | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Every lifecycle outcome report zero network calls | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Dem accept chat lesson only after e pass probe | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Dem accept agent lesson only after e pass tool round trip | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Machine wey no get Foundry Local no go RUN AM, and dem no open anything | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Live run leave variant wey no dey cached alone | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Fixtures

All fixtures na offline JSON wey get a `description`. No one get tenant,
subscription, deployment name, key or endpoint.

| Fixture | Content |
|---|---|
| `lifecycle/records.json` | Lifecycle records. The `gpt-5.2`, `gpt-4o-mini` and `mistral-document-ai-2512` records get values wey dem read from regional model list and retirement schedule on 2026-12-11 (the `gpt-5.2` deprecation na lower bound). Every `example-*` record na SYNTHETIC. |
| `lifecycle/records_unauthenticated.json` | Export wey dem try without signing in. |
| `lifecycle/inventory_eligible.json` | SYNTHETIC samples wey dem accept on 2026-12-11. |
| `lifecycle/inventory_regression.json` | The three regression samples; dem reject all on 2026-12-11. |
| `lifecycle/inventory_rejections.json` | SYNTHETIC samples wey each trigger one rule. |
| `lifecycle/inventory_empty.json` | No samples: DEM NO RUN AM. |
| `foundry_local/aliases.json` | The shape of `foundry model list -o json`: nine records wey dem copy from real export and three SYNTHETIC `example-*` records for the source, licence and size rules. |
| `foundry_local/variants.json` | The shape of `foundry model list --variants -o json`, with the same real and SYNTHETIC split. |
| `foundry_local/environments.json` | Named Python and SDK combinations, including Python 3.15 and the 2.5.0 and 1.2.4 SDKs. Na descriptions be these, no be real interpreters. |
| `foundry_local/probe_results.json` | Probe results wey dem use as test doubles. Dem record the two failures from SDK 2.5.0; dem construct the passing and not-cached shapes. |

The paths for the inventories na placeholders, no be files for this repository.
Dem read dates for the real records on 2026-12-11, and dem go soon old: refresh
them from the sources before you use them to make new decision.

## Wetin dem no verify

- Dem never run the live Foundry Local probe with real SDK. The tests
  test am only through fake SDK (`tests/_fake_sdk.py`).
- Dem never verify whether to initialise the SDK or list its catalog dey make
  network requests. Treat `--live` as something wey fit use network.
- How the SDK catalog connect to the `Public` source no dey verified. For one
  recorded run, SDK list 52 aliases while CLI list 53, without
  `deepseek-r1-1.5b`. Live catalog report that alias as `alias_missing` and
  CLI export as `no_cpu_variant`. Both reject.
- The output shapes of `az cognitiveservices model list` and of command wey
  list deployments no dey verified.
- The failures dem record use SDK 2.5.0, no be the pinned 2.4.1. The
  `lookup_course_topic` dem never run probe on 2.4.1.
- Dem assume one CPU variant for each alias: the first one wey dem list.
- Dem read date and time wey no get offset as UTC.
- The guard tests na tripwires, no be proof. Dem check imports and names, and
  dem no fit show say no code path reach network.
- Dem run the tests for Windows only, on Python 3.10 to 3.15.2. Dem check the Python 3.15
  case for Foundry Local preflight with environment wey dem describe,
  no be with SDK on real 3.15 interpreter, because the pinned SDK no
  support 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->