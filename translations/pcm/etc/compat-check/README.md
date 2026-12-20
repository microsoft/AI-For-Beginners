# Checker wey dey check Python compatibility

Use dis folder answer one question before you change Python version for
di course: **fit install every requirement file for one lane from wheels on
dat Python?**

Di checker dey ask pip resolver. E no dey install package, build
anything from source, or run notebook code. So laptop wey get one Python
fit check Python 3.11, 3.12, 3.13, 3.14 and 3.15 for Windows and
Linux. Di target Python na just number wey dem tell pip about.

> **Draft for maintainer review.** Nothing for dis folder dey run for CI. Di
> workflow for `ci-draft/` dey outside `.github/` on purpose.

## Wetin dey inside dis folder

| Path | Wetin e do |
|---|---|
| `check_lane.py` | Di checker. E dey use only Python standard library. |
| `lanes.json` | Lane definitions, requirement sets, platforms and list of expected failures. |
| `fixtures/` | Resolver runs wey dem record, so di tests and `--from-fixtures` dey work offline. |
| `tests/` | Offline unit tests. Dem no dey start pip. |
| `ci-draft/lane-checks.yml` | Draft GitHub Actions workflow, e no dey active. |

## Run one lane

1. From repository root, make small environment for di checker. Use
   Python 3.10 or newer: di unit tests dey pass for 3.10, 3.11, 3.12, 3.13, 3.14
   and 3.15, and dem never try older versions. No need install di lane Python.
   On Linux or macOS use

   ```powershell
   python -m venv .venv-compat
   ```

   For Linux or macOS use `python3 -m venv .venv-compat`, and run
   `./.venv-compat/bin/python` anywhere di commands below show
   `.\.venv-compat\Scripts\python.exe`. Di checker need pip `--report`
   option and dem test am only with pip 26.1 and 26.3, so use pip 26 or newer.

2. Check one lane, or all of dem:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Read di status line for each requirement file (see di table below). Di
   exit code na `0` when every file resolve or na expected failure, `1`
   when lane check fail, and `2` when something no dey right with di tool,
   di index or `lanes.json`. A `2` no be evidence about di lane: run am again.

pip dey read package index from **your own pip configuration**. Di checker
no dey accept index option, print index address, or write am to file. No
add index address, token or credential to any
file for dis folder.

## Read di result

| Status | Meaning |
|---|---|
| `RESOLVES` | pip find wheel for every package for dis Python and platform. |
| `NO WHEEL FOR <platform>` | At least one requirement no get installable wheel. Di blocker lines name di package, version and reason (for example `Requires-Python`, no wheel for dis tag, or na release candidate only). |
| `CONFLICT` | Every package get wheel, but di pins no fit work together. Dem name di packages wey dey conflict. |
| `EXPECTED-FAIL` | Di set fail as `lanes.json` talk say e suppose, and dem print di reason. |
| `UNEXPECTED-PASS` | Set wey dem list as expected failure don resolve now. Remove am from `expected_fail` and celebrate. |
| `ERROR` | Di tool or di index get problem (timeout, HTTP error). Run am again. |

Di package table list every package wey resolve with its version and wheel tag.
A `*` show say dem write di package for di requirement file. Dem pull di others
in as dependencies.

A blocker wey dem mark `(needed by <package>)` na dependency wey pip reach through
another package. Pip note about skipped releases no name di project wey
each release belong to, so di checker no dey use dat note for dis kind blocker,
or for any blocker wey e find when e run several requirements. E report
`no-wheel` unless na pip itself talk say di package need different
Python. Di checker dey use di note only when e ask pip about one requirement
by itself. Na why `--no-diagnose`, wey dey skip those single-requirement runs,
show package wey newest release need another Python as `no-wheel`.

To see di full picture for one Python, check one requirement file direct:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

To fill matrix for several Pythons and platforms (dis one go take time;
`--record` save each cell, and `--reuse` skip cells wey dem don save already):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Use `--list` to see every requirement set, platform and lane.

## How e dey work

For each cell (one requirement set, one Python, one platform) di checker dey run

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

and read JSON report from pip output. E no install anything, and e
dey trim di report (wey hold download addresses) for memory, so those
addresses no go enter any file.

- **Why e cheap:** di index dey serve package metadata, so pip no dey
  download big wheels to resolve dem.
- **Why `--only-binary=:all:`:** di course no suppose compile packages for
  learner laptop. Package wey get source release only count as "no wheel".
- **Environment markers:** di checker dey tell pip which `sys_platform`,
  `os_name` and similar values dey apply to di target platform. E fit override only markers
  wey dem list for `allowed_marker_overrides` .
- **Skipped lines:** if line own marker na false for target Python (for
  example `foundry-local-sdk>=2.5.0; python_version < "3.15"` checked for 3.15),
  pip go skip di line without any error. Di checker dey print `note:` for every
  skipped line, so marker no fit hide missing wheel by mistake. To make
  pip fail loud, keep plain lower bound and no put marker.
- **Find di culprit:** when whole file fail, di checker dey test each
  requirement by itself, remove di ones wey fail, then resolve di rest again.
  Na so one lane run fit name several blockers (and how dem dey tell real conflict
  from missing wheel).
- **Release candidates:** if na pre-release only dem fit install, di status
  na `NO WHEEL` unless di set dey ask for `pre` inside `lanes.json`.

### Platforms

| Name for `lanes.json` | Wetin e mean |
|---|---|
| `win_amd64` | Windows for x86-64. |
| `manylinux2014_x86_64` | Linux with di oldest common wheel tag. |
| `manylinux_2_28_x86_64` | Linux with current glibc. Use dis one for Linux lanes: NumPy 2.3 and newer dey publish only `manylinux_2_27` and `manylinux_2_28` wheels, so `manylinux2014_x86_64` dey show wrong "no wheel" results for dem. |
| `macosx_14_0_arm64` | macOS for Apple silicon. |

## Change one lane

Everything dey inside `lanes.json`.

1. To add requirement set, add one entry under `requirement_sets`. Point am
   to one file (`"file": "requirements.txt"`), to di `pip:` list for one conda file
   (`"file": "environment.yml", "section": "pip"`), or list di lines inside
   (`"inline": ["numpy>=2"]`).
2. To use am for lane, add its name to di lane `sets`. Those sets must resolve.
3. To record known problem, move di set go `expected_fail` with di
   packages and reason wey get at least one sentence:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Run di lane again. When blocker clear, you go see `UNEXPECTED-PASS`,
   wey be di sign to update `lanes.json` and di plan.

## Record di runs for di tests

Fixtures na di resolver answers with every address removed. For each pip
run, one fixture keep di requirement lines, exit code, pip error text and
trimmed report: package name, version, wheel file name, and whether dem
request am, yank am, or limit am by `Requires-Python`. E no dey keep download
address, file hash, index address or local path. Record dem again
after you change `lanes.json` or one requirement file:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Replay am without pip or network:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Fixture na "stale" when dem don change di requirement lines, Python version,
platform or marker overrides. Di checker go tell you instead of
guessing.

## Run di tests

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Di tests dey work offline. Dem also check say no shipped file get URL,
download link, file hash or local path.

## Wetin di checker no fit tell you

- **Conda packages.** `pytorch`, `torchvision` and `opencv` for di conda files
  no be pip packages, and dem no dey check. Di
  `conda-pins-proxy` set just dey ask pip about di same version pins
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` and so on). Di conda
  builds dey separate, so use dat set as hint, no be proof.
- **Whether di code go run.** Set wey resolve fit still fail for import or run
  time. Use `etc/notebook-tests` to run notebooks.
- **Di real thing upstream.** Di result describe di package index wey your pip
  set to use. Another index fit get newer wheel, and one index
  fit dey behind di public registry.
- **Public CI.** GitHub-hosted runners dey use di public registry. Green run
  there show wetin di public registry dey serve. E no prove say di index
  for your own machine dey serve di same files.
- **Packages wey dem install from Git.** Dem dey refuse requirement lines wey get URLs or paths
  on purpose, so requirement file no fit send di checker go another index.

If you stop run before e finish, delete di `.compat-check-work` folder wey e leave
behind, or choose another place with `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->