# Ein kleines Sprachmodell mit Foundry Local auf dem eigenen Computer ausführen

Willkommen! Dieses optionale Zusatzmodul zeigt Ihnen, wie Sie ein **Sprachmodell** (ein Programm, das Text liest und Text schreibt) vollständig **auf Ihrem eigenen Computer**. Für den erforderlichen Ablauf brauchen Sie weder ein Konto noch einen Schlüssel oder eine Zahlung. Ein Modell wird erst heruntergeladen, wenn Sie zustimmen.

Sie geben dem Modell zwei kleine Aufgaben. Zuerst sortiert es 20 erfundene Fragen zur Kursunterstützung in fünf Kategorien, und Sie **bewerten** seine Antworten mit einfachen Python-Regeln. Zweitens beantwortet es eine Frage, indem es eine winzige, schreibgeschützte Suchfunktion fragt (ein **Tool**) welche Lektion ein Thema behandelt. Ein sehr kleines Modell macht viele Fehler, und genau darum geht es in dieser Lektion: Sie messen die Fehler, lesen einige davon selbst und entscheiden, wie weit Sie dem Modell vertrauen können.

Keine der anderen Lektionen setzt diese voraus. Sie können sie also jetzt überspringen und jederzeit darauf zurückkommen.

## Was Sie lernen werden

* Was Foundry Local ist und wie Sie ein Modell mit seinem Python-SDK ausführen
* Wie Sie sich die Fakten zu einem Modell ansehen (Größe, Lizenz, Gerät) *bevor* Sie dem Herunterladen zustimmen
* Wie Sie eine Chatnachricht senden und die Antwort, die Tokenanzahl und die Zeitangaben auslesen
* Wie Sie ein Modell anhand von 20 gekennzeichneten Fragen bewerten und warum eine Bewertung ihren *Nenner* („6 von 20“ braucht und nicht nur einen Prozentwert)
* Wie Sie eine falsche Antwort selbst überprüfen und entscheiden, ob es ein Modellfehler, eine diskutierbare Kennzeichnung oder ein Problem mit der Bewertungslogik ist
* Wie ein Modell sicher ein Tool aufrufen kann: Argumente prüfen, eine schreibgeschützte Funktion ausführen und das Ergebnis zurücksenden

## Was ist Foundry Local?

**Foundry Local** ist eine Microsoft-Laufzeitumgebung, mit der KI-Modelle auf Ihrem eigenen Gerät ausgeführt werden. Sie bietet ein Python- **SDK** (Software Development Kit: ein Paket, mit dem Ihr Code die Laufzeitumgebung verwenden kann), einen Katalog mit Modellen, die für alltägliche Computer vorbereitet sind, und die automatische Nutzung Ihrer Hardware, wobei die CPU als Ausweichlösung dient. Jedes Modell kann in mehreren *Varianten*. Eine Variante ist ein Modell-Build für eine bestimmte Hardwareart: den Prozessor (CPU)eine Grafikkarte (GPU) oder eine Neural Processing Unit (NPU). In dieser Lektion wird immer die CPU-Variante angefordert, damit alle Lernenden dieselbe Art von Ausführung erhalten.

Mit dem SDK läuft das Modell **in Ihrem eigenen Python-Programm**, sodass Sie keinen separaten Server starten müssen. Foundry Local bietet auch ein Befehlszeilentool (das sich noch in der Vorschau befindet) und einen optionalen lokalen Webserver. In dieser Lektion wird keines von beiden verwendet.

Ist es privat? In der Dokumentation von Microsoft steht, dass Eingabeaufforderungen und Antworten auf dem Gerät verarbeitet werden und Foundry Local weiterhin das Netzwerk zum Herunterladen von Modellen und Komponenten sowie für optionale Diagnosen nutzen kann. Ein Azure-Abonnement ist nicht erforderlich. Bei lokaler Ausführung bleibt Ihr Text auf Ihrem Computer. Das macht ein Modell aber weder korrekt noch harmlos. Lesen Sie daher den Abschnitt „Verantwortungsvolle Nutzung“, bevor Sie ein Modell für etwas Reales verwenden.

Ein paar Begriffe, die in dieser Lektion verwendet werden:

| Begriff | Bedeutung hier |
|---|---|
| Modell | die große Zahlendatei, die Ihren Text in eine Antwort umwandelt |
| Alias | der Kurzname eines Modells im Katalog, zum Beispiel `qwen2.5-0.5b` (das `0.5b` bedeutet etwa eine halbe Milliarde anpassbarer Zahlen, was winzig ist im Vergleich zu den Modellen hinter gehosteten Chatdiensten) |
| Token | ein kleines Textstück, ungefähr ein kurzes Wort oder ein Wortteil |
| Goldlabel | die Antwort, die wir als richtig festgelegt haben *bevor* ein Modell die Frage gesehen hat |
| Nenner | die Gesamtzahl, auf die sich eine Bewertung bezieht: Bei „6 von 20“ ist 20 der Nenner |
| Tool | eine gewöhnliche Funktion, die das Modell Ihren Code bitten kann, *aufzurufen* auszuführen |

## Vorbereitung

| Was Sie brauchen | Details |
|---|---|
| Python | 3.11 bis 3.14, der vom festgelegten SDK unterstützte Bereich. Wir haben die Lektion mit dem echten Modell unter Python 3.13.14 und die Komponententests mit allen Versionen dieses Bereichs ausgeführt (siehe [Was wir getestet haben und was nicht](#what-we-tested-and-what-we-did-not)) |
| Speicherplatz | etwa 300 MB für die Python-Pakete sowie 822 MB für das getestete Modell, sobald Sie dem Herunterladen zustimmen |
| Arbeitsspeicher | Das Skript verwendete bei unseren Läufen maximal etwa 1,6 GB |
| Zeit | Planen Sie ein paar Minuten ein. Bei unseren Läufen brauchte das SDK zum Starten 20 bis 36 Sekunden und die gesamte Lektion 97 Sekunden (unser schnellster Skriptlauf) bis zu 213 Sekunden (der Notebook-Lauf) auf einem ausgelasteten Computer |
| Konto, Schlüssel oder Zahlung | keines davon |
| Getestet auf | einem Windows-11-x64-Laptop, auf dem das Modell auf der CPU ausgeführt wurde (siehe Plattformunterschiede) |

Falls Sie Python für den Kurs noch nicht eingerichtet haben, beginnen Sie mit [So führen Sie den Code aus](../../0-course-setup/how-to-run.md).

## Installation

Öffnen Sie in diesem Ordner ein Terminal (`lessons/X-Extras/X2-FoundryLocal`) und erstellen Sie eine **virtuelle Umgebung**. Das ist ein privater Paketordner, damit diese Lektion Ihre anderen Python-Umgebungen nicht verändert.

Unter Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

Unter macOS oder Linux (Wir haben nur die Windows-Befehle getestet):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` muss eine Version zwischen 3.11 und 3.14 ausgeben. Wenn Sie stattdessen die Conda-Umgebung des Kurses verwenden, führen Sie `python --version` dort aus, denn dieses SDK lässt sich nicht mit älteren oder neueren Versionen installieren. `pip install -r requirements.txt` installiert anschließend das SDK und seine Abhängigkeiten. Das ist der einzige Installationsschritt. Sie müssen das Foundry-Local-Befehlszeilentool nicht installieren.

Das Skript benötigt nichts Weiteres. Um das **Notebook** aus einer neuen virtuellen Umgebung auszuführen, benötigt diese Umgebung außerdem einen Notebook-Kernel: Führen Sie `pip install ipykernel` dort (Wir haben das Notebook mit `ipykernel` 7.4.0)ausgeführt. Oder verwenden Sie die Conda-Umgebung des Kurses, in der es bereits enthalten ist.

### Warum genau diese SDK-Version?

`requirements.txt` enthält eine Zeile: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** legt absichtlich eine Version fest. Wir haben die neueste Version gewählt, die unsere Prüfungen bestanden hat – nicht die neueste verfügbare Version: Am 11.12.2026 war 2.5.0 die neueste Version im von uns verwendeten Paketindex. In einem kleinen Tooltest, der nicht zu diesem Ordner gehört (ein Wetter-Tool und eine zweite Anfrage, die das Tool-Ergebnis zurücksendet), verwendete 2.4.1 das Ergebnis in seiner Antwort, aber 2.5.0 führte denselben Tool-Aufruf aus und antwortete anschließend: „Es tut mir leid, aber bei dieser Anfrage kann ich nicht helfen.“ Wir haben diesen Test am 11.12.2026 mit 2.4.1 und 2.5.0 ausgeführt. Frühere Prüfungen mit 2.2.1, 2.3.0, 2.3.1 und 2.4.0 ergaben ebenfalls eine richtige Antwort; wir haben sie nicht wiederholt. Einfacher Chat funktionierte mit 2.5.0. Der Test verwendete ein sehr kleines Modell. Daher können wir nicht sagen, ob größere Modelle betroffen sind, und wir haben das Skript dieser Lektion nicht mit 2.5.0 ausgeführt. Wir legen 2.4.1 fest. Wenn Sie später ein neueres SDK verwenden möchten, führen Sie die Komponententests und den Tool-Schritt erneut aus, bevor Sie ihm vertrauen.
* **`; python_version < "3.15"`** ist ein *Marker*. Er weist pip an, diese Zeile nur unter Python-Versionen vor 3.15 zu verwenden, da die Metadaten des SDK angeben, dass Python 3.11 bis 3.14 unterstützt wird. Unter Python 3.15 gibt pip `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` aus und installiert nichts. Anschließend wird das Skript mit einer verständlichen Meldung beendet (siehe Fehlerbehebung).
* Das Paket heißt **`foundry-local-sdk`**. Ein Paket namens `foundry-local` (ohne `-sdk`) ist nicht dieses SDK. Installieren Sie es also nicht.

### Installation überprüfen (Es wird kein Modell heruntergeladen)

```powershell
python foundry_local_labeller.py --list
```

Damit wird Foundry Local gestartet, es werden die Modelle ausgegeben, die diese Lektion verwenden kann, und es wird kein Modell heruntergeladen. Bei unseren Läufen dauerte der erste Start 20 bis 36 Sekunden. Die Liste ist absichtlich eingeschränkt: Für ein Modell muss die Lizenzangabe `apache-2.0` oder `mit`lauten, es muss eine CPU-Variante geben und es muss ein Textmodell für Chat oder Programmierung sein.

*Beispiellauf vom 11.12.2026 auf einem Windows-11-x64-Laptop mit Python 3.13.14 und SDK 2.4.1 (Auszug: drei Zeilen der echten Ausgabe des `--list` Befehls; die anderen Zeilen wurden ausgelassen):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Jede Zeile zeigt den Alias, die Downloadgröße, ob das SDK das Modell in dem Ordner gefunden hat, den es durchsucht hat, (`downloaded`)und ob der Katalog angibt, dass das Modell Tool-Aufrufe unterstützt. Diese letzte Angabe ist die Behauptung des Herausgebers, kein Beweis. Deshalb prüft die Lektion dies mit einem echten Hin-und-zurück-Aufruf im Abschnitt „Das Modell ein Tool aufrufen lassen“. Wir haben nur `qwen2.5-0.5b`getestet. Die anderen Zeilen zeigen, was der eigene Katalog anbietet.

Hier `downloaded=no` wurde ausgegeben, obwohl das Modell bereits auf diesem Computer war, weil wir dem Skript nicht mitgeteilt hatten, wo sich die Modelle befinden. „Vor dem Herunterladen prüfen“ und die Fehlerbehebung erklären, warum.

## Vor dem Herunterladen prüfen

Ein Modell ist eine große Datei. Eine Lektion sollte es daher niemals heimlich herunterladen. Diese Lektion tut das nie. Wenn das Modell fehlt, gibt das Skript zuerst die Fakten aus und hält an. Es lädt es nur herunter, wenn Sie `--consent-download` (im Notebook hinzufügen, wenn Sie `I_CONSENT_TO_DOWNLOAD` ändern in `True`).

| Situation | Was passiert |
|---|---|
| Das Modell befindet sich bereits auf Ihrem Computer | Es muss nichts heruntergeladen werden und die Lektion wird fortgesetzt |
| Das Modell fehlt und Sie haben nicht zugestimmt | Das Skript gibt die Fakten aus, meldet, dass nichts heruntergeladen wurde, und wird mit dem Exitcode 2 beendet |
| Das Modell fehlt und Sie haben `--consent-download` | hinzugefügt |

Das Skript lädt es herunter, gibt alle 10 Prozent eine Zeile aus und fährt fort

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Die Fakten umfassen den Alias, die genaue Variante, das Gerät, die Downloadgröße, die Lizenz und den Ordner, in dem die Dateien gespeichert würden. Hier ist die Ausgabe, die wir auf einem Computer gesehen haben, dessen standardmäßiger Modellordner des SDK leer war: (Beispiellauf vom 11.12.2026 auf einem Windows-11-x64-Laptop mit Python 3.13.14, SDK 2.4.1 und Alias qwen2.5-0.5b):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

echte Ausgabe, Exitcode 2, nichts heruntergeladen

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Lesen Sie diese Fakten, bevor Sie zustimmen. Prüfen Sie, ob ausreichend Speicherplatz vorhanden ist und ob Sie mit der verwendeten Verbindung einverstanden sind. Lesen Sie außerdem die Modelllizenz. Die aufgeführte Lizenz ist die Angabe des Herausgebers. Lesen Sie daher die tatsächliche Lizenz, bevor Sie etwas auf Grundlage des Modells erstellen. Um zuzustimmen:

Wir haben den Download selbst nicht ausgeführt, weil sich das Modell bereits auf dem verwendeten Computer befand. Daher gibt es keine echte Downloadausgabe, die wir zeigen könnten. Die Entscheidungslogik wird von den Komponententests abgedeckt, die ein gefälschtes Modell verwenden. `cached: False` Wenn Sie bereits Modelle mit dem Foundry-Local-Befehlszeilentool heruntergeladen haben, sucht das SDK möglicherweise in einem anderen Ordner als dem, den das Tool verwendet hat. Auf unserem Computer war das der Fall: Das SDK meldete `--cache-dir <folder with your downloaded models>`bis wir `foundry cache location` hinzugefügt hatten. Der Befehl

## des Befehlszeilentools [zeigt dessen Ordner an.](X2-FoundryLocal.ipynb)

✍️ Beispiel: [Fragen kennzeichnen und mit Foundry Local ein Tool aufrufen](X2-FoundryLocal.ipynb) Öffnen Sie das (Notebook) und führen Sie die Zellen nacheinander aus. Wählen Sie den Kernel `pip install -r requirements.txt`die Python-Umgebung `I_CONSENT_TO_DOWNLOAD`.

aus, in der Sie

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| ausgeführt haben. Das Notebook erklärt jeden Schritt und enthält die gespeicherte Ausgabe eines echten Laufs, damit Sie Ihre Ergebnisse vergleichen können. Es wird kein Modell heruntergeladen, sofern Sie nicht | Eine Konsole bevorzugt? Führen Sie dieselbe Lektion als Skript aus diesem Ordner aus: |
|---|---|
| `--alias` | Option `qwen2.5-0.5b` Funktion *Der zu verwendende Modellalias. Er ist erforderlich und hat keinen Standardwert.*, ist der Alias, den wir |
| `--list` | getestet haben |
| `--cache-dir` | keine Empfehlung |
| `--consent-download` | Listet die Modelle auf, die diese Lektion verwenden kann, und hält dann an |
| `--system-prompt-file` | Der Ordner, in dem Ihre heruntergeladenen Modelle gespeichert sind. Lassen Sie diese Option weg, um den Standardordner des SDK zu verwenden |
| `--limit N` | Stimmt dem Herunterladen des Modells zu, falls es fehlt |
| `--skip-tool` | Verwendet statt der integrierten Systemaufforderung Ihre eigene aus einer Textdatei |
| `--results-json` | Schreibt die unbearbeiteten Antworten, Zeitangaben und die Punktzahl in eine JSON-Datei |
| `--questions` | Verwendet eine andere Datei mit beschrifteten Fragen |

Das Skript wird mit 0 beendet, wenn es fertig ist, mit 1, wenn etwas fehlgeschlagen ist, und mit 2, wenn es übersprungen wurde (zum Beispiel ein Alias, der nicht im Katalog steht, oder ein Modell, das nicht heruntergeladen wurde und für das keine Zustimmung erteilt wurde).

`qwen2.5-0.5b` ist ein sehr kleines Modell aus einer älteren Familie. Ein neueres kleines Modell könnte bessere Ergebnisse liefern, aber wir haben kein anderes Modell getestet, und für jedes neue Modell wären eine eigene Entscheidung zum Download und eigene Prüfungen nötig.

Die folgenden Ausgaben stammen aus unseren Durchläufen des Skripts und des Notebooks. Sie sind alle echt, und keine wurde bearbeitet, außer wenn ein Block als „Auszug“ gekennzeichnet ist.

> **Beispiellauf am 11.12.2026, Windows-11-x64-Laptop (Intel Core Ultra 9 285H, 63 GB Arbeitsspeicher; das Modell lief auf der CPU, die von anderen Programmen mitgenutzt wurde und zu diesem Zeitpunkt stark ausgelastet war), Python 3.13.14, `foundry-local-sdk` 2.4.1, Alias `qwen2.5-0.5b`.** Das Modell befand sich bereits auf diesem Computer, und wir haben `--cache-dir` darauf verwiesen. Deine Zeiten werden abweichen.

## Eine Chat Completion

Eine **Chat Completion** besteht aus einer Frage und einer Antwort. Das Skript lädt das Modell in den Arbeitsspeicher (9,2 Sekunden im Notebook-Durchlauf) und bittet es, ein Perzeptron in einem Satz zu erklären. Die Antwort ist auf 80 Tokens begrenzt, damit ein langsamer Computer nicht auf einen langen Aufsatz warten muss.

*Beispiellauf am 11.12.2026, SDK 2.4.1, Alias `qwen2.5-0.5b` (Skriptlauf, Auszug):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Achte auf Folgendes:

* Die Antwort bricht mitten im Satz ab. `finish: length` zeigt, dass unsere Begrenzung auf 80 Tokens sie beendet hat, nicht das Modell. `finish: stop` würde bedeuten, dass das Modell von selbst fertig geworden ist.
* Wir haben um *einen* Satz gebeten und mehrere bekommen. Kleine Modelle ignorieren Längenvorgaben oft.
* Flüssig formuliert heißt nicht korrekt. „Binäre Klassifikation“ bedeutet zwei Klassen, doch die Antwort spricht von „zwei oder mehr Gruppen“. Flüssiger Text kann einen Fehler verbergen. Deshalb bewertet der Rest der Lektion Antworten, statt ihrem Wortlaut zu vertrauen.
* Die Temperatur ist 0. Das bedeutet, dass das Modell immer das wahrscheinlichste nächste Token auswählt, sodass dieselbe Frage dieselbe Antwort ergeben sollte. Dadurch werden die Ergebnisse *reproduzierbar*. Richtig werden sie dadurch nicht.

## Fragen beschriften und Antworten bewerten

`support_questions.json` enthält 20 **frei erfundene** Fragen, die Lernende zu diesem Kurs stellen könnten, ohne dass echte Lernerdaten verwendet werden. Jede Frage hat eine Gold-Label. Es gibt fünf Labels (`setup`, `notebook`, `concept`, `ethics` und `other`) und vier Fragen pro Label. Ein Programm, das immer dasselbe *Label* raten würde, hätte 4 von 20 richtig. Im Durchschnitt wäre das auch das Ergebnis bei zufälligem Raten (eins von fünf). Diese Zahl muss das Modell übertreffen, um zu zeigen, dass es etwas Nützliches leistet.

Der **System-Prompt** ist die Anweisung, die das Modell vor jeder Frage liest. Hier ist die integrierte Vorgabe:

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Jede Frage wird an das Modell gesendet als `Question: <the question>` gefolgt von `Label:`, in einer neuen Chatsitzung, sodass keine Frage eine andere zu sehen bekommt. Jede Antwort ist auf 16 Tokens begrenzt.

Modelle antworten nicht immer mit einem einzelnen sauberen Wort, deshalb ist der Scorer streng und einfach gehalten. `normalise_answer` entfernt Leerzeichen am Anfang und Ende, wandelt die Antwort in Kleinbuchstaben um und behält ihren **ersten zusammenhängenden Buchstabenlauf**. Also werden `Setup.` und `**Setup**` zu `setup`, und `I think this is about ethics` wird zu `i`, was kein Label ist. Eine leere Antwort oder eine Antwort, die keines der fünf Labels ist, gilt als **ungültig**. Sie ist falsch und wird trotzdem zur Gesamtzahl von 20 gezählt. Du kannst mit dieser Regel nicht einverstanden sein. Es ist eine Regel, die *wir* festgelegt haben; eine andere Regel würde zu einer anderen Punktzahl führen.

`score_labels` vergleicht die normalisierten Antworten mit den Gold-Labels. Es gibt die Anzahl richtiger Antworten, die Gesamtzahl (den Nenner), die Anzahl ungültiger Antworten und eine **Konfusionsmatrix**: mit einer Zeile pro Gold-Label und einer Spalte pro Antwort, sodass die richtigen Antworten auf der Diagonalen stehen. Es wird kein Prozentsatz ausgegeben, weil ein Prozentsatz bei 20 Fragen genauer wirkt, als er tatsächlich ist.

*Beispiellauf am 11.12.2026, SDK 2.4.1, Alias `qwen2.5-0.5b` (Skriptlauf mit dem integrierten Prompt, Auszug):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

So liest du das Ergebnis:

* Das Modell hatte **6 von 20** richtig, gegenüber 4 von 20 beim Raten desselben Labels. Zwei Fragen besser ist **kein** Beleg für einen guten Klassifikator, und bei nur 20 Fragen können ein oder zwei Antworten das Ergebnis verändern.
* Das Modell hat **nie** mit `concept` oder `other`geantwortet. Es antwortete `notebook` 8-mal mit und `ethics` 7-mal mit, sodass 15 der 20 Antworten nur eines dieser beiden Wörter enthielten.
* 3 der 20 Antworten waren **ungültig**: `activation`, `convolutions` und `language` sind Wörter aus der Frage, keine Labels.
* Die Antworten sind kurz (insgesamt 37 Completion-Tokens für alle 20 Antworten), aber die Anweisungen und die Frage werden bei jedem Aufruf erneut gesendet. Daher stammen die 2636 Prompt-Tokens.
* Die Zeitangaben stammen von einem stark ausgelasteten, gemeinsam genutzten Computer. Dieselben 20 Fragen dauerten in diesem Skriptlauf 70,21 Sekunden und im Notebook-Lauf 84,74 Sekunden; letzterer lieferte dieselben 20 unbearbeiteten Antworten.

### Ein ehrlicher Bericht über eine Prompt-Änderung

Nach dem ersten Durchlauf haben wir **eine** Änderung am Prompt ausprobiert: Die letzte Zeile, `Reply with the label only: one lowercase word and nothing else.`, wurde zu `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Hier sind alle unsere Durchläufe:

| Durchlauf (Skript oder Notebook) | Prompt | Richtig | Ungültig | Zeit für 20 Aufrufe |
|---|---|---|---|---|
| Skript | Integriert | 6 von 20 | 3 von 20 | 70,21 s |
| Notebook | Integriert | 6 von 20 | 3 von 20 | 84,74 s |
| Skript | Letzte Zeile geändert | 7 von 20 | 4 von 20 | 47,83 s |

* Die geänderte Zeile veränderte **15 der 20 Antworten** (nur 5 blieben nach der Normalisierung gleich), doch die Punktzahl änderte sich um eine Frage (von 6 auf 7 von 20) und die Anzahl ungültiger Antworten stieg von 3 auf 4. Eine Änderung, die die Punktzahl bei 20 Fragen um eine Frage verschiebt, ist Rauschen, kein Fortschritt.
* Der blinde Fleck des Modells hat sich verschoben. Mit dem integrierten Prompt antwortete es nie mit `concept` oder `other`. Mit der geänderten Zeile antwortete es nie mit `setup` oder `notebook`.
* Wir haben den Prompt bearbeitet, *nachdem wir* die Fehler des Modells bei denselben 20 Fragen gelesen hatten. Die 7 von 20 sind daher **keine faire Schätzung** dafür, wie der geänderte Prompt bei neuen Fragen abschneiden würde. Außerdem stammen die Fragen und der Prompt von denselben Verfassern. Betrachte all diese Zahlen als Klassenübung, nicht als Benchmark.

## Einen Fehler gemeinsam überprüfen

Eine Punktzahl zeigt nicht, *warum* eine Antwort falsch war. Deshalb schließt das Skript die Beschriftung mit einer Liste aller Fragen ab, die es nicht als richtig gewertet hat (14 von 20 im obigen Durchlauf), zusammen mit der unbearbeiteten Antwort. Deine Aufgabe ist es, einige davon selbst zu lesen. Hier wird ein Beispiel Schritt für Schritt überprüft.

*Beispiellauf am 11.12.2026, SDK 2.4.1, Alias `qwen2.5-0.5b` (Skriptlauf, Auszug: 2 der 14 Einträge):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Durchgearbeitete Überprüfung von q17**

1. **Lies die Frage.** Sie nennt ein bestimmtes Lektionen-Notebook und eine Zelle darin. Im Prompt steht, dass `notebook` „ein Problem oder eine Frage beim Ausführen eines bestimmten Lektionen-Notebooks“ bedeutet. Daher entspricht das Gold-Label dem Prompt.
2. **Lies die anderen Definitionen im Prompt.** `setup` bedeutet „Installieren oder Konfigurieren von Software, Umgebungen, Kernels, Hardware oder Cloud-Arbeitsbereichen“. Genannt werden *Kernels*, und ein Kernel, der beim Laden von Bildern immer wieder neu startet, könnte ein Speicherproblem haben, was eine Hardwarefrage wäre. Der Prompt deutet in beide Richtungen.
3. **Fälle ein Urteil.** Das ist ein **vertretbares Gold-Label** bei gleichzeitig überlappenden Label-Definitionen. Es ist kein eindeutiger Modellfehler: Eine zweite Person könnte vernünftigerweise `setup`.
4. **wählen..** Behalte das Gold-Label wie angegeben bei. Ein Label zu ändern, nachdem man die Antwort des Modells gesehen hat, würde die Punktzahl aus dem falschen Grund erhöhen. Wenn du ein Label oder eine Definition ändern möchtest, tu es *vor* einem Durchlauf und bewerte anschließend alle 20 Fragen erneut.

**Nicht jeder Fehler ist wie dieser.** Lies q03: „Was ist der Unterschied zwischen Overfitting und Underfitting?“. Diese Frage wurde als `ethics`gewertet. Keine Lesart dieser Frage macht `ethics` richtig, daher ist das ein eindeutiger Modellfehler. Wenn du die Fehler nach Art sortierst, erfährst du mehr als nur aus der Punktzahl. Und wäre das Gold-Label von q17 `setup`, läge die Punktzahl des ersten Durchlaufs bei 7 von 20 statt bei 6: Ein strittiges Label kann die Punktzahl um eine ganze Frage verschieben. Das zeigt, wie wenig 20 Fragen aussagen können.

## Lass das Modell ein Tool aufrufen

Ein **Tool** (auch als *Funktionsaufruf*) bezeichnet, ist eine gewöhnliche Python-Funktion, die das Modell deinen Code ausführen lassen kann. Das Modell führt selbst niemals etwas aus: Es schreibt den Namen eines Tools und einige Argumente, und **dein Code entscheidet,** ob es ausgeführt wird. Das Tool in dieser Lektion heißt `lookup_lesson(topic)`. Es ist bewusst klein und sicher gehalten: Es liest nur eine Tabelle, die in `foundry_local_labeller.py`steht, öffnet keine Dateien, verwendet kein Netzwerk und gibt den Titel und Pfad einer Lektion oder ein `error`.

zurück. Der Ablauf besteht aus vier Schritten:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Vertraue niemals Argumenten, die von einem Modell kommen.** Sie kommen als Text an, und Text kann leer, zu lang, vom falschen Typ oder nicht einmal JSON sein. `run_tool_call` prüft den Tool-Namen und die Argumente, *bevor* die Suche ausgeführt wird: genau ein Schlüssel, `topic`, der eine Zeichenfolge mit 1 bis 60 Zeichen enthält. Diese Aufrufe haben wir uns ausgedacht; (sie stammen nicht vom Modell):

*Beispiellauf am 11.12.2026, SDK 2.4.1 (Notebook-Lauf; an diesem Block ist kein Modell beteiligt):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Jetzt folgt der echte Ablauf mit dem Modell. Wir *erzwingen* den ersten Schritt mit `ToolChoice.REQUIRED`, damit die Demo immer einen Tool-Aufruf zeigt.

*Beispiellauf am 11.12.2026, SDK 2.4.1, Alias `qwen2.5-0.5b` (Skriptlauf):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

Achte auf Folgendes:

* **Der Ablauf hat funktioniert.** Das Modell schrieb `{"topic":"perceptron"}`, unser Code überprüfte es, führte die Suche aus und schickte das Ergebnis zurück. Da wir den ersten Schritt erzwungen haben, sagt dieser Lauf nicht aus, ob das Modell von selbst entschieden hätte, das Tool zu verwenden. Das haben wir nicht getestet.
* **Vergleiche den endgültigen Text mit dem Tool-Ergebnis.** Der erste Satz stimmt mit dem Titel `Perceptron` und dem Ordner `lessons/3-NeuralNetworks/03-Perceptron/` (überein; das Modell hat den Dateinamen weggelassen `README.md`). Der zweite Satz stammte **nicht** aus dem Tool, das nur einen Titel und einen Pfad zurückgab. Das Modell fügte ihn hinzu, und er sagt kaum etwas aus. Ein Tool-Ergebnis kann einen Teil einer Antwort stützen, ohne die gesamte Antwort zu stützen.
* **`True` in der letzten Zeile ist eine schwache Prüfung.** Sie besagt nur, dass die Antwort den Ordner oder Pfad der Lektion erwähnt. Sie sagt nicht, dass jede Behauptung in der Antwort belegt ist.

## Übungen

Jede Übung verwendet nur das Notebook, das Skript und diesen Ordner; weitere Downloads sind nicht nötig.

1. **Überprüfe einen Fehler selbst.** Wähle eine Frage aus deiner Fehlerliste, die nicht *q17 ist. Notiere die Frage, das Gold-Label, die unbearbeitete Antwort und dein Urteil:* Modellfehler *vertretbares Gold-Label*, *Scorer zu streng*, *oder* Prompt unklar *Wenn du „vertretbares Gold-Label“ wählst, nenne das Label, das du vergeben würdest, und begründe es. Eine Vorlage:*. Die Baseline übertreffen

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Vergleiche die Punktzahl des Modells mit der Punktzahl von 4 von 20 beim „Raten desselben Labels“. Ist der Unterschied bei nur 20 Fragen groß genug, um etwas zu bedeuten? Was müsstest du herausfinden??** ?
3. **Ändere den Prompt und prüfe dann fair.** Kopiere den System-Prompt in deine eigene Textdatei, ändere den Wortlaut und führe das Skript aus mit `--system-prompt-file`. Notiere jeden Wortlaut, den du ausprobierst. Wenn du den Wortlaut anpasst, während du dir diese 20 Fragen ansiehst, ist die neue Punktzahl keine faire Einschätzung mehr. Verfasse 5 bis 10 **neue** Fragen mit Gold-Labels *bevor* du sie ausführst, und gib beide Punktzahlen samt Nennern an.
4. **Bring dem Tool ein neues Wort bei.** Das Tool kennt das Wort „neuron“ noch nicht und `lookup_lesson("neuron")` gibt daher einen Fehler zurück. Füge in `foundry_local_labeller.py`, `"neuron"` zu den Schlüsselwörtern des Perceptron-Eintrags in der `LESSONS` Tabelle hinzu, rufe `lookup_lesson("neuron")` auf und prüfe, ob nun die Perceptron-Lektion zurückgegeben wird. Führe dann die Unit-Tests in diesem Ordner aus: `python -m unittest discover -s tests`. Sie benötigen weder SDK noch Modell. Ändere schließlich dein Schlüsselwort in `"Neuron"` mit einem Großbuchstaben und führe die Tests erneut aus. Welcher Test schlägt fehl und warum schlägt auch die Suche fehl? (Hinweis: Bei der Suche wird das Thema vor dem Vergleich in Kleinbuchstaben umgewandelt.)

## Verantwortungsvolle Nutzung

* **Ein Modell mit einer halben Milliarde Parametern ist kein guter Klassifikator.** Die obige Punktzahl ist ein Beleg dafür. Außerdem basiert sie auf 20 erfundenen Fragen, die von denselben Autoren wie der Prompt verfasst wurden. Betrachte sie daher als Übung für den Unterricht und nicht als Benchmark. Verwende ein solches Modell nicht, um Entscheidungen über echte Menschen zu treffen, auch nicht über Nachrichten echter Lernender.
* **Prüfe die Aussagen des Modells, auch nach einem Tool-Aufruf.** Der Abschlusstext in „Let the Model Call a Tool“ enthält eine Behauptung, die das Tool nie zurückgegeben hat. Vergleiche eine Antwort mit dem Tool-Ergebnis, bevor du sie wiederholst.
* **Verwende erfundene Daten oder Daten, für die eine Einwilligung vorliegt.** Füge keine Nachrichten echter Lernender, personenbezogenen Daten oder vertraulichen Informationen in ein Modell ein, es sei denn, du bist dazu berechtigt und weißt, wohin der Text übermittelt wird. Bei lokaler Ausführung bleibt das *Modell* auf deinem Computer. In der Lektion wird das SDK angewiesen, keine nicht notwendigen Telemetriedaten zu senden. Wir haben den Netzwerkverkehr jedoch nicht untersucht und können daher nicht versprechen, dass nichts deinen Computer verlässt. Beim Herunterladen eines Modells wird das Netzwerk verwendet.
* **Sichere Tools ab.** Validiere, was das Modell sendet, lege nur das Nötige offen, lasse Tools schreibgeschützt, sofern nicht eine Person den Zugriff genehmigt, und protokolliere, was ausgeführt wurde. `lookup_lesson` liest eine feste Tabelle und sonst nichts.
* **Prüfe die Lizenz.** Die Lektion akzeptiert nur Modelle, deren Metadaten `apache-2.0` oder `mit`angeben. Metadaten sind die Angaben des Herausgebers. Lies daher die Lizenz jedes Modells, bevor du darauf aufbaust.
* **Gib an, was du gemessen hast.** Gib immer eine Punktzahl samt Nenner, Modell, SDK-Version und Prompt an und sage dazu, ob der Prompt geändert wurde, nachdem du die Fehler gesehen hast.

## Fehlerbehebung

Alles Folgende ist normal, wenn du etwas Neues ausprobierst, und nichts davon ist ein Fehler deinerseits.

| Was du siehst | Warum es passiert | Was zu tun ist |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Oder pip gibt aus `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Deine Python-Version ist neuer als der vom SDK unterstützte Versionsbereich | Erstelle eine neue virtuelle Umgebung mit Python 3.11 bis 3.14 und installiere alles erneut |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | Das SDK fehlt in der Umgebung, in der der Code ausgeführt wird. In einem Notebook ist das die Umgebung des Kernels und nicht die deines Terminals | Installiere die Anforderungen in dieser Umgebung und starte den Kernel neu |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Der Alias ist falsch geschrieben oder dein Katalog führt ihn nicht auf | Führe `--list` aus und kopiere einen Alias daraus. Es wurde kein Modell heruntergeladen |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Dies ist der Einwilligungsschritt und kein Fehler | Stimme mit `--consent-download`zu oder lies die nächste Zeile |
| `cached: False` oder `downloaded=no`, aber du hast das Modell bereits heruntergeladen | Das SDK hat in einem anderen Ordner gesucht als dem, in dem sich das Modell befindet | Füge `--cache-dir <folder with your downloaded models>` (im Notebook hinzu und setze `CACHE_DIR`) |
| Du hast `CACHE_DIR` im Notebook geändert, aber es hat sich nichts geändert | Das SDK läuft bereits in diesem Kernel und behält seine erste Einstellung bei | Starte den Kernel neu und führe die Zellen erneut von oben aus |
| Der erste Start dauert lange oder der gesamte Durchlauf braucht mehrere Minuten | Der SDK-Start dauerte bei unseren Durchläufen 20 bis 36 Sekunden; auf einem ausgelasteten Computer dauert es länger | Warte und schließe Programme, die du nicht benötigst. Bei unseren Durchläufen verwendete das Skript in der Spitze etwa 1,6 GB Arbeitsspeicher |
| Eine Antwort bricht mitten im Satz ab und zeigt `finish: length` | Das Token-Limit wurde erreicht | Erhöhe `max_output_tokens`, oder akzeptiere die Antwort, wie es der Beschriftungsschritt absichtlich tut |
| Deine Punktzahlen weichen von den Beispielen hier ab | Eine andere SDK-Version, andere Modelldateien, Hardware oder ein anderer Prompt führen zu anderen Antworten | Vergleiche die Zahlen *mit ihren Nennern*, und vergleiche die Arten der Fehler, nicht die genaue Punktzahl |
| Nachdem du das SDK selbst aktualisiert hast, antwortet der Tool-Schritt mit „I'm sorry, but I can't assist with that request.“ | Das haben wir mit SDK 2.5.0 in einem kleinen Tool-Test beobachtet (siehe „Warum genau diese SDK-Version?“) | Kehre zur festgelegten Version zurück oder führe den Tool-Schritt und die Unit-Tests erneut aus, bevor du der neuen Version vertraust |
| Der Tool-Schritt bricht mit einem Fehler ab, der `multi-call assistant turn` (das Skript gibt aus `FAILED: FoundryLocalException: ...`) | Das Modell hat in einer Antwort zwei Tool-Aufrufe angefordert, aber `ask_with_tool` sendet nur für den ersten Aufruf ein Ergebnis zurück, und das SDK erwartet für jeden Aufruf ein Ergebnis. Bei unseren drei Durchläufen dieser Lektion ist das nicht aufgetreten (zwei Skript-Durchläufe und ein Notebook-Durchlauf) | Überspringe den Schritt mit `--skip-tool`oder ändere `ask_with_tool` so, dass jeder Aufruf beantwortet wird: ein `ToolResultItem` für jede Aufruf-ID, alles in derselben Folgeanfrage |

## Plattformunterschiede

Laut Microsoft-Dokumentation unterstützt Foundry Local Windows, macOS (mit Apple-Chips) und Linux. **Wir haben diese Lektion auf einem Windows-11-x64-Laptop ausgeführt, wobei das Modell auf der CPU lief.** Der Laptop verfügt außerdem über Grafikprozessoren (GPUs) und eine neuronale Verarbeitungseinheit (NPU), die wir nicht verwendet haben. Wir haben die Lektion weder unter macOS noch unter Linux ausgeführt und können daher nicht sagen, ob das festgelegte SDK dort installiert werden kann oder ob derselbe Alias und dieselbe CPU-Variante in deinem Katalog verfügbar sind. Führe `--list` aus, um zu sehen, was dein Computer bietet. Wenn ein Alias fehlt, bricht das Skript mit einer eindeutigen Meldung ab und lädt nichts herunter.

In der Lektion wird absichtlich die **CPU-Variante** eines Modells verwendet, damit alle Lernenden dieselbe Art von Durchlauf erhalten. Ein Katalog kann auch GPU- und NPU-Varianten anbieten. Wir haben sie nicht getestet; sie können schneller sein oder sich anders verhalten. Die Befehle zum Erstellen und Aktivieren einer virtuellen Umgebung unterscheiden sich unter Windows und macOS oder Linux (siehe „Installieren“)und der Standardordner für heruntergeladene Modelle hängt von deinem System ab. Füge daher `--cache-dir` hinzu, wenn das Skript ein bereits heruntergeladenes Modell nicht findet.

## Was wir getestet haben und was nicht

| Was | Wie | Status |
|---|---|---|
| Scorer, Such-Tool, Argumentprüfungen, Normalisierung von Antworten, Einwilligungsentscheidungen | 62 Unit-Tests mit einem Fake-Modell, ohne SDK und ohne Modell: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Ausgeführt |
| Dieselben 62 Unit-Tests mit den anderen Versionen des Bereichs | Derselbe Befehl unter Windows 11 x64 mit Python 3.11.18, 3.12.16, 3.14.10 und 3.15.2 in Umgebungen ohne SDK (Die Tests benötigen es nicht) | Ausgeführt |
| Installation des SDK unter Python 3.14 | In einer neuen virtuellen Umgebung mit Python 3.14.10 `pip install -r requirements.txt` wurden `foundry-local-sdk` 2.4.1 und `onnxruntime` 1.31.0 installiert; beide konnten importiert werden. Auch dort bestanden die 62 Tests. Es wurde kein Modell geladen | Ausgeführt (Rauchtest) |
| Chat-Vervollständigung, Beschriftung von 20 Fragen und Tool-Rundlauf mit dem echten Modell | Das Skript, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (zwei Durchläufe, einer davon mit geändertem Prompt) | Ausgeführt |
| Das Notebook | Einmal von oben bis unten ausgeführt, in einem frischen Kernel und mit dem Modell bereits auf dem Computer | Ausgeführt |
| Der Einwilligungszweig | Das Skript auf einem Computer, auf dem sich im Standardordner des SDK kein Modell befand | Ausgeführt |
| Übersprungene Meldungen | Ein nicht vorhandener Alias (Python 3.13.14) und Python 3.15.2 (Ein Probelauf mit pip und das Skript, ohne SDK) | Ausgeführt |
| Der Download selbst | | **Nicht ausgeführt** (Das Modell befand sich bereits auf dem Computer) |
| Das Skript mit einem echten Modell unter Python 3.11, 3.12 und 3.14 sowie die Installation des SDK unter 3.11 und 3.12 | | **Nicht ausgeführt** |
| macOS-, Linux-, GPU- und NPU-Varianten | | **Nicht ausgeführt** |
| Jedes andere Modell als `qwen2.5-0.5b`; außerdem, das Modell selbst das Tool auswählen zu lassen | | **Nicht ausgeführt** |
| Ein kleiner Tool-Test mit SDK 2.4.1 und 2.5.0, nicht Teil dieses Ordners | Ein Wetter-Tool und anschließend eine zweite Anfrage, die das Ergebnis zurücksendet: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Ausgeführt |
| SDK 2.5.0 mit dem Skript dieser Lektion | | **Nicht ausgeführt** (siehe „Warum genau diese SDK-Version?“) |

## Wie es weitergeht

Wenn du stattdessen ein gehostetes Modell ausprobieren möchtest, sieh dir das [Microsoft-Foundry-Extra](../X3-Foundry/README.md)an. Dafür ist ein Azure-Abonnement erforderlich und es können Kosten entstehen; diese Lektion ist nicht davon abhängig. Um zu sehen, wie ein lokales Modell Sätze in Vektoren umwandelt, probiere das [Embeddings-Extra](../X4-Embeddings/README.md).

## Dateien in diesem Ordner

| Datei | Beschreibung |
|---|---|
| `README.md` | Diese Lektion |
| `X2-FoundryLocal.ipynb` | Das Notebook mit der gespeicherten Ausgabe eines echten Durchlaufs |
| `foundry_local_labeller.py` | Der Hilfscode und das Befehlszeilenskript: der Scorer, das Such-Tool und der Foundry-Local-Adapter |
| `support_questions.json` | Die 20 erfundenen Fragen mit ihren Gold-Labels |
| `requirements.txt` | Das festgelegte SDK |
| `tests/test_scorer.py` | Die Offline-Unit-Tests |

## Referenzen

* [Was ist Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Erste Schritte mit Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Foundry-Local-SDK-Referenz](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Foundry-Local-CLI-Referenz](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (Das Befehlszeilentool befindet sich in der Vorschau)
* [Foundry Local auf GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->