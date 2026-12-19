# Reproduzierbare Notebook-Ausführung

Dieser Runner hilft Mitwirkenden zu zeigen, welche Notebook-Zellen tatsächlich ausgeführt wurden,
mit welcher Quellrevision und Python-Umgebung. Er speichert ausgeführte Notebook-Kopien
und einen JSON-Bericht, ohne die Quell-Notebooks zu ersetzen.

Eine erfolgreiche Ausführung ist kein Beweis für die Qualität des Modells. Prüfen Sie neben dem Ausführungsbericht auch
die Lernziele, die Evaluierungsmethode und die gemessenen Ergebnisse.
Übersetzungsordner werden immer ausgeschlossen.

## Eine isolierte Umgebung vorbereiten

Verwenden Sie die Python-Version, die für die Lektion geeignet ist, die Sie überprüfen. Eine virtuelle
Umgebung hält ihre Pakete getrennt von anderen Lektionen und Ihrem System-
Python. Installieren Sie zuerst die kompatiblen Abhängigkeiten der Lektion und anschließend die Harness-
Tools aus diesem Ordner.

Zum Beispiel in PowerShell aus dem Repository-Stammverzeichnis:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Verwenden Sie für Installationen die von Ihrer Organisation genehmigte Paketquelle oder den genehmigten Routing-Wrapper.
Fügen Sie keine internen Paketquellen-URLs oder Zugangsdaten in Requirements-Dateien ein.
Der Runner installiert keine Pakete und lädt keinen PR-Code für Sie herunter.

Die Harness-Tools umfassen weder PyTorch noch TensorFlow, Datensätze oder Modellgewichte.
Verwenden Sie für jeden inkompatiblen Abhängigkeits-Stack eine eigene Umgebung. Vermischen Sie nicht
die Umgebungen der TensorFlow- und PyTorch-Lektionen, nur um alle Testsuiten mit einem einzigen
Befehl auszuführen.

## Ein vollständiges Notebook ausführen

Prüfen Sie zuerst den Notebook-Code: Bei seiner Ausführung können Daten heruntergeladen und Dateien im
Lektionsverzeichnis erstellt sowie auf Ihre Umgebung zugegriffen werden. Der Runner ist keine Sandbox.
Jedes Notebook erhält einen frischen Kernel, der dieselbe Python ausführbare Datei verwendet, mit der
der Runner gestartet wird – unabhängig vom gespeicherten Kernel-Namen des Notebooks.

Das Quellverzeichnis kann dieser Checkout oder ein separater Checkout der exakten PR-
Wählen Sie ein neues Nachweisverzeichnis **außerhalb** dieses Checkouts:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Verwenden Sie `--notebook` mehrmals, um mehrere Notebooks auszuführen. Alternativ können Sie
eine vordefinierte Testsuite auswählen:

| Testsuite | Quellabdeckung | Zugehöriger PR |
|---|---|---|
| `nlp` | Sieben NLP-Notebooks für PyTorch, einschließlich GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch-NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Einführung in Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensim-Embeddings | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Diese Testsuiten geben Pfade an, keine genehmigten oder zusammengeführten Implementierungen. Ein Notebook, das
im ausgewählten Checkout fehlt, führt ausdrücklich zu einem Fehler, statt übersprungen zu werden.
Verweisen Sie `--root` beim Testen eines Beitrags auf den passenden geprüften PR-Checkout.
Lassen Sie das Harness-Skript auf diesem Branch und führen Sie es für diese separate Quelle aus:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` ist ein Limit in Sekunden **pro Zelle**, einschließlich Training/und Downloads
von Zellen. Ein Fehler oder Timeout führt zu einem Exit-Code ungleich null und bewahrt das
teilweise ausgeführte Notebook. Vorhandene Nachweisverzeichnisse werden niemals überschrieben.
Notebook-Tags wie `skip-execution` oder `raises-exception` verbergen keine Fehler.

## Smoke-Testergebnisse korrekt einordnen

Ein Smoke-Test führt nur die ersten wenigen nicht leeren Codezellen aus. Damit lässt sich ein Import- oder
Einrichtungsfehler schnell aufdecken, aber nicht feststellen, ob Training,
Evaluierung oder spätere Übungen funktionieren.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Im Bericht steht `smoke_passed`, niemals `passed`, selbst wenn das Notebook kürzer ist
als das Smoke-Limit. Ein vollständiger Lauf akzeptiert niemals `--max-cells`. Keine der beiden Ausführungsarten
schreibt Modelle stillschweigend um, verringert Epochenzahlen oder ersetzt nicht verfügbare Assets.

## Die Nachweise interpretieren

Lesen Sie `report.json` zusammen mit den ausgeführten Notebooks unter `notebooks/`.
Die Berichte enthalten die Git-Revision und das Dirty-Flag, SHA-256-Hashes der Quelle, die Python-
ausführbare Datei, ihre/Version, installierte Paketversionen, den angeforderten Seed, das/Gerät, die Anzahl der Zellen,
die verstrichene Zeit, die Konsistenz der Abhängigkeiten und Ausführungsfehler.

Der Runner löscht vor der Ausführung gespeicherte Ausgaben, verlangt, dass `pip check` erfolgreich durchläuft,
verwendet standardmäßig CUDA-Einstellungen, bei denen die CPU sichtbar ist, und setzt Python sowie alle installierten
NumPy- und/PyTorch-Pakete vor jedem Notebook zurück. Verwenden Sie `--device auto` um die
GPU-Sichtbarkeit Ihrer Umgebung beizubehalten und `--seed` um den anfänglichen Seed zu ändern. Notebook-Code
kann diese Einstellungen überschreiben; dokumentieren Sie sein Verhalten. Zufalls-Seeds allein garantieren
keine identischen Ergebnisse auf unterschiedlichen Hardwarekonfigurationen, mit verschiedenen Paketversionen oder Datensätzen.

Verwenden Sie für die Reproduzierbarkeit einen sauberen Checkout und bewahren Sie neben der Versionsübersicht auch
die Spezifikation der kompatiblen Umgebung auf. Ein Dirty-Flag warnt davor, dass sich
die Quelle nicht allein anhand des Commits reproduzieren lässt: Bewahren Sie auch den geprüften Patch auf.
Paketübersichten enthalten Namen und/Versionen, keine URLs privater Registries.
Ausgaben und Fehlermeldungen aus der Ausführung können dennoch vertrauliche Informationen enthalten;
prüfen Sie die Artefakte, bevor Sie sie weitergeben.

Führen Sie für die geprüften Beiträge zusätzlich folgende Prüfungen durch:

| Bereich | Zusätzlich zur erfolgreichen Ausführung zu prüfende Nachweise |
|---|---|
| NLP-Abhängigkeiten | Unterstützte Python-Version, saubere Auflösung der Abhängigkeiten, tatsächlich verwendete Modelle und ausgelassene Downloads vortrainierter Vektoren. Ein geänderter oder unvollständiger Lauf ist kein unveränderter vollständiger Lauf. |
| DQN | Training/Evaluierungsbelohnungen, Anzahl der Episoden, Seed und gemessene CPU-Laufzeit. Leiten Sie aus dem Ausbleiben von Ausnahmen keine Konvergenz ab. |
| NER | Einheitliche Behandlung ungültiger/oder verwaister BIO-Tags im Entity-Decoder und bei der Evaluierung; ein kleines explizites Beispiel sowie Entity-Scores für zurückgehaltene Daten. |
| Lightning | Tatsächliche Aufrufe der Trainings-, Validierungs- und Testschleifen; Logger-/und Plot-Ausgabe. `trainer.fit(...)` führt die Testschleife nicht aus. |
| Gensim | Artikel, die nur unbekannte Wörter enthalten, leeres Batching und unabhängige initiale Embeddings für jeden Vergleich. |

Der Runner dokumentiert, was geschehen ist; er zertifiziert diese wissenschaftlichen
Prüfungen nicht automatisch und erklärt inkompatible Paketkombinationen nicht für sicher.

## Das Harness testen

Die Runner-Tests führen winzige, generierte Notebooks in temporären Git-Repositories aus.
Zusätzliche Tests der Lektionslogik laden tatsächliche Definitionen aus den Notebooks zur PyTorch-
Einführung und zu genetischen Algorithmen und verwenden bei Bedarf leichtgewichtige Tensor-Doubles.
Sie benötigen die Harness-Abhängigkeiten, aber keine ML-Pakete,
Datensätze oder Modelldownloads.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Die Tests decken die Erhaltung der Quelle, die Auswahl des Arbeitsverzeichnisses des/Interpreters,
frische Kernel, sichtbare Zellfehler und Timeouts, fehlende Notebooks, explizite Smoke-Berichte,
Abhängigkeitskonflikte und ausgeschlossene Pfade ab.
Die Lektionsprüfungen decken Parameter-/und Gradientenaktualisierungen, Backtracking für das N-Damen-Problem und
die Ausgabe der PyTorch-Segmentierungsmodelle ab. Für Letzteres lesen sie den
Notebook-Quelltext und prüfen, ob die Modelle Rohwerte zurückgeben, wie es der Loss und
der Schwellenwert für die Maske erwarten. Sie belegen weder eine tatsächliche PyTorch-Ausführung noch
die Konvergenz des Trainings.

Für die zusätzlichen Regressionstests der NLP-Hilfsfunktionen und NER wird außerdem NumPy aus den Lektionsabhängigkeiten benötigt,
aber weder PyTorch noch TensorFlow, Datensätze oder Modelldownloads:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Diese Tests laden die tatsächlichen Hilfsfunktionen und Notebook-Vorbereitungs-/und Evaluierungs-
zellen. Leichtgewichtige Framework-Doubles prüfen verlustgewichtete Stichproben, unbekannte
Tokens, zurückgehaltene Satzaufteilungen und Padding-Masken; die Ausführung mit dem vollständigen Framework
bleibt ein separater Validierungsschritt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->