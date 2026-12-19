# Embeddings mit einem lokalen Modell vergleichen

Willkommen! Dieses optionale Zusatzmaterial gehört zu [Lektion 14: Embeddings](../../5-NLP/14-Embeddings/README.md). Damit kannst du ein **Embedding-Modell** (ein Modell, das einen Satz in eine Zahlenliste umwandelt) auf deinem eigenen Computer mit Foundry Local ausprobieren. Für den erforderlichen Ablauf brauchst du weder ein Konto noch einen Schlüssel oder eine Zahlung. Es wird kein Modell heruntergeladen, bevor du zustimmst.

Du vergleichst zwei Möglichkeiten, zu messen, wie ähnlich sich zwei Sätze sind. Die erste ist ein einfaches **Bag-of-Words-Verfahren** , das nur gemeinsame Wörter zählt. Das zweite ist ein echtes Embedding-Modell. Beide werden anhand derselben 20 erfundenen Fragen zur Kursunterstützung bewertet, damit du selbst sehen kannst, wo die beiden versagen.

Keine der anderen Lektionen baut auf dieser auf. Du kannst sie also jetzt überspringen und jederzeit darauf zurückkommen.

## Was du lernen wirst

* Wie du Text mit einem lokalen Embedding-Modell in Vektoren umwandelst und wie ein Vektor aus 1024 Zahlen aussieht
* Wie du die Ähnlichkeit zweier Texte mit **Kosinusähnlichkeit**
* Wie du in wenigen Zeilen Python eine Bag-of-Words-Baseline erstellst, mit der sich das Embedding-Modell vergleichen lässt
* Wie du eine Methode mit **Nearest Neighbor, Leave-One-Out**, bewertest und warum eine Bewertung ihren *Nenner* („15 von 20“ braucht und keine bloße Prozentangabe)
* Wie du eine falsche Antwort von Hand untersuchst und entscheidest, wer den Fehler gemacht hat: die Methode, das Label oder die Daten

## Einige Begriffe

| Begriff | Bedeutung hier |
|---|---|
| Embedding | eine Zahlenliste, die für die Bedeutung eines Textes steht und von einem Modell erstellt wird |
| Vektor | eine beliebige Zahlenliste; hier 1024 Zahlen für das Embedding und 232 Wortzählungen für das Bag-of-Words-Verfahren |
| Kosinusähnlichkeit | eine Zahl von -1 bis 1 dafür, wie sehr zwei Vektoren in dieselbe Richtung zeigen; je höher, desto ähnlicher |
| Bag of words | zählen, wie oft jedes Wort vorkommt, und die Reihenfolge ignorieren |
| nächster Nachbar | das ähnlichste *andere* Element |
| Leave-One-Out | jede Frage wird mit den anderen 19 verglichen, niemals mit sich selbst |
| Gold-Label | die Antwort, die wir vor der Anwendung einer Methode auf die Frage als richtig festgelegt haben |
| Nenner | die Gesamtzahl, auf die sich eine Bewertung bezieht: Bei „15 von 20“ ist der Nenner 20 |
| Alias | der Kurzname eines Modells im Foundry-Local-Katalog |

## Bevor du beginnst

| Was du brauchst | Details |
|---|---|
| Python | 3.11 bis 3.14, der vom festgelegten SDK deklarierte Bereich |
| Speicherplatz | etwa 300 MB für die Python-Pakete sowie 495 MB für den Modelldownload (bei unserem Durchlauf belegte es 511 MB auf dem Datenträger) |
| Arbeitsspeicher | das Skript verwendete bei unserem Durchlauf am Spitzenwert etwa 1,6 GB (1556 MB) |
| Zeit | Plane ein paar Minuten ein. Bei unseren Durchläufen dauerte das Einbetten der 36 Sätze auf der CPU 32 bis 53 Sekunden, und das gesamte Skript 37 bis 58 Sekunden, wenn das Modell bereits heruntergeladen war |
| Konto, Schlüssel oder Zahlung | nichts davon |
| Getestet auf | einem Windows-11-x64-Laptop, auf dem das Modell auf der CPU ausgeführt wurde (siehe Plattformunterschiede) |

Wenn du Python für den Kurs noch nicht eingerichtet hast, beginne mit [So führst du den Code aus](../../0-course-setup/how-to-run.md).

## Installation

Öffne in diesem Ordner ein Terminal (`lessons/X-Extras/X4-Embeddings`) und erstelle eine **virtuelle Umgebung**, einen privaten Ordner für Pakete.

Unter Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

Unter macOS oder Linux (wir haben nur die Windows-Befehle getestet):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` enthält eine Zeile: `foundry-local-sdk==2.4.1; python_version < "3.15"`. Das `==` legt absichtlich eine Version fest: Es ist die Version, die wir getestet haben, und [Lektion X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) erklärt, warum eine neuere Version nicht automatisch besser ist. Wir haben dieses Praktikum nicht mit SDK 2.5.0 ausprobiert. Der Marker `python_version < "3.15"` verhindert, dass pip mit einer Python-Version ausgeführt wird, die das SDK nicht unterstützt; das Skript bricht dann mit einer klaren Meldung ab. Das Paket heißt `foundry-local-sdk`; ein Paket namens `foundry-local` ist etwas anderes.

## Vor dem Herunterladen ansehen

Ein Modell ist eine große Datei, deshalb lädt dieses Praktikum sie niemals heimlich herunter. Sieh dir zuerst an, was dein Katalog anbietet (dies lädt nichts herunter):

```powershell
python 01_compare_embeddings.py --list
```

*Beispielausführung vom 2026-12-12 auf einem Windows-11-x64-Laptop mit Python 3.13.14 und SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Nimm das kleinere. Das 8b-Modell ist mehr als zehnmal so groß, und wir haben es nicht ausgeführt. Es gibt absichtlich keinen Standard-Alias: Du wählst das Modell aus.

Führe das Skript dann mit dem Alias aus. Wenn das Modell fehlt und du nicht zugestimmt hast, gibt es die Fakten aus, meldet, dass nichts heruntergeladen wurde, und wird mit Exitcode 2 beendet:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Stimme mit dem Flag zu. Der Download erfolgt einmalig:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Hinweis zur Modellprüfung des Kurses

Der Kurs enthält eine [Modell-Vorprüfung](../../../etc/model-preflight/README.md) , die ein Modell prüft, bevor eine Lektion es verwendet. Für `qwen3-embedding-0.6b` akzeptierte sie die Katalogangaben (eine CPU-Variante, 495 MB, `apache-2.0`, eine öffentliche Quelle), aber ihre Live-Prüfungen können nur ein Chat-Modell oder ein Modell für Tool-Aufrufe testen. Ein Embedding-Modell konnte sie nicht prüfen und sie lädt niemals etwas herunter. Die Live-Prüfung für dieses Praktikum ist daher das Praktikum selbst: Dieses Skript lehnt ein Modell ab, dessen Aufgabe nicht `embeddings` ist oder dessen Lizenz nicht `apache-2.0` oder `mit`lautet; außerdem haben wir es einmal mit dem echten Modell ausgeführt (siehe „Was wir getestet haben“).

## Schritt 1: Zuerst eine Vorhersage treffen

Öffne `support_questions.json`. Es enthält 20 erfundene Fragen, jede mit einem Gold-Label: `setup`, `notebook`, `concept`, `ethics` oder `other`. Zum Beispiel ist „Was ist der Unterschied zwischen Overfitting und Underfitting?“ `concept`.

Bevor du etwas ausführst, notiere eine Schätzung: Bei wie vielen von 20 Fragen wird der nächste Nachbar dasselbe *gleiche* Label haben, beim Bag-of-Words-Verfahren und beim Embedding-Modell? Führe dann das Praktikum aus und vergleiche.

## Schritt 2: Ausführen

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Das Skript erledigt fünf Dinge, und zwar in dieser Reihenfolge:

1. gibt die Modelldaten aus und überprüft sie;
2. bettet die 20 Fragen und 16 Sätze aus `pairs.json` in einer Anfrage ein und gibt Form und Dauer aus;
3. erstellt für dieselben Texte einen Bag-of-Words-Vektor (ein Vokabular aus 232 Wörtern);
4. findet für jede Frage mit jeder Methode den ähnlichsten *anderen* Frage und prüft die Gold-Labels;
5. gibt die Bewertung jeder Methode, die Paartabelle und die zu überprüfenden Fragen aus.

Nützliche Optionen: `--limit 10` verwendet nur die ersten 10 Fragen (die Bewertung bezieht sich dann auf 10), und `--results-json out.json` speichert die Bewertungen und Zeitmessungen, aber nicht die Vektoren.

*Beispielausführung (Auszug), Windows-11-x64-Laptop, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

In vier Durchläufen auf demselben Computer waren beide Bewertungen gleich (7 von 20 und 15 von 20); nur die Zeiten änderten sich. Dies ist **ein** kleines Experiment: siehe „Ehrliche Grenzen“.

## Schritt 3: Gleiche Bedeutung oder gleiche Wörter?

`pairs.json` enthält 8 erfundene Satzpaare. Vier haben eine gemeinsame Bedeutung, aber nur wenige Wörter (`same_meaning`), und vier haben gemeinsame Wörter, aber nicht dieselbe Bedeutung (`shared_words`). Das Skript gibt für jedes Paar die Kosinusähnlichkeit beider Methoden aus:

| Paar | Art | Bag of words | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Bei den vier `same_meaning` Paaren ergab das Embedding jedes Mal einen höheren Wert als das Bag-of-Words-Verfahren. Bei p05 und p06 ergab das Bag-of-Words-Verfahren den höheren Wert, obwohl sich die Bedeutungen unterscheiden. Betrachte p07 und p08 genau: Das Embedding bewertete p07 mit 0.964, einem hohen Wert für ein Paar, das wir als *ohne* gemeinsame Bedeutung gekennzeichnet haben. Das ist ein Ergebnis, das man untersuchen und nicht verbergen sollte: Öffne `pairs.json` und entscheide, ob das Paar, unser Label oder das Modell dafür verantwortlich ist. Beachte außerdem, dass Kosinuswerte verschiedener Modelle auf unterschiedlichen Skalen liegen. 0.6 bei einem Modell bedeutet also nicht dasselbe wie 0.6 bei einem anderen.

## Schritt 4: Einen Fehler von Hand untersuchen

In unserem Durchlauf hatte die Embedding-Methode 5 Fehler: q03↔q04, q06, q08 und q10. Zum Beispiel hatte q03 („Was ist der Unterschied zwischen Overfitting und Underfitting?“, Gold-Label `concept`) den Nachbarn q04 („Wie kann ein Trainingsdatensatz, in dem einige Gruppen unterrepräsentiert sind, zu unfairen Ergebnissen führen?“, Gold-Label `ethics`) als nächsten Nachbarn mit einer Kosinusähnlichkeit von 0.581, und q04 verwies zurück auf q03. Beide Fragen handeln davon, wie ein Modell aus Daten lernt, daher könnte man über die Labels diskutieren.

Wähle einen eigenen Fehler aus und stelle drei Fragen: Ist das *Modell* falsch, ist das *Label* diskutabel oder sind die *Daten* zu klein, als dass die Methode einen besseren Nachbarn finden könnte? Schreibe zu jeder Frage einen Satz. Nur der erste Fall ist ein Modellfehler.

## So liest du die Ausgabe

* **Eine Bewertung ist eine Anzahl mit einem Nenner.** „15 von 20“ bedeutet, dass bei 15 der 20 Fragen der nächste Nachbar dasselbe Label hatte.
* **Jede `ERR` Zeile** zeigt die Frage, ihren nächsten Nachbarn und die Kosinusähnlichkeit. Prüfe das Gold-Label des Nachbarn.
* **Das Skript endet absichtlich mit einer Warnung:** es ist ein Durchlauf mit einem winzigen Datensatz und zeigt nicht, welche Methode besser ist.

## Übungen

1. **Vokabular ändern.** In `embedding_tools.py`, suche `tokenize` und lasse die Wörter `the`, `a`, `is`, `how` und `i`ausfiltern. Führe die Offline-Tests und anschließend das Praktikum aus. Hat sich die Bewertung des Bag-of-Words-Verfahrens geändert? Gib sie mit ihrem Nenner an.
2. **Ein neues Paar schreiben.** Füge ein neuntes Paar zu `pairs.json` hinzu, bei dem das Bag-of-Words-Verfahren deiner Erwartung nach falschliegt und das Embedding richtig liegt. Führe das Praktikum aus. War deine Vorhersage richtig?
3. **Das Label ändern.** Kopiere `support_questions.json` in eine neue Datei, ändere ein Gold-Label, das deiner Meinung nach diskutabel ist, und führe es mit `--questions your-file.json`aus. Wie hat sich die Bewertung verändert, und was sagt dir das über eine Bewertung anhand von 20 Elementen?
4. **Verwende `--limit`.** Führe es mit `--limit 10`aus. Warum ist eine Bewertung von 10 nicht mit einer Bewertung von 20 vergleichbar?
5. **Das andere Modell ausprobieren.** Wenn du 5773 MB Speicherplatz hast, führe `--list` aus und anschließend den 8b-Alias mit `--consent-download`. Vergleiche die *Arten* von Fehlern. Vergleiche niemals einen Vektor aus einem Modell mit einem Vektor aus einem anderen.

## Ehrliche Grenzen

* **20 Fragen sind viel zu wenige für einen Benchmark.** Eine richtige Antwort mehr oder weniger verändert die Bewertung um 5 Prozentpunkte. Dieselben Autoren haben sowohl die Fragen als auch die Labels verfasst.
* **Ein Durchlauf beweist nichts darüber, welche Methode besser ist.** Das Ergebnis gilt für dieses Modell, diese Daten und diesen Computer.
* **Das Bag-of-Words-Verfahren ist hier die denkbar einfachste Baseline.** Eine bessere Baseline (beispielsweise eine, die seltene Wörter stärker gewichtet,) könnte besser abschneiden, aber wir haben keine solche getestet.
* **Vektoren verschiedener Modelle lassen sich nicht miteinander** vergleichen, weil die Zahlen unterschiedliche Bedeutungen haben.
* **Nur erfundene Daten.** Füge keine echten Nachrichten von Lernenden oder vertrauliche Inhalte in ein Modell ein, es sei denn, du bist dazu berechtigt. Die Prompts bleiben auf deinem Computer, da das Skript zum Einbetten von Text keine Netzwerkaufrufe verwendet. Zum Herunterladen des Modells wird das Netzwerk genutzt, und das SDK kann für seine eigenen Komponenten dennoch Netzwerkverbindungen herstellen. Wir haben den Netzwerkverkehr nicht überprüft.
* **Lizenz prüfen.** Das Lab akzeptiert nur Modelle, deren Metadaten angeben: `apache-2.0` oder `mit`. Die Metadaten sind eine Aussage des Herausgebers.

## Kosten und Sicherheit

| Punkt | Was dich erwartet |
|---|---|
| Kosten | keine. Kein Konto, kein Schlüssel, kein gehosteter Dienst |
| Download | einmalig, etwa 495 MB für `qwen3-embedding-0.6b` (in unserem Durchlauf etwa 511 MB auf der Festplatte) |
| Arbeitsspeicher | in unserem Durchlauf beim Spitzenwert etwa 1,6 GB |
| CPU-Zeit | 32 bis 53 Sekunden, um in unseren vier Durchläufen 36 Sätze einzubetten |
| Speicherort des Modells | in einem Cache-Ordner mit dem Namen des Labs: `.ai-for-beginners-x4` in deinem Benutzerordner, wenn du `--cache-dir` |
| So löschst du es | Schließe alle Programme, die es verwenden, und lösche dann diesen Ordner. Unter Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. Unter macOS oder Linux: `rm -rf ~/.ai-for-beginners-x4`. Überprüfe zuerst den Pfad, da sich das Löschen nicht rückgängig machen lässt |

## Fehlerbehebung

| Was du siehst | Ursache | Was zu tun ist |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Oder pip gibt Folgendes aus: `Ignoring foundry-local-sdk: markers ...` | Deine Python-Version ist neuer, als das SDK unterstützt | Erstelle eine virtuelle Umgebung mit Python 3.11 bis 3.14 und installiere erneut |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | Das SDK fehlt in der Umgebung, in der das Skript ausgeführt wird | Installiere die Anforderungen in dieser Umgebung |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Der Alias ist falsch geschrieben oder wird in deinem Katalog nicht aufgeführt | Führe `--list` aus und kopiere einen Alias daraus. Es wurde nichts heruntergeladen |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Das ist der Zustimmungsschritt, kein Fehler | Stimme mit `--consent-download` |
| `cached: False` zu, obwohl du das Modell bereits heruntergeladen hast | Das SDK hat in einem anderen Ordner gesucht | Füge `--cache-dir <folder with your downloaded models>` |
| Der Durchlauf dauert eine Minute oder länger | Das Einbetten auf einer CPU ist langsam, und auf einem ausgelasteten Computer dauert es noch länger | Warte und schließe Programme, die du nicht brauchst |
| Deine Werte unterscheiden sich von den Beispielen | Eine andere SDK-Version, andere Modelldateien oder andere Hardware | Vergleiche die Zahlen *mit ihren Bezugsgrößen* und die Arten der Fehler |

## Plattformunterschiede

Foundry Local unterstützt laut Dokumentation von Microsoft Windows, macOS (mit Apple-Chips) und Linux. **Wir haben dieses Lab auf einem Windows-11-x64-Laptop mit dem Modell auf der CPU ausgeführt.** Wir haben es weder unter macOS noch unter Linux ausgeführt und keine GPU- oder NPU-Varianten verwendet. Das Lab fordert absichtlich die CPU-Variante an, damit alle Lernenden einen vergleichbaren Durchlauf erhalten.

Auf der Microsoft-Learn-Seite „Generate text embeddings with Foundry Local“ wird eine neuer wirkende Methode zum Auslesen eines Embeddings gezeigt (eine `embedding.dimensions` Eigenschaft). Diese Eigenschaft gibt es im festgelegten SDK 2.4.1 nicht. Deshalb dekodiert dieses Lab die Rohwerte selbst in `01_compare_embeddings.py`. Wenn du auf ein neueres SDK wechselst, führe die Offline-Tests und das Lab erneut aus.

## Was wir getestet haben – und was nicht

| Was | Wie | Status |
|---|---|---|
| Mathematik, Bag of Words, nächster Nachbar, Bewertung, Formatierung, der SDK-Adapter mit einem simulierten SDK, der Zustimmungsablauf und die Dokumente | Die Offline-Tests, ohne SDK und ohne Modell: `python -W error -m unittest discover -s tests`, unter Windows 11 x64 | Ausgeführt: 70 Tests bestanden mit Python 3.11.18, 3.12.16, 3.13.14 und 3.14.10 |
| Das echte Modell | Das Skript, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: vier Durchläufe, der erste mit Download | Ausgeführt |
| `--list`, der unbekannte Alias und der Zustimmungszweig (leerer Cache-Ordner, nichts heruntergeladen) | Python 3.13.14 | Ausgeführt |
| Das 8b-Modell | | **Nicht ausgeführt** |
| macOS, Linux, GPU und NPU | | **Nicht ausgeführt** |
| SDK 2.5.0 | | **Nicht ausgeführt** |
| Die bash-Befehle in dieser README | | **Nicht ausgeführt** |
| Die Vorabprüfungen des Kurses für dieses Modell | Die Katalogprüfungen waren erfolgreich; die Live-Prüfungen gelten nicht für ein Einbettungsmodell (siehe den Hinweis oben) | Teilweise ausgeführt |

## Offline-Tests ausführen

```powershell
python -W error -m unittest discover -s tests
```

Sie benötigen weder ein SDK noch ein Modell und dauern weniger als eine Sekunde.

## Wie es weitergeht

Wenn du stattdessen ein gehostetes Modell ausprobieren möchtest, siehe das [Microsoft-Foundry-Extra](../X3-Foundry/README.md). Dafür ist ein Azure-Abonnement erforderlich, und es können Kosten entstehen. Dieses Lab ist davon unabhängig. Wenn du ein kleines Chatmodell lokal ausführen möchtest, siehe das [Foundry-Local-Extra](../X2-FoundryLocal/README.md).

## Dateien in diesem Ordner

| Datei | Beschreibung |
|---|---|
| `README.md` | Dieses Lab |
| `01_compare_embeddings.py` | Das Befehlszeilenskript und der Foundry-Local-Adapter |
| `embedding_tools.py` | Der Hilfscode: Kosinus, Bag of Words, nächster Nachbar, Bewertung, Formatierung |
| `support_questions.json` | Die 20 erfundenen Fragen mit ihren korrekten Labels (dieselbe Datei wie in X2) |
| `pairs.json` | Die 8 erfundenen Satzpaare |
| `requirements.txt` | Das festgelegte SDK |
| `tests/test_tools.py` | Offline-Tests für den Hilfscode und die Daten |
| `tests/test_lab.py` | Offline-Tests des Skripts mit einem simulierten SDK |
| `tests/test_docs.py` | Offline-Tests, die README und Code auf demselben Stand halten |

## Referenzen

* [Generate text embeddings with Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [What is Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Local SDK reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lektion 14: Embeddings](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->