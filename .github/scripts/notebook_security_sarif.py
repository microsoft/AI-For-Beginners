import json
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit
from urllib.request import url2pathname


def notebook_path(uri, repository_root):
    parsed = urlsplit(uri)
    if parsed.scheme not in ("", "file"):
        return None

    if parsed.scheme == "file":
        path = Path(url2pathname(unquote(parsed.path)))
        if parsed.netloc:
            path = Path(f"//{parsed.netloc}{path}")
    else:
        path = Path(unquote(uri))

    if not path.is_absolute():
        path = repository_root / path

    try:
        relative_path = path.resolve().relative_to(repository_root.resolve())
    except ValueError:
        return None

    if relative_path.suffix.lower() != ".ipynb":
        return None
    return relative_path.as_posix()


def normalize_artifact_locations(value, repository_root):
    if isinstance(value, dict):
        for key in ("artifactLocation", "location"):
            artifact = value.get(key)
            if isinstance(artifact, dict) and "uri" in artifact:
                relative_path = notebook_path(artifact["uri"], repository_root)
                if relative_path is None:
                    return False
                artifact["uri"] = relative_path
                artifact.pop("uriBaseId", None)

        return all(
            normalize_artifact_locations(child, repository_root)
            for child in value.values()
        )

    if isinstance(value, list):
        return all(
            normalize_artifact_locations(child, repository_root)
            for child in value
        )

    return True


def filter_notebook_security_results(report, repository_root):
    for run in report.get("runs", []):
        run.pop("originalUriBaseIds", None)
        run["artifacts"] = [
            artifact
            for artifact in run.get("artifacts", [])
            if normalize_artifact_locations(artifact, repository_root)
        ]
        run["results"] = [
            result
            for result in run.get("results", [])
            if result.get("ruleId", "").startswith("S")
            and normalize_artifact_locations(result, repository_root)
        ]


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: notebook_security_sarif.py <sarif-file>")

    sarif_path = Path(sys.argv[1])
    repository_root = Path(__file__).resolve().parents[2]
    with sarif_path.open(encoding="utf-8") as sarif_file:
        report = json.load(sarif_file)

    if report.get("version") != "2.1.0":
        raise ValueError("Expected a SARIF 2.1.0 report")

    filter_notebook_security_results(report, repository_root)
    with sarif_path.open("w", encoding="utf-8", newline="\n") as sarif_file:
        json.dump(report, sarif_file, indent=2)
        sarif_file.write("\n")


if __name__ == "__main__":
    main()
