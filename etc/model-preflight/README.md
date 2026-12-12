# Model preflights

Two small checks that help a contributor show, with dated evidence, that a
model may be used in a lesson. Run one before a sample that depends on a model
is merged or published, and keep its output with the pull request.

| Tool | Question it answers | File |
|---|---|---|
| Lifecycle preflight | Is this cloud model, at this exact version, region and deployment type, still served six calendar months after the review date? | `lifecycle_preflight.py` |
| Foundry Local preflight | May this Foundry Local alias be used in a lesson on a machine with the pinned SDK? | `foundry_local_preflight.py` |

Both tools use only the Python standard library. Each is a set of plain
functions that take a reference date and data and return a decision with
reasons, plus a thin command line. The lifecycle preflight reads two JSON files
that you give it and makes no network call. The Foundry Local preflight reads
saved catalog files; only the optional `--live` probe uses the installed SDK.
Neither tool downloads a model or starts the Foundry Local service.

| Exit code | Decision | Meaning |
|---|---|---|
| 0 | ACCEPTED | Every item passed every rule. |
| 1 | REJECTED | At least one rule rejected an item. |
| 2 | NOT EXECUTED | Nothing was proven: there was no data, no tooling or no sign-in. This is not a failure and not an approval. A command line that cannot be parsed also exits 2. |

Each tool prints its JSON result on stdout and a short summary on stderr. In
PowerShell read the exit code from `$LASTEXITCODE`. `--output PATH` also writes
the JSON to a UTF-8 file.

An accepted result is a dated record, not a guarantee. Providers can change a
schedule, including with an emergency retirement. Run the preflight again
before merge and before publication, monthly after that, and straight away
after a lifecycle notice. There is deliberately no list of "safe" models: the
evidence is the decision. The preflights do not check permissions, quota,
connections or tool support of a cloud deployment.

## Run the tests

From the repository root:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

The tests need no network, no Azure subscription and no Foundry Local. They use
the files in `fixtures/` and test doubles, and they fail if a preflight opens a
network connection. They pass on Python 3.10, 3.11, 3.12, 3.13, 3.14 and 3.15.2
(run on Windows only, on 2026-12-12). Some tests write short-lived `scratch-*`
folders next to the test files and remove them; delete any that remain after an
interrupted run.

## Lifecycle preflight

### What it decides

For every shipped sample the preflight takes the tuple of model, exact version,
location, deployment type and upgrade policy, and checks it against a lifecycle
record. Hidden dependencies (a grader, a tool model, an agent definition or a
router) get the same rules, and a dependency that fails rejects the sample. A
deployment name or an environment variable is not a model identity: write down
what it resolves to.

The cutoff is the reference date plus six calendar months, clamped to the end
of the month: 2026-12-11 gives 2027-06-11 and 2026-08-31 gives 2027-02-28. A
sample is accepted only when both the deprecation and the retirement are
strictly later than the cutoff. A milestone on the cutoff is rejected. After the
retirement, requests to the model return `410 Gone`.

The tool fails closed. A rejection has one of two kinds:

| Kind | When | What the contributor can do |
|---|---|---|
| excluded | The evidence says the model does not fit: a preview, legacy, deprecating, deprecated or retired stage, a milestone inside the window, or an upgrade policy or deployment that can land on another version. | Choose another model. |
| unverified | The evidence is missing, stale, contradictory or about another region, deployment type or version, or a date is only a lower bound that is not later than the cutoff. | Fix the evidence, or offer only the local exercise. |

### Lower bounds and stages

A record can mark a date as a lower bound, meaning "not earlier than". A lower
bound later than the cutoff passes; one on or before it is unverified because
the real date is not known to be later. Lower bounds are allowed only when the
record says `cloud` is `public` and `fine_tuned` is `false`. Whether a
publisher follows an exceptional lifecycle is the reviewer's decision, not the
tool's.

Do not derive a lower bound from policy arithmetic alone. The published
retirement of `gpt-5.2` version `2025-12-11` is 2027-06-08, three days before
the version date plus 18 months (2027-06-11), so a date computed from the
policy can be later than the real one. Record a lower bound only where a
document guarantees it, and name that document in the evidence.

Only `GenerallyAvailable` (or `GA`) passes. The Models API can also report
`Stable`, which the preflight treats as unverified: confirm the stage on the
retirement schedule and record `GenerallyAvailable` with the evidence.

### Inputs

Two JSON files. The fixtures in `fixtures/lifecycle/` show every field.

The inventory is an object with a `samples` list (a bare list also works), one
entry for each shipped sample:

| Field | Meaning |
|---|---|
| `sample_path` | The notebook, script or lesson file that uses the model. |
| `publisher` | Optional. The model publisher. |
| `model` | The model name as the provider publishes it. |
| `version` | The exact reviewed version. `latest`, `default`, `auto` and an empty value are rejected. |
| `location` | The Azure region of the deployment. |
| `deployment_type` | The deployment SKU, for example `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` is also accepted). A policy that can move the deployment to another version is rejected. |
| `resolved_version` | Optional. The version the deployment serves now. A value different from `version` is rejected as a moved alias. |
| `dependencies` | Optional. Hidden dependencies, each with a `role` and the same tuple fields, for example a grader model. |

The lifecycle data is an object with a `records` list (a bare list also works)
and `authenticated`:

| Field | Meaning |
|---|---|
| `model`, `version`, `location`, `deployment_type` | The tuple the record describes. A record for another region or deployment type is not evidence for this one. |
| `cloud`, `fine_tuned` | Both are needed to allow a lower bound: `public` and `false`. |
| `stage` | `GenerallyAvailable` or `GA` passes. `Preview` and `Legacy` are excluded, as are `Deprecating`, `Deprecated` and `Retired`. |
| `deprecation_date`, `retirement_date` | A date such as `2027-06-08` or a date and time. A missing or invalid value is unverified. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` when the date is only a lower bound. |
| `deprecation_evidence`, `retirement_evidence` | Text saying where each date came from. Required. |
| `sources` | At least one source: a documentation link or the command that was run. |
| `checked_utc` | The UTC date the data was read. A check more than one calendar month older than the reference date is stale. |
| `authenticated` | Self-declared: the preflight cannot check it. `false` means the data was exported without signing in; it is not evidence and the run is NOT EXECUTED. |

### Run it

Pass `--reference-date` to keep the output the same on every day; leave it out
to use today's date in UTC.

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

The regression inventory holds `gpt-5.2` version `2025-12-11`, `gpt-4o-mini`
version `2024-07-18` and a Mistral model whose deprecation is only in a
schedule footnote. All three are rejected on that date:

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

Data that was exported without signing in is not evidence. The run is NOT
EXECUTED and makes no network call:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

To review your own samples, point the same command at your own files:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

An empty inventory, a missing or unreadable file and a lifecycle file with no
records are also NOT EXECUTED, because nothing was checked.

### Read the result

Every sample gets one review record in the JSON `review_records` list. Paste
the record into the pull request.

| Review-record field | JSON key |
|---|---|
| Sample path | `sample_path` |
| Model and version | `model`, `version` and `resolved_version` |
| Location | `location` and `deployment_type` |
| Stage | `stage` |
| Evidence for both milestones | `deprecation.evidence` and `retirement.evidence`, each with its `date` and `basis` (`exact` or `lower_bound`) |
| Sources | `sources` |
| UTC check date | `checked_utc` |
| Reviewer | `reviewer` |
| Cutoff | `cutoff` |
| Decision | `decision`, `rejection_kind` and `reasons` |
| Next review | `next_review`: one month after the reference date, or earlier when a milestone is about to enter the window. Only an accepted sample has one. |

The top-level key `network_calls` is always `0`. It is a constant, not a
measurement: guard tests check that neither tool imports a networking module
and that a run opens no socket.

### Collect the data read-only

Use read-only sources and name them in `sources`:

- The model retirement schedule and the retirement policy on Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  and
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- The regional model list (Models - List, API 2024-10-01), which reports
  `lifecycleStatus` and `deprecation.inference`, the retirement date:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  The Azure CLI query `az cognitiveservices model list --location <region>`
  reads regional model metadata. Its output shape was not verified for this
  tool, so copy the values into the JSON by hand and name the command as the
  source.

According to the Learn permissions reference, listing models needs
`Microsoft.CognitiveServices/locations/models/read` and listing deployments
needs `Microsoft.CognitiveServices/accounts/deployments/read`. The built-in
Reader role has `*/read` on the control plane, so it covers both. This comes
from the documentation; it was not run against a subscription.

Never put keys, tokens, tenant or subscription IDs or endpoints in these files.
The tests scan the files in this folder for GUIDs, Azure resource paths and
endpoint host names, bearer tokens, key-like strings and user-profile paths,
but they cannot scan your own files.

### Validate a shared deployment (instructors)

A shared deployment is one that a class reaches through a project connection or
a gateway. These steps only read metadata:

1. Read the deployment's model name, version and publisher (`properties.model`),
   its SKU (`sku.name`) and its upgrade option (`properties.versionUpgradeOption`).
   The Deployments - List reference (API 2024-10-01) describes them:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   The Azure CLI command for listing deployments was not verified here.
2. Write one inventory entry. `deployment_type` is the SKU name. Put the
   version you reviewed in `version` and the version the deployment serves now
   in `resolved_version`; a mismatch is rejected. The upgrade policy must be
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` and
   `OnceCurrentVersionExpired` can move the deployment to another version, and
   a deployment without an explicit version gets a default that can change.
3. List the hidden dependencies (graders, tool models, agent definitions,
   routers) as `dependencies`.
4. When a project connection or a gateway sits in front of the model, check
   both ends and the actual backend version. A working connection is not model
   approval.
5. Run the preflight again after any version, region or SKU change, after a
   provider notice, and monthly.

## Foundry Local preflight

### What it checks

The checks run in this order. Python and the SDK come from the environment, the
catalog checks from two saved catalog files, and the probe from a live run:

1. Python is 3.11 to 3.14, the range of the pinned SDK.
2. The installed `foundry-local-sdk` is exactly the pinned release.
3. The alias is in the catalog. No other model is substituted.
4. The alias and its CPU variant come from the `Public` source with an
   `apache-2.0` or `MIT` licence, and the CPU variant lists a download size. The
   size is reported so that a learner can see it before any download.
5. An agent lesson needs the catalog tool-calling flag to be true. A false flag
   and a flag the catalog does not report are both ineligible.
6. The probe passes. A model is admitted by what it does, not by a flag: a model
   can report the flag as true and still fail the tool round trip. A chat lesson
   needs a short reply and an agent lesson needs a tool round trip.

Without `--live` there is no probe, so the best result is NOT EXECUTED
(`probe_not_run`, or `sdk_not_installed` when the SDK is missing). Only a passing
probe is ACCEPTED. A rejection always wins over a NOT EXECUTED reason, and both
are listed.

A missing alias is a rejection here. In a lesson, resolve the alias in code at
run time and skip with a clear message; never substitute another model.

### Save the catalog

The tool reads the catalog from two files saved from the Foundry Local CLI:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

The first run of that CLI starts the Foundry Local service and may download
execution providers. The preflight never runs the CLI. Windows PowerShell 5.1
writes UTF-16 when you redirect with `>`; the tool reads UTF-8 only and reports
`catalog_unreadable` instead of guessing.

### Run it

An agent lesson on an alias whose catalog flag is false:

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

The checked date is today's date in UTC. This machine has no Foundry Local, so
the rejection is listed next to the NOT EXECUTED reason. An alias that passes
every catalog check on a machine without Foundry Local is NOT EXECUTED, which is
never a failure and never a download:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python and the SDK

| Python | Installed SDK | Result |
|---|---|---|
| 3.11 to 3.14 | `foundry-local-sdk` 2.4.1 | Continue with the catalog checks. |
| 3.11 to 3.14 | Any other version | REJECTED, `sdk_outside_pin`. |
| 3.11 to 3.14 | None | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 or later, or below 3.11 | Anything | REJECTED, `python_version_unsupported`. |

Pin the SDK in a lesson's requirements like this:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

The 2.4.1 and 2.5.0 wheels declare `Requires-Python: <3.15,>=3.11`. Without the
marker, pip on Python 3.15 silently resolves to the old 1.2.x line (1.2.4 was
seen) instead of failing. With it, pip fails loudly. Never run
`pip install foundry-local`: that name is an unrelated third-party placeholder.
Install from your organization's approved package source. The preflight is
stricter than pip's `==`: a pre-release, post-release or local version such as
`2.4.1+cpu` is `sdk_outside_pin`.

Smoke tests recorded when the pin was chosen showed the official weather tool
flow answering correctly with `qwen2.5-0.5b` on SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
and 2.4.1, and SDK 2.5.0 refusing it. Run the live probe before you change the
pin.

### Live probe

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

With `--live` and no catalog files, the alias and variant lists come from the
installed SDK. With both catalog files, the files supply the catalog and the SDK
is only used for the probe. `--cache-dir` points the SDK at a model cache.

- The variant must already be in the local cache. An uncached variant is
  skipped (NOT EXECUTED, `probe_skipped`) and never downloaded.
- A chat lesson passes with a reply of 1 to 40 words.
- An agent lesson passes a round trip with a read-only tool,
  `lookup_course_topic`: the model must call the tool, use the right name and
  valid arguments, the lookup must find the topic, and the final answer must
  use the result.
- The probe error text is cut to 500 characters. It can contain local paths, so
  read it before you share it.
- The preflight never calls the SDK functions that download a model or
  execution providers, register a model or start a web service. A test fails if
  one of those names appears in the code.
- The live path has not been run against a real SDK. See the end of this file.

### Local-model lifecycle

No Foundry Local lifecycle or retirement policy was found. Record "no notice
found" with the date and the sources you checked in the pull request, and
check again before publication and monthly. The preflight cannot do this for
you. It can only notice that an alias has left the catalog (`alias_missing`).

A `phi-3` alias adds the warning `older_family`: prefer a newer family in new
samples. This is a freshness preference, not a retirement notice, and a warning
never changes the decision.

## Rules and their tests

Every rule, NOT EXECUTED reason and warning has a test named `test_` plus its
code. A guard test in `tests/test_guards.py` fails when these tables and the
code disagree.

### Lifecycle rules

| Rule | Kind | What it means | Test |
|---|---|---|---|
| `inventory_incomplete` | unverified | The sample path, model, location or deployment type is missing. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | unverified | The version is empty, latest, default or auto, not the exact reviewed version. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | excluded | The deployment resolves to a different version from the one reviewed. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | excluded | The upgrade policy can move the deployment to another version. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | unverified | No upgrade policy is recorded. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | unverified | There is no lifecycle record for the model and version. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | unverified | The records cover another location, so nothing is evidenced for this one. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | unverified | The records cover another deployment type, so nothing is evidenced for this one. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | unverified | Two records for the same tuple disagree on stage or dates. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | excluded | The stage is a preview. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | excluded | The stage is legacy. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | excluded | The stage is deprecating, deprecated or retired. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | unverified | The stage is not generally available and not one the preflight knows (for example Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | unverified | The deprecation date is missing or not a date. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | unverified | The retirement date is missing or not a date. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | excluded | The deprecation is on or before the cutoff (unverified when the date is a lower bound). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | excluded | The retirement is on or before the cutoff (unverified when the date is a lower bound). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | unverified | A lower bound is only valid for the public cloud and a model that is not fine-tuned. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | unverified | A milestone has no evidence text saying where its date came from. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | unverified | The record lists no source. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | unverified | The UTC check date is missing, not a date or later than the reference date. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | unverified | The check is more than one calendar month older than the reference date. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | excluded, or unverified when the dependency is | A hidden dependency (grader, tool model, agent definition, router) failed the same rules. | `LifecycleRuleTests.test_ineligible_dependency` |

### Lifecycle: NOT EXECUTED

| Reason | Kind | What it means | Test |
|---|---|---|---|
| `no_inventory` | not executed | The inventory lists no shipped sample, so nothing was checked. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | not executed | There are no lifecycle records, so nothing can be evidenced. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | not executed | The lifecycle data was exported without signing in; it is not evidence. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | not executed | A data file is missing, is not UTF-8 JSON or has the wrong shape. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local rules

| Rule | Kind | What it means | Test |
|---|---|---|---|
| `python_version_unsupported` | rejected | Python is outside 3.11 to 3.14, the range of the pinned SDK. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | rejected | The installed foundry-local-sdk is not exactly the pinned release. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | rejected | The alias is not in the catalog. No other model is substituted. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | rejected | The alias record or its CPU variant is not from the Public source. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | rejected | The licence is missing or not apache-2.0 or MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | rejected | The alias has no CPU variant. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | rejected | The CPU variant does not list a download size. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | rejected | An agent lesson needs tool calling and the catalog flag is false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | rejected | An agent lesson needs tool calling and the catalog has no flag. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | rejected | The probe ran and the model did not pass it, whatever the flag says. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: NOT EXECUTED

| Reason | Kind | What it means | Test |
|---|---|---|---|
| `sdk_not_installed` | not executed | foundry-local-sdk is not installed, so there is no Foundry Local here. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | not executed | No catalog data was given. Pass both catalog files or use --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | not executed | A catalog file is missing, is not UTF-8 JSON or has the wrong shape. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | not executed | No live probe was requested. Pass --live with the variant cached. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | not executed | The variant is not in the local model cache; this preflight never downloads. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | not executed | The live runtime could not be opened. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: warnings

| Warning | Kind | What it means | Test |
|---|---|---|---|
| `older_family` | warning | The phi-3 family is older; new samples should prefer a newer family. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | warning | The probe finished but closing the SDK failed. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Other cases and their tests

| Case | Test |
|---|---|
| An evidenced eligible tuple with both milestones later is accepted | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| A milestone on the cutoff is rejected | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| A lower bound one day after the cutoff is accepted | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Either milestone inside the window rejects the sample | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| The cutoff clamps to the end of the month | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` version 2025-12-11 retiring 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` version 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| A deprecation that only a footnote shows | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Each rejection fixture trips its own rule | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| A grader that is already deprecated rejects the sample | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| An unauthenticated export is NOT EXECUTED | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Every lifecycle outcome reports zero network calls | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| A chat lesson is accepted only after a passing probe | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| An agent lesson is accepted only after a passing tool round trip | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| A machine without Foundry Local is NOT EXECUTED and nothing is opened | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| A live run leaves an uncached variant alone | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Fixtures

All fixtures are offline JSON with a `description`. None holds a tenant,
subscription, deployment name, key or endpoint.

| Fixture | Content |
|---|---|
| `lifecycle/records.json` | Lifecycle records. The `gpt-5.2`, `gpt-4o-mini` and `mistral-document-ai-2512` records hold values read from the regional model list and the retirement schedule on 2026-12-11 (the `gpt-5.2` deprecation is a lower bound). Every `example-*` record is SYNTHETIC. |
| `lifecycle/records_unauthenticated.json` | An export attempted without signing in. |
| `lifecycle/inventory_eligible.json` | SYNTHETIC samples that are accepted on 2026-12-11. |
| `lifecycle/inventory_regression.json` | The three regression samples, all rejected on 2026-12-11. |
| `lifecycle/inventory_rejections.json` | SYNTHETIC samples that each trip one rule. |
| `lifecycle/inventory_empty.json` | No samples: NOT EXECUTED. |
| `foundry_local/aliases.json` | The shape of `foundry model list -o json`: nine records copied from a real export and three SYNTHETIC `example-*` records for the source, licence and size rules. |
| `foundry_local/variants.json` | The shape of `foundry model list --variants -o json`, with the same real and SYNTHETIC split. |
| `foundry_local/environments.json` | Named Python and SDK combinations, including Python 3.15 and the 2.5.0 and 1.2.4 SDKs. These are descriptions, not real interpreters. |
| `foundry_local/probe_results.json` | Probe results used as test doubles. The two failures are recorded from SDK 2.5.0; the passing and not-cached shapes are constructed. |

The paths in the inventories are placeholders, not files in this repository.
Dates in the real records were read on 2026-12-11 and will go stale: refresh
them from the sources before you rely on them for a new decision.

## What was not verified

- The live Foundry Local probe has not been run against a real SDK. The tests
  exercise it only through a fake SDK (`tests/_fake_sdk.py`).
- It is not verified whether initialising the SDK or listing its catalog makes
  network requests. Treat `--live` as possibly using the network.
- How the SDK catalog maps to the `Public` source is not verified. In one
  recorded run the SDK listed 52 aliases where the CLI listed 53, without
  `deepseek-r1-1.5b`. A live catalog reports that alias as `alias_missing` and a
  CLI export as `no_cpu_variant`. Both reject.
- The output shapes of `az cognitiveservices model list` and of a command that
  lists deployments are not verified.
- The recorded failures use SDK 2.5.0, not the pinned 2.4.1. The
  `lookup_course_topic` probe has not been run on 2.4.1.
- One CPU variant per alias is assumed: the first one listed.
- A date and time without an offset is read as UTC.
- The guard tests are tripwires, not proofs. They look at imports and names and
  cannot show that no code path reaches the network.
- The tests were run on Windows only, on Python 3.10 to 3.15.2. The Python 3.15
  case of the Foundry Local preflight is checked with a described environment,
  not with an SDK on a real 3.15 interpreter, because the pinned SDK does not
  support 3.15.
