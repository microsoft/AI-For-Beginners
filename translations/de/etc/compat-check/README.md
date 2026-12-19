# Python-Kompatibilitätsprüfer

Verwenden Sie diesen Ordner, um vor einer Änderung der Python-Version im
Kurs eine Frage zu beantworten: **lässt sich jede Anforderungsdatei in einer Lane mit Wheels für
diese Python-Version installieren??**

Der Prüfer fragt den Resolver von pip. Er installiert niemals ein Paket, erstellt niemals
etwas aus dem Quellcode und führt keinen Notebook-Code aus. Ein Laptop mit einer Python-Version
kann daher Python 3.11, 3.12, 3.13, 3.14 und 3.15 unter Windows und
Linux überprüfen. Die Ziel-Python-Version ist lediglich eine Zahl, die pip mitgeteilt wird.

> **Entwurf zur Prüfung durch Maintainer.** Nichts in diesem Ordner wird in CI ausgeführt. Der
> Workflow in `ci-draft/` wird absichtlich außerhalb von `.github/` gehalten.

## Inhalt dieses Ordners

| Pfad | Zweck |
|---|---|
| `check_lane.py` | Der Prüfer. Er verwendet nur die Python-Standardbibliothek. |
| `lanes.json` | Lane-Definitionen, Anforderungssätze, Plattformen und die Liste der erwarteten Fehler. |
| `fixtures/` | Aufgezeichnete Resolver-Läufe, damit die Tests und `--from-fixtures` offline funktionieren. |
| `tests/` | Offline-Unit-Tests. Sie starten pip niemals. |
| `ci-draft/lane-checks.yml` | Entwurf eines GitHub-Actions-Workflows, nicht aktiv. |

## Eine Lane ausführen

1. Erstellen Sie im Stammverzeichnis des Repositorys eine kleine Umgebung für den Prüfer. Verwenden Sie
   Python 3.10 oder neuer: Die Unit-Tests laufen mit 3.10, 3.11, 3.12, 3.13, 3.14
   und 3.15; ältere Versionen wurden nicht getestet. Die Python-Version der Lane muss
   nicht installiert sein.

   ```powershell
   python -m venv .venv-compat
   ```

   Unter Linux oder macOS verwenden Sie `python3 -m venv .venv-compat`, und führen Sie
   `./.venv-compat/bin/python` überall dort aus, wo in den folgenden Befehlen
   `.\.venv-compat\Scripts\python.exe`angegeben ist. Der Prüfer benötigt die `--report`
   Option und wurde nur mit pip 26.1 und 26.3 getestet, verwenden Sie also pip 26 oder neuer.

2. Überprüfen Sie eine oder alle Lanes:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Lesen Sie die Statuszeile für jede Anforderungsdatei (siehe Tabelle unten). Der
   Exit-Code ist `0` wenn jede Datei aufgelöst wird oder ein erwarteter Fehler vorliegt, `1`
   wenn eine Lane-Prüfung fehlgeschlagen ist, und `2` wenn mit dem Tool,
   dem Index oder `lanes.json`etwas nicht stimmt. Ein `2` ist kein Beleg für den Zustand der Lane: Führen Sie die Prüfung erneut aus.

pip liest den Paketindex aus **Ihrer eigenen pip-Konfiguration**. Der Prüfer
akzeptiert keine Indexoption, gibt die Indexadresse niemals aus und
schreibt sie in keine Datei. Fügen Sie keine Indexadresse, kein Token und keine Zugangsdaten zu einer
Datei in diesem Ordner hinzu.

## Ergebnis lesen

| Status | Bedeutung |
|---|---|
| `RESOLVES` | pip hat für jedes Paket unter dieser Python-Version und Plattform ein Wheel gefunden. |
| `NO WHEEL FOR <platform>` | Mindestens eine Anforderung hat kein installierbares Wheel. In den Zeilen zu den Blockern werden das Paket, die Version und der Grund genannt (zum Beispiel `Requires-Python`, kein Wheel für dieses Tag oder nur ein Release Candidate). |
| `CONFLICT` | Für jedes Paket gibt es ein Wheel, aber die Versionsfestlegungen lassen sich nicht alle gleichzeitig erfüllen. Die in Konflikt stehenden Pakete werden genannt. |
| `EXPECTED-FAIL` | Der Satz schlägt fehl, wie `lanes.json` es vorgesehen ist, und der Grund wird ausgegeben. |
| `UNEXPECTED-PASS` | Ein Satz, der als erwarteter Fehler aufgeführt ist, lässt sich jetzt auflösen. Entfernen Sie ihn aus `expected_fail` und feiern Sie. |
| `ERROR` | Es gab ein Problem mit dem Tool oder dem Index (Zeitüberschreitung, HTTP-Fehler). Versuchen Sie es erneut. |

Die Pakettabelle führt jedes aufgelöste Paket mit seiner Version und seinem Wheel-Tag auf.
Ein `*` kennzeichnet ein Paket, das in der Anforderungsdatei steht. Die übrigen wurden
als Abhängigkeiten hinzugefügt.

Ein als `(needed by <package>)` gekennzeichneter Blocker ist eine Abhängigkeit, die pip über
ein anderes Paket ermittelt hat. In pip's Hinweis zu übersprungenen Releases wird nicht genannt, zu welchem Projekt
die einzelnen Releases gehören. Daher verwendet der Prüfer diesen Hinweis nicht für solche Blocker
oder für Blocker, die er bei einer Prüfung mehrerer Anforderungen findet. Er meldet
`no-wheel` es sei denn, pip selbst gibt an, dass das Paket eine andere Python-Version benötigt
. Der Prüfer verwendet den Hinweis nur, wenn er pip zu einer einzelnen Anforderung
allein befragt. Deshalb `--no-diagnose`, das diese Läufe für einzelne Anforderungen überspringt,
ein Paket, dessen neuestes Release eine andere Python-Version benötigt, als `no-wheel`.

Um ein vollständiges Bild für eine Python-Version zu erhalten, prüfen Sie eine Anforderungsdatei direkt:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Um eine Matrix mit mehreren Python-Versionen und Plattformen zu füllen (das dauert eine Weile;
`--record` speichert jede Zelle, und `--reuse` überspringt bereits gespeicherte Zellen):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Verwenden Sie `--list` um alle Anforderungssätze, Plattformen und Lanes anzuzeigen.

## Funktionsweise

Für jede Zelle (ein Anforderungssatz, eine Python-Version, eine Plattform) führt der Prüfer

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

aus und liest den JSON-Bericht aus der Ausgabe von pip. Es wird nichts installiert, und der
Bericht (der Downloadadressen enthält) wird im Arbeitsspeicher gekürzt, sodass diese
Adressen niemals in eine Datei gelangen.

- **Warum es wenig kostet:** Der Index stellt Paketmetadaten bereit, sodass pip keine großen Wheels herunterladen muss,
  um die Abhängigkeiten aufzulösen.
- **Warum `--only-binary=:all:`:** der Kurs keine Pakete auf dem Laptop eines
  Lernenden kompilieren sollte. Ein Paket, für das es nur ein Quellcode-Release gibt, gilt als „kein Wheel“.
- **Umgebungsmarker:** Der Prüfer teilt pip mit, welche `sys_platform`,
  `os_name` und ähnlichen Werte für die Zielplattform gelten. Nur die Marker, die
  in `allowed_marker_overrides` aufgeführt sind, können überschrieben werden.
- **Übersprungene Zeilen:** Wenn der eigene Marker einer Zeile für die Ziel-Python-Version falsch ist, (zum
  Beispiel `foundry-local-sdk>=2.5.0; python_version < "3.15"` geprüft mit 3.15,),
  überspringt pip die Zeile ohne Fehlermeldung. Der Prüfer gibt für jede `note:` übersprungene Zeile eine
  aus, damit ein Marker nicht versehentlich ein fehlendes Wheel verbergen kann. Damit
  pip mit einer deutlichen Fehlermeldung abbricht, lassen Sie eine einfache Mindestversion ohne Marker stehen.
- **Den Verursacher finden:** Wenn eine ganze Datei fehlschlägt, prüft der Prüfer jede
  Anforderung einzeln, entfernt die fehlschlagenden und löst den Rest erneut auf.
  So kann ein Lauf für eine Lane mehrere Blocker nennen (und ein tatsächlicher Konflikt
  von einem fehlenden Wheel unterschieden werden.).
- **Release Candidates:** Wenn sich nur eine Vorabversion installieren lässt, lautet der Status
  „Vorabversion“ `NO WHEEL` es sei denn, der Satz fordert `pre` in `lanes.json`.

### Plattformen

| Name in `lanes.json` | Bedeutung |
|---|---|
| `win_amd64` | Windows auf x86-64. |
| `manylinux2014_x86_64` | Linux mit dem ältesten gängigen Wheel-Tag. |
| `manylinux_2_28_x86_64` | Linux mit aktuellem glibc. Verwenden Sie diese Plattform für Linux-Lanes: NumPy 2.3 und neuere Versionen veröffentlichen nur `manylinux_2_27` und `manylinux_2_28` Wheels; daher liefert `manylinux2014_x86_64` für diese fälschlicherweise „kein Wheel“-Ergebnisse. |
| `macosx_14_0_arm64` | macOS auf Apple Silicon. |

## Eine Lane ändern

Alles befindet sich in `lanes.json`.

1. Um einen Anforderungssatz hinzuzufügen, fügen Sie einen Eintrag unter `requirement_sets`hinzu. Verweisen Sie
   auf eine Datei (`"file": "requirements.txt"`), auf die `pip:` Liste einer Conda-Datei
   (`"file": "environment.yml", "section": "pip"`)oder führen Sie die Zeilen inline auf
   (`"inline": ["numpy>=2"]`).
2. Um den Satz in einer Lane zu verwenden, fügen Sie seinen Namen zur `sets`der Lane hinzu. Diese Sätze müssen sich auflösen lassen.
3. Um ein bekanntes Problem zu dokumentieren, verschieben Sie den Satz nach `expected_fail` zusammen mit den
   Paketen und einer mindestens einen Satz langen Begründung:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Führen Sie die Lane erneut aus. Wenn ein Blocker behoben ist, sehen Sie `UNEXPECTED-PASS`,
   – das ist das Signal, `lanes.json` den Plan zu aktualisieren.

## Läufe für die Tests aufzeichnen

Fixtures sind die Antworten des Resolvers, bei denen alle Adressen entfernt wurden. Für jeden pip-
Lauf speichert ein Fixture die Anforderungszeilen, den Exit-Code, den Fehlertext von pip und
einen gekürzten Bericht: Paketname, Version, Wheel-Dateiname und ob das Paket
angefordert, zurückgezogen oder durch `Requires-Python`eingeschränkt wurde. Es speichert niemals eine Download-
adresse, einen Datei-Hash, die Indexadresse oder einen lokalen Pfad. Zeichnen Sie die Fixtures erneut auf,
nachdem Sie `lanes.json` oder eine Anforderungsdatei geändert haben:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Wiedergeben ohne pip oder Netzwerk:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Ein Fixture ist „veraltet“, wenn sich die Anforderungszeilen, die Python-Version, die
Plattform oder die Markerüberschreibungen geändert haben. Der Prüfer weist darauf hin, statt
zu raten.

## Tests ausführen

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Die Tests laufen offline. Sie überprüfen auch, dass keine ausgelieferte Datei eine URL, einen
Downloadlink, Datei-Hash oder lokalen Pfad enthält.

## Was der Prüfer nicht sagen kann

- **Conda-Pakete.** `pytorch`, `torchvision` und `opencv` in den Conda-Dateien
  sind keine pip-Pakete und werden nicht überprüft. Der
  `conda-pins-proxy` Satz fragt pip nur nach denselben Versionsfestlegungen
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` und so weiter). Die Conda-
  Builds sind getrennt. Betrachten Sie diesen Satz daher als Hinweis, nicht als Beweis.
- **Ob der Code läuft.** Ein aufgelöster Satz kann beim Import oder zur Laufzeit trotzdem fehlschlagen
  . Verwenden Sie `etc/notebook-tests` zum Ausführen von Notebooks.
- **Die Wahrheit der Paketquelle.** Das Ergebnis beschreibt den Paketindex, den Ihr pip
  zu verwenden konfiguriert ist. Ein neueres Wheel kann auf einem anderen Index verfügbar sein, und ein Index
  kann hinter dem öffentlichen Registry zurückliegen.
- **Öffentliche CI.** Von GitHub gehostete Runner verwenden das öffentliche Registry. Ein erfolgreicher Lauf
  dort zeigt, was das öffentliche Registry bereitstellt. Er beweist nicht, dass der Index
  auf Ihrem eigenen Rechner dieselben Dateien bereitstellt.
- **Pakete, die von Git installiert werden.** Anforderungszeilen mit URLs oder Pfaden werden
  absichtlich abgelehnt, damit eine Anforderungsdatei den Prüfer nicht zu einem anderen Index schicken kann.

Wenn Sie einen Lauf vorzeitig abbrechen, löschen Sie den `.compat-check-work` Ordner, den er hinterlässt,
oder wählen Sie einen anderen Speicherort mit `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->