# Python compatibility checker

Use this folder to answer one question before you change a Python version in
the course: **can every requirement file in a lane be installed from wheels on
that Python?**

The checker asks pip's resolver. It never installs a package, never builds
anything from source and never runs notebook code. A laptop with one Python
can therefore judge Python 3.11, 3.12, 3.13, 3.14 and 3.15 on Windows and
Linux. The target Python is only a number that pip is told about.

> **Draft for maintainer review.** Nothing in this folder runs in CI. The
> workflow in `ci-draft/` is kept outside `.github/` on purpose.

## What is in this folder

| Path | Purpose |
|---|---|
| `check_lane.py` | The checker. It uses only the Python standard library. |
| `lanes.json` | Lane definitions, requirement sets, platforms and the expected-fail list. |
| `fixtures/` | Recorded resolver runs, so the tests and `--from-fixtures` work offline. |
| `tests/` | Offline unit tests. They never start pip. |
| `ci-draft/lane-checks.yml` | Draft GitHub Actions workflow, not active. |

## Run a lane

1. From the repository root, make a small environment for the checker. Use
   Python 3.10 or newer: the unit tests pass on 3.10, 3.11, 3.12, 3.13, 3.14
   and 3.15, and older versions were not tried. The lane's Python does not need
   to be installed.

   ```powershell
   python -m venv .venv-compat
   ```

   On Linux or macOS use `python3 -m venv .venv-compat`, and run
   `./.venv-compat/bin/python` wherever the commands below show
   `.\.venv-compat\Scripts\python.exe`. The checker needs pip's `--report`
   option and was tested only with pip 26.1 and 26.3, so use pip 26 or newer.

2. Check one lane, or all of them:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Read the status line for each requirement file (see the table below). The
   exit code is `0` when every file resolves or is an expected failure, `1`
   when a lane check failed, and `2` when something is wrong with the tool,
   the index or `lanes.json`. A `2` is not evidence about the lane: run it again.

pip reads the package index from **your own pip configuration**. The checker
does not accept an index option, never prints the index address and never
writes it to a file. Do not add an index address, token or credential to any
file in this folder.

## Read the result

| Status | Meaning |
|---|---|
| `RESOLVES` | pip found a wheel for every package on this Python and platform. |
| `NO WHEEL FOR <platform>` | At least one requirement has no installable wheel. The blocker lines name the package, the version and the reason (for example `Requires-Python`, no wheel for this tag, or only a release candidate). |
| `CONFLICT` | Every package has a wheel, but the pins cannot all be met together. The conflicting packages are named. |
| `EXPECTED-FAIL` | The set fails as `lanes.json` says it should, and the reason is printed. |
| `UNEXPECTED-PASS` | A set that is listed as an expected failure now resolves. Remove it from `expected_fail` and celebrate. |
| `ERROR` | The tool or the index had a problem (timeout, HTTP error). Run again. |

The package table lists each resolved package with its version and wheel tag.
A `*` marks a package that is written in the requirement file. The others were
pulled in as dependencies.

A blocker marked `(needed by <package>)` is a dependency that pip met through
another package. pip's note about skipped releases does not name the project that
each release belongs to, so the checker does not use that note for such a blocker,
or for any blocker that it finds in a run of several requirements. It reports
`no-wheel` unless pip itself says that the package needs a different
Python. The checker uses the note only when it asks pip about one requirement
alone. That is why `--no-diagnose`, which skips those single-requirement runs,
shows a package whose newest release needs another Python as `no-wheel`.

To get the full picture for one Python, check a requirement file directly:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

To fill in a matrix of several Pythons and platforms (this takes a while;
`--record` saves each cell, and `--reuse` skips cells that are already saved):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Use `--list` to see every requirement set, platform and lane.

## How it works

For each cell (one requirement set, one Python, one platform) the checker runs

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

and reads the JSON report from pip's output. Nothing is installed, and the
report (which holds download addresses) is trimmed in memory, so those
addresses never reach a file.

- **Why it is cheap:** the index serves package metadata, so pip does not
  download large wheels to resolve them.
- **Why `--only-binary=:all:`:** the course should not compile packages on a
  learner's laptop. A package that only has a source release counts as "no wheel".
- **Environment markers:** the checker tells pip which `sys_platform`,
  `os_name` and similar values apply to the target platform. Only the markers
  listed in `allowed_marker_overrides` can be overridden.
- **Skipped lines:** if a line's own marker is false on the target Python (for
  example `foundry-local-sdk>=2.5.0; python_version < "3.15"` checked on 3.15),
  pip skips the line without any error. The checker prints a `note:` for every
  skipped line, so a marker cannot hide a missing wheel by accident. To make
  pip fail loudly, keep a plain lower bound and leave the marker off.
- **Finding the culprit:** when a whole file fails, the checker tests each
  requirement alone, removes the ones that fail, and resolves the rest again.
  That is how one lane run can name several blockers (and how a real conflict
  is told apart from a missing wheel).
- **Release candidates:** if only a pre-release can be installed, the status
  is `NO WHEEL` unless the set asks for `pre` in `lanes.json`.

### Platforms

| Name in `lanes.json` | What it stands for |
|---|---|
| `win_amd64` | Windows on x86-64. |
| `manylinux2014_x86_64` | Linux with the oldest common wheel tag. |
| `manylinux_2_28_x86_64` | Linux with a current glibc. Use this one for Linux lanes: NumPy 2.3 and newer publish only `manylinux_2_27` and `manylinux_2_28` wheels, so `manylinux2014_x86_64` shows false "no wheel" results for them. |
| `macosx_14_0_arm64` | macOS on Apple silicon. |

## Change a lane

Everything lives in `lanes.json`.

1. To add a requirement set, add an entry under `requirement_sets`. Point it
   at a file (`"file": "requirements.txt"`), at the `pip:` list of a conda file
   (`"file": "environment.yml", "section": "pip"`), or list the lines inline
   (`"inline": ["numpy>=2"]`).
2. To use it in a lane, add its name to the lane's `sets`. Those sets must resolve.
3. To record a known problem, move the set to `expected_fail` with the
   packages and a reason of at least a sentence:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Run the lane again. When a blocker clears you will see `UNEXPECTED-PASS`,
   which is the signal to update `lanes.json` and the plan.

## Record the runs for the tests

Fixtures are the resolver's answers with every address removed. For each pip
run a fixture keeps the requirement lines, the exit code, pip's error text and
a trimmed report: package name, version, wheel file name, and whether it was
requested, yanked, or limited by `Requires-Python`. It never keeps a download
address, a file hash, the index address or a local path. Record them again
after you change `lanes.json` or a requirement file:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Replay without pip or a network:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

A fixture is "stale" when the requirement lines, the Python version, the
platform or the marker overrides have changed. The checker says so instead of
guessing.

## Run the tests

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

The tests are offline. They also check that no shipped file contains a URL, a
download link, a file hash or a local path.

## What the checker cannot tell you

- **Conda packages.** `pytorch`, `torchvision` and `opencv` in the conda files
  are not pip packages and are not checked. The
  `conda-pins-proxy` set only asks pip about the same version pins
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` and so on). The conda
  builds are separate, so treat that set as a hint, not as proof.
- **Whether the code runs.** A resolved set can still fail at import or run
  time. Use `etc/notebook-tests` to run notebooks.
- **The upstream truth.** The result describes the package index that your pip
  is configured to use. A newer wheel may exist on another index, and an index
  can lag behind the public registry.
- **Public CI.** GitHub-hosted runners use the public registry. A green run
  there shows what the public registry serves. It does not prove that the index
  on your own machine serves the same files.
- **Packages that install from Git.** Requirement lines with URLs or paths are
  refused on purpose, so a requirement file cannot send the checker to another index.

If you stop a run early, delete the `.compat-check-work` folder it leaves
behind, or choose another place with `--work-dir`.
