# Lernleitfaden

Dieser Leitfaden hilft dir, deinen Weg durch den Kurs „KI für Anfänger“ zu planen. Er zeigt, wo du anfangen solltest, was du in jeder Lektion tun kannst, wie viel Zeit du einplanen solltest und woran du erkennst, dass du für den nächsten Abschnitt bereit bist. Er ersetzt nicht die Lektionen. Die Seite und das Notebook jeder Lektion sind maßgeblich.

Linkprüfung: Die Links in diesem Leitfaden wurden am 11. Dezember 2026 überprüft.

Verwandte Seiten: die [Kurs-README](./README.md), der [Leitfaden zur Fehlerbehebung](./troubleshoot.md)und der [Einrichtungsleitfaden](./lessons/0-course-setup/setup.md).

## Inhalt

- [Wähle deinen Weg](#choose-your-path)
- [Bevor du beginnst](#before-you-begin)
- [Lernpfad](#learning-path)
- [Lerntipps](#study-tips)
- [Weiterlernen](#keep-learning)
- [Häufige Probleme](#common-problems)

## Wähle deinen Weg

Wähle die Zeile, die am ehesten auf dich zutrifft. Du kannst deinen Weg jederzeit ändern.

| Wenn du ... | Hier anfangen | Dann |
| -- | -- | -- |
| noch keine Erfahrung mit KI hast | [Lektion 1](./lessons/1-Intro/README.md), dann folge dem [Lernpfad](#learning-path) der Reihe nach | Bearbeite jeweils eine Lektion. Mache die Quizze und bearbeite ein Notebook pro Lektion. |
| wenig Zeit hast | der [Schnelldurchlauf](#fast-track) unten | Kehre später zu den übersprungenen Lektionen zurück. |
| dich bereits mit maschinellem Lernen auskennst | [Du kennst ML bereits?](#already-know-ml) unten | Überfliege die Lektionen, die du kennst. Halte bei den Notebooks an, die neu für dich sind. |
| keine GPU oder kein Cloud-Konto hast | [Keine GPU, kein Cloud-Konto](#no-gpu-no-cloud-account) unten | Beginne lokal. Du brauchst kein Konto, um loszulegen. |
| zwischen TensorFlow und PyTorch wählen möchtest | [TensorFlow oder PyTorch?](#tensorflow-or-pytorch) unten | Wähle eines und bleib dabei. |
| dich für gehostete Sprachmodelle interessierst | [Lokale oder gehostete Modelle](#local-or-hosted-ai-models) unten | Schließe zuerst die Kernlektionen ab. Gehostete Modelle sind optional. |

### Noch keine Erfahrung mit KI

1. Lies den Abschnitt [Bevor du beginnst](#before-you-begin) in diesem Leitfaden.
2. Optionaler Einstieg: Die [anfängerfreundlichen Beispiele](./examples/README.md) sind kurze, eigenständige Programme. Auf der Seite findest du die dafür benötigte Python-Version. Für die Kurs-Notebooks ist Python 3.11 oder 3.12 erforderlich.
3. Folge dem [Lernpfad](#learning-path) ab Lektion 1. Der Kurs ist auf 12 Wochen mit ungefähr zwei Lektionen pro Woche ausgelegt, aber du kannst dir auch mehr Zeit lassen.

### Schnelldurchlauf

Diese Reihenfolge zieht sich als roter Faden durch den Kurs: Grundlagen neuronaler Netze, Bildverarbeitung, Text, Sprachmodelle und Ethik. Sie überspringt die Lektion zu symbolischer KI, die Lektion zum eigenen Framework und die späteren Lektionen zur Bildverarbeitung.

| Reihenfolge | Lektion | Warum sie im Schnelldurchlauf enthalten ist |
| -- | -- | -- |
| 1 | [Lektion 1: Einführung und Geschichte der KI](./lessons/1-Intro/README.md) | Vermittelt die Begriffe, die du für alles Weitere brauchst. |
| 2 | [Lektion 3: Perzeptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Dein erstes trainierbares Modell. |
| 3 | [Lektion 5: Einführung in Frameworks und Overfitting](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Führt dein gewähltes Framework und Overfitting ein. |
| 4 | [Lektion 7: Convolutional Neural Networks](./lessons/4-ComputerVision/07-ConvNets/README.md) | Die Grundidee hinter modernen Bildmodellen. |
| 5 | [Lektion 8: Vortrainierte Netzwerke und Transfer Learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Die meisten Projekte beginnen damit, vorhandene Modelle wiederzuverwenden. |
| 6 | [Lektion 13: Textdarstellung](./lessons/5-NLP/13-TextRep/README.md) | Wie Text zu Zahlen wird. |
| 7 | [Lektion 14: Embeddings](./lessons/5-NLP/14-Embeddings/README.md) | Wörter als Vektoren. |
| 8 | [Lektion 16: Rekurrente neuronale Netze](./lessons/5-NLP/16-RNN/README.md) | Modelle für Sequenzen. |
| 9 | [Lektion 18: Transformer](./lessons/5-NLP/18-Transformers/README.md) | Die Architektur hinter den aktuellen Sprachmodellen. |
| 10 | [Lektion 20: Vortrainierte große Sprachmodelle](./lessons/5-NLP/20-LangModels/README.md) | Ein vortrainiertes Sprachmodell verwenden. |
| 11 | [Lektion 24: KI-Ethik und verantwortungsvolle KI](./lessons/7-Ethics/README.md) | Diese Lektion solltest du nicht überspringen. |

Geschätzter Zeitaufwand für die gesamte Abfolge: etwa 12 bis 21 Stunden, ohne Labs. Die Schätzungen werden unter [Bevor du beginnst](#before-you-begin).

### Du kennst ML bereits?

Du kannst mitten im Kurs einsteigen. Die Lektionen bauen auf den Ideen in Abschnitt III auf (Neuronale Netze), daher solltest du zuerst die Lektionen 3 bis 5 überfliegen. Lektion 5 stellt die Framework-Notebooks vor, damit du dich schnell mit dem TensorFlow- oder PyTorch-Stil des Kurses vertraut machen kannst.

| Dein Ziel | Beginne bei | Hinweise |
| -- | -- | -- |
| Computer Vision | [Lektion 7: Convolutional Neural Networks](./lessons/4-ComputerVision/07-ConvNets/README.md) | Lektion 6 behandelt die Bildverarbeitung mit OpenCV. Bearbeite sie, wenn du OpenCV noch nicht verwendet hast. |
| Verarbeitung natürlicher Sprache | [Lektion 13: Textdarstellung](./lessons/5-NLP/13-TextRep/README.md) | Lies zuerst die [NLP-Abschnitts-README](./lessons/5-NLP/README.md) . Dort werden wichtige Hinweise zu den Bibliotheken aufgeführt. |
| Sprachmodelle | [Lektion 18: Transformer](./lessons/5-NLP/18-Transformers/README.md), dann [Lektion 20](./lessons/5-NLP/20-LangModels/README.md) | Lektion 14 und Lektion 16 vermitteln nützliche Grundlagen. |
| Reinforcement Learning, genetische Algorithmen oder Agenten | [Abschnitt VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Diese Lektionen sind weitgehend unabhängig von den anderen. |

### Keine GPU, kein Cloud-Konto

Du kannst den gesamten Kurs auf deinem eigenen Computer bearbeiten. Auf der Seite [Code ausführen](./lessons/0-course-setup/how-to-run.md) steht, dass du dem Kurs ohne Azure-Konto, Abonnement oder Modell-API-Schlüssel folgen kannst.

- Beginne mit den frühen Lektionen. Sie verwenden kleine Beispiele.
- In späteren Lektionen zu Bildverarbeitung und NLP werden größere Modelle trainiert. Im Lektionstext steht, dass manche Aufgaben „auf der CPU nicht ohne Weiteres gelöst werden können“ (Lektion 8). Außerdem empfiehlt die README des NLP-Abschnitts für große Modelle eine GPU. Wenn das Training langsam ist, wähle eine kleinere Option (siehe [Lerntipps](#study-tips)) oder lies die gespeicherte Ausgabe des Notebooks, anstatt es erneut auszuführen.
- Unter nativem Windows unterstützt TensorFlow 2.11 und höher keine CUDA-GPUs. Die Seite zum Ausführen des Codes empfiehlt WSL2, Linux oder die Ausführung auf der CPU.
- Binder blockiert teilweise den Webzugriff, sodass Notebooks, die Datensätze oder Modelle herunterladen, dort möglicherweise fehlschlagen.
- Es gibt kostenlose GPU-Angebote, etwa Google Colab, aber du brauchst sie nicht, um anzufangen.

### TensorFlow oder PyTorch?

Für die meisten Lektionen gibt es beide Notebook-Versionen. In Lektion 5 steht, dass du dein bevorzugtes Framework wählen und nur die dazu passende Notebook-Version bearbeiten kannst. Lies mindestens eine Version vollständig durch, denn die Notebooks vermitteln auch Theorie.

| Lektion | Verfügbare Versionen |
| -- | -- |
| 2, 3, 4, 6, 21 | Keine Aufteilung in PyTorch oder TensorFlow. Diese Notebooks importieren keines der beiden Frameworks. |
| 5 | PyTorch, TensorFlow mit Keras (niedrige Ebene)und Keras (hohe Ebene). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Ein PyTorch-Notebook und ein TensorFlow-Notebook. |
| 8 | Transfer Learning mit PyTorch und TensorFlow. Das Notebook „Adversarial Cat“ ist nur für TensorFlow verfügbar. |
| 11 | Zwei Notebooks, die unterschiedliche Dinge vermitteln. Das TensorFlow-Notebook behandelt einen naiven Kachelansatz und die Bounding-Box-Regression in Keras. Das PyTorch-Notebook implementiert IoU, Non-Maximum Suppression und Average Precision und führt einen vortrainierten Detektor aus. Lies beide. |
| 19 | Nur TensorFlow. |
| 20 | Nur PyTorch. |
| 23, 24 | Kein Framework. In Lektion 23 wird NetLogo verwendet. Lektion 24 besteht aus Lektüre. |

Sieh auf der Seite der jeweiligen Lektion nach, bevor du etwas installierst. So gibt es beispielsweise für die NLP-Lektionen eine Requirements-Datei für die PyTorch-Notebooks und eine weitere für die TensorFlow-Notebooks. Außerdem benötigt das TensorFlow-Notebook zur Erkennung benannter Entitäten einen Datensatz, den du zuerst von Kaggle herunterladen musst.

### Lokale oder gehostete KI-Modelle

Dieser Abschnitt entspricht dem Abschnitt „Wähle deinen Weg“ in der [Kurs-README](./README.md).

| | Lokaler Weg (Hier anfangen) | Gehosteter Weg (optional) |
| -- | -- | -- |
| Wo das Modell ausgeführt wird | Auf deinem Computer | In deinem eigenen Microsoft Foundry-Projekt |
| Was du brauchst | Kein Azure-Konto, Abonnement oder API-Schlüssel | Ein Azure-Abonnement und eine Anmeldung mit Microsoft Entra ID |
| Kosten | Deine eigene Hardware | Die Nutzung kann kostenpflichtig sein |
| Wer das Modell verwaltet | Du | Der Dienst. Er stellt Modelle nach einem veröffentlichten Zeitplan ein. |

Für die Kernlektionen ist der gehostete Weg nicht erforderlich. Das Beispiel-Notebook aus Lektion 20 führt ein Modell lokal aus. Die Lektionen zu gehosteten Modellen sind optional: [Das Lab zum MAI-Bildmodell](./lessons/4-ComputerVision/X1-MAIVision/README.md) erfordert ein Azure-Konto, kostet pro Bild und wurde nicht mit einem aktiven Dienst getestet. Wenn du ein gehostetes Modell ausprobieren möchtest, prüfe zuerst den [Einstellungszeitplan](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) und informiere dich in der Lektion über das aktuelle Modell.

## Bevor du beginnst

### Was du wissen solltest

- **Python-Grundlagen.** Du solltest kurze Skripte lesen können: Variablen, Schleifen, Funktionen und Listen. Du musst kein Experte sein.
- **Mathematik auf Schulniveau.** Zum Einstieg reichen Mittelwerte, einfache Wahrscheinlichkeitsrechnung und das Konzept eines Graphen. Die Lektionen erklären den Rest im Verlauf, einschließlich des Gradientenabstiegs.
- **Neugier.** Du wirst Code verändern und beobachten, was passiert.

Der Kurs vermittelt keine vertiefte Mathematik. Die README empfiehlt dafür ein Lehrbuch.

### Richte deinen Computer ein

1. Lies [Erste Schritte mit diesem Lehrplan](./lessons/0-course-setup/setup.md).
2. Folge den Anweisungen unter [Code ausführen](./lessons/0-course-setup/how-to-run.md). Für den lokalen Weg werden miniconda und eine Umgebung namens `ai4beg`.
3. Verwende Python 3.11 oder 3.12. Im [Leitfaden zur Fehlerbehebung](./troubleshoot.md) steht, dass sich die festgelegten Versionen von Keras, TensorFlow und Gensim mit älteren oder neueren Python-Versionen nicht installieren lassen.
4. Bewahre inkompatible Abhängigkeiten der Lektionen in getrennten Umgebungen auf, wie auf der Seite zum Ausführen des Codes empfohlen.

Wenn du vorerst nichts installieren möchtest, kannst du die Lektionen auf GitHub lesen und dir die gespeicherten Ausgaben in den Notebooks ansehen.

### Was die Niveaustufen in diesem Leitfaden bedeuten

Die Lektionen sind nicht mit Niveaustufen gekennzeichnet. Dieser Leitfaden verwendet drei Bezeichnungen als Planungshilfe:

| Bezeichnung | Bedeutung |
| -- | -- |
| Einsteiger | Größtenteils Lektüre und kleine Codeänderungen. Läuft schnell auf einem Laptop. |
| Mittelstufe | Du trainierst ein Modell oder arbeitest mit einem größeren Datensatz. Rechne mit Wartezeiten. |
| Fortgeschritten | Zusätzliche Bibliotheken und umfangreiche Downloads; eine GPU ist sehr hilfreich. |

### Zu den Zeitschätzungen

Alle Zeitangaben in diesem Leitfaden sind Planungsschätzungen und keine Versprechen. Es sind Zeitspannen, die sich danach richten, wie viel Lektüre und wie viele Notebooks eine Lektion umfasst. Sie setzen Folgendes voraus:

- Eine Lektionsseite lesen und die Quizze bearbeiten: 20 bis 40 Minuten.
- Ein Notebook durcharbeiten: 45 bis 90 Minuten.
- Labs: zusätzlich 1 bis 3 Stunden.

Nicht eingerechnet sind die Einrichtung, das Herunterladen von Datensätzen und Modellen sowie lange Trainingsläufe. Wie viel Zeit du brauchst, hängt von deiner Hardware ab.

### Quizze

Zu jeder Lektion gibt es ein Quiz vor und eines nach der Vorlesung. Sie sind nicht benotet. Das erste Quiz bereitet dich auf das Thema vor, das zweite hilft dir, es dir einzuprägen. Alle Quizze sind in der [Online-Quiz-App](https://ff-quizzes.netlify.app/)verfügbar, und jede Lektion verlinkt auf das zugehörige Quiz. Du kannst die Quiz-App auch lokal aus dem `etc/quiz-app` Ordner [ausführen, wie in der](./README.md#quizzes) Kurs-README

### Was Kosten verursachen kann

- Für den Kernkurs auf deinem eigenen Computer ist kein kostenpflichtiger Dienst erforderlich.
- Gehostete Modelle sind optional und können Kosten für dein Azure-Abonnement verursachen. Das MAI-Bild-Lab kostet pro Bild.
- Cloud-GPU-Computer (zum Beispiel virtuelle Azure-Computer) können ebenfalls Kosten verursachen. Prüfe die Preise und schalte den Computer aus, wenn du fertig bist.

## Lernpfad

Der Lernpfad folgt den Kursabschnitten. In jeder Tabelle sind unter „Das ist zu tun“ die Aktivitäten aus dem jeweiligen Lektionsordner aufgeführt. Als **Optional** oder **Zusatz** gekennzeichnete Elemente kannst du überspringen.

Für jede Lektion eignet sich der Ablauf in den [Schritten zum Selbststudium](./lessons/0-course-setup/setup.md) gut:

1. Mache das Quiz vor der Vorlesung.
2. Lies die Lektion.
3. Führe ein Notebook aus und probiere die darin enthaltene Herausforderung aus.
4. Mache das Quiz nach der Vorlesung.
5. Bearbeite das Praktikum oder die Aufgabe, falls vorhanden.

### Stufe 1: Grundlagen (Lektionen 1 und 2)

**Ziel:** Verstehe, was KI ist, wie sie sich entwickelt hat und wie symbolische KI Wissen repräsentiert.

**Voraussetzungen:** Zum Lesen von Lektion 1 ist keine Einrichtung erforderlich. Lektion 2 enthält Notebooks, daher solltest du zuerst die [Einrichtung](#set-up-your-computer) abschließen.

| Reihenfolge | Lektion | Aufgaben | Frameworks | Geschätzter Zeitaufwand |
| -- | -- | -- | -- | -- |
| 1 | [Einführung und Geschichte der KI](./lessons/1-Intro/README.md) | Quizze, Lektüre, Herausforderung. Aufgabe (optional): [Game Jam](./lessons/1-Intro/assignment.md), ein kurzer Essay. | Keine | 20 bis 40 Min., plus etwa 1 Std. für den Essay |
| 2 | [Wissensrepräsentation und Expertensysteme](./lessons/2-Symbolic/README.md) | Quizze, Lektüre. Notebooks: [Tiere](./lessons/2-Symbolic/Animals.ipynb) (Expertensystem), [Familienontologie](./lessons/2-Symbolic/FamilyOntology.ipynb), [Begriffsgraph](./lessons/2-Symbolic/MSConceptGraph.ipynb). Aufgabe (optional): [Eine Ontologie erstellen](./lessons/2-Symbolic/assignment.md). | Keine | 2 bis 4 Std. für alle drei Notebooks |

**Zwischenziel.** Du bist bereit weiterzumachen, wenn du Folgendes kannst:

- Erkläre den Unterschied zwischen schwacher und starker KI und beschreibe den Turing-Test.
- Unterscheide den Top-down- vom Bottom-up-Ansatz in der KI.
- Erkläre den Unterschied zwischen Vorwärts- und Rückwärtsinferenz in einem Expertensystem.
- Beschreibe, was eine Ontologie ist, und gib ein kleines Beispiel.

### Stufe 2: Neuronale Netze (Lektionen 3 bis 5)

**Ziel:** Erstelle zunächst ein neuronales Netz von Hand und erfahre dann, wie Frameworks dies erleichtern. Lerne, Overfitting zu erkennen.

**Voraussetzungen:** Python und Jupyter müssen auf deinem Computer funktionieren. Entscheide dich jetzt für TensorFlow oder PyTorch.

| Reihenfolge | Lektion | Aufgaben | Frameworks | Geschätzter Zeitaufwand |
| -- | -- | -- | -- | -- |
| 3 | [Perzeptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Quizze, Lektüre, [Perzeptron-Notebook](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Praktikum: [Mehrklassenklassifizierung](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Ein Notebook | 1 bis 2 Std., Praktikum +1 bis 3 Std. |
| 4 | [Mehrschichtiges Perzeptron und Erstellen unseres eigenen Frameworks](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Quizze, Lektüre, [OwnFramework-Notebook](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Praktikum: [MNIST mit deinem eigenen Framework](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Ein Notebook | 1 bis 2 Std., Praktikum +1 bis 3 Std. |
| 5 | [Einführung in Frameworks und Overfitting](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Quizze, Lektüre. Eine Option: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow mit Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), oder [Keras (High-Level)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Praktikum: [Klassifizierung mit PyTorch oder TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5 bis 3 Std., Praktikum +1 bis 3 Std. |

Der [Abschnittsüberblick](./lessons/3-NeuralNetworks/README.md) führt das Modell eines Neurons ein. Wenn du schneller vorankommen möchtest, kannst du laut Lektion 5 die Low-Level-Notebooks überspringen und direkt zum High-Level-Notebook wechseln.

**Zwischenziel.** Du bist bereit weiterzumachen, wenn du Folgendes kannst:

- Beschreibe ein künstliches Neuron als Kombination aus Eingaben, Gewichten und einer Aktivierungsfunktion.
- Erkläre mit eigenen Worten, was Gradientenabstieg und Backpropagation bewirken.
- Trainiere ein Modell mit MNIST-Ziffern und gib seine Genauigkeit an.
- Erkläre, wie du Overfitting erkennen kannst, und nenne eine Möglichkeit, es zu verringern.

### Stufe 3: Computer Vision (Lektionen 6 bis 12, plus Zusatzmaterial)

**Ziel:** Arbeite mit Bildern: Verarbeite und klassifiziere sie, generiere Bilder, finde Objekte darin und beschrifte Pixel.

**Voraussetzungen:** Du solltest mit dem Zwischenziel von Stufe 2 vertraut sein. Mehrere Notebooks laden Datensätze oder vortrainierte Modelle herunter.

| Reihenfolge | Lektion | Aufgaben | Frameworks | Geschätzter Zeitaufwand |
| -- | -- | -- | -- | -- |
| 6 | [Einführung in Computer Vision. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV-Notebook](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Praktikum: [Bewegungen mit optischem Fluss erkennen](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 bis 2 Std., Praktikum +1 bis 3 Std. |
| 7 | [Faltungsneuronale Netze](./lessons/4-ComputerVision/07-ConvNets/README.md) | Ein Notebook: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) oder [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Lektüre: [CNN-Architekturen](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Praktikum: [Haustiergesichter](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 bis 2 Std., Praktikum +1 bis 3 Std. |
| 8 | [Vortrainierte Netze und Transfer Learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Ein Notebook: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) oder [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Lektüre: [Trainingstricks](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Zusatzmaterial: [Adversarial Cat](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Praktikum: [Oxford pets](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5 bis 3 Std., Praktikum +1 bis 3 Std. |
| 9 | [Autoencoder und VAEs](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Ein Notebook: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) oder [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Die Aufgabe ist die Aufgabe am Ende des TensorFlow-Notebooks. | PyTorch, TensorFlow | 1 bis 2 Std. |
| 10 | [Generative adversariale Netze und Style Transfer](./lessons/4-ComputerVision/10-GANs/README.md) | Ein Notebook: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) oder [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Optional: [Style Transfer](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5 bis 3 Std. |
| 11 | [Objekterkennung](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Beide Notebooks vermitteln unterschiedliche Inhalte: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) und [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Praktikum: [Kopferkennung](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 bis 2 Std. pro Notebook, Praktikum +1 bis 3 Std. |
| 12 | [Semantische Segmentierung. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Ein Notebook: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) oder [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Praktikum: [Körpersegmentierung](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), wofür ein manueller Download des Datensatzes von Kaggle erforderlich ist. | PyTorch, TensorFlow | 1 bis 2 Std., Praktikum +1 bis 3 Std. |
| Optional | [Bilder mit einem MAI-Bildmodell generieren und bearbeiten](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI-Notebook](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Gehostet, erfordert ein Azure-Konto, kostet pro Bild Geld und wurde nicht live validiert. Das aktuelle Modell findest du in der Lektion. | Gehostetes Modell | 1 bis 2 Std., plus Azure-Einrichtung |
| Zusatzmaterial | [Multimodale Netze, CLIP und VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP-Notebook](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Siehe Lektion | 1 bis 2 Std. |

Hinweise zu dieser Stufe:

- Lektion 15 bietet außerdem [das Training von Word2Vec und FastText mit Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb)an. Dabei werden eigene Vektoren trainiert und in einem Nachrichtenklassifikator verglichen. Verwende dafür die [separaten Requirements](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) mit Python 3.11 oder 3.12.
- Die [README-Datei zu Lektion 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) weist darauf hin, dass der VAE-Abschnitt des TensorFlow-Notebooks veraltete APIs verwendet, die Keras 3 nicht unterstützt, und verweist stattdessen auf ein Keras-Beispiel.
- Die [README-Datei zu Lektion 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) kennzeichnet die YOLO-Artikel als historisch. Lies sie, um die Konzepte kennenzulernen.
- Im MAI-Praktikum werden Bilder erstellt und bearbeitet. Es klassifiziert oder erkennt nichts und ersetzt daher nicht die Lektionen 7 bis 12.

**Zwischenziel.** Du bist bereit weiterzumachen, wenn du Folgendes kannst:

- Lade ein Bild mit OpenCV und wende einen einfachen Filter oder Vorgang darauf an.
- Erkläre, was die Filter eines Faltungsnetzes bewirken und was eine Pyramidenarchitektur ist.
- Beschreibe Transfer Learning und verwende ein vortrainiertes Netz als Merkmalsextraktor.
- Erkläre, wie ein Generator und ein Diskriminator gegeneinander trainiert werden.
- Definiere IoU und Non-Maximum Suppression und erkläre, was die Segmentierung zur Erkennung hinzufügt.

### Stufe 4: Verarbeitung natürlicher Sprache (Lektionen 13 bis 20)

**Ziel:** Wandle Text in Zahlen um, lerne Wort-Embeddings kennen und gehe dann von rekurrenten Netzen zu Transformern und Sprachmodellen über.

**Voraussetzungen:** Lies die [README-Datei zum NLP-Abschnitt](./lessons/5-NLP/README.md) bevor du irgendetwas installierst. Sie erläutert Einschränkungen der Bibliotheken und gibt Tipps zum GPU-Speicher. Laut README sind die Anforderungsdateien der Lektionen veraltet und sollten nicht unverändert installiert werden.

| Reihenfolge | Lektion | Aufgaben | Frameworks | Geschätzter Zeitaufwand |
| -- | -- | -- | -- | -- |
| 13 | [Textrepräsentation. BoW und TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Ein Notebook: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) oder [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Aufgabe: [Notebooks](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 bis 2 Std. |
| 14 | [Embeddings. Word2Vec und GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Ein Notebook: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) oder [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Aufgabe: [Notebooks](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 bis 2 Std. |
| 15 | [Sprachmodellierung](./lessons/5-NLP/15-LanguageModeling/README.md) | Ein CBoW-Notebook: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) oder [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Praktikum: [Ein Skip-Gram-Modell trainieren](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 bis 2 Std., Praktikum +1 bis 3 Std. |
| 16 | [Rekurrente neuronale Netze](./lessons/5-NLP/16-RNN/README.md) | Ein Notebook: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) oder [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Aufgabe: [Notebooks](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 bis 2 Std. |
| 17 | [Generative rekurrente Netze](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Ein Notebook: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) oder [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Praktikum: [Textgenerierung auf Wortebene](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 bis 2 Std., Praktikum +1 bis 3 Std. |
| 18 | [Transformer und BERT](./lessons/5-NLP/18-Transformers/README.md) | Ein Notebook: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) oder [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Aufgabe: [siehe Lektion](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 bis 2 Std. |
| 19 | [Erkennung benannter Entitäten](./lessons/5-NLP/19-NER/README.md) | [NER-Notebook](./lessons/5-NLP/19-NER/NER-TF.ipynb). Praktikum: [medizinische Entitäten](./lessons/5-NLP/19-NER/lab/README.md), wofür ein Datensatz benötigt wird, den du nach der Registrierung herunterladen kannst. | Nur TensorFlow | 1 bis 2 Std., Praktikum +1 bis 3 Std. |
| 20 | [Vortrainierte große Sprachmodelle](./lessons/5-NLP/20-LangModels/README.md) | [GPT-Notebook](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Es führt ein Modell lokal aus. Die gehostete Option in der Lektion ist optional. | Nur PyTorch | 1 bis 2 Std. |

Hinweise zu dieser Stufe:

- Lektion 20 nennt mehrere Modelle als Teil der Geschichte. Sie zeigen, wie sich das Fachgebiet entwickelt hat. Ein aktuelles gehostetes Modell findest du in der Lektion und im dort verlinkten Zeitplan zur Einstellung.
- Im README des NLP-Abschnitts wird für große Modelle eine GPU empfohlen. Außerdem enthält es Tipps bei Problemen mit dem GPU-Speicher.

**Kontrollpunkt.** Du bist bereit weiterzumachen, wenn du Folgendes kannst:

- Einen Satz in einen Bag-of-Words- oder TF-IDF-Vektor umwandeln und erklären, warum TF-IDF das Gewicht häufiger Wörter verringert.
- Erklären, was ein Worteinbettungsvektor ist, und vortrainierte Einbettungsvektoren verwenden.
- Beschreiben, wie sich eine rekurrente Zelle und ein LSTM an vorherige Wörter erinnern.
- Self-Attention auf hoher Ebene erklären und erläutern, wie sich BERT von einem rekurrenten Netzwerk unterscheidet.
- Erklären, was die Perplexität misst und worin sich ein lokales von einem gehosteten Modell unterscheidet.

### Phase 5: Weitere Techniken (Lektionen 21 bis 23)

**Ziel:** Ansätze außerhalb des Mainstreams neuronaler Netze kennenlernen: Evolution, Lernen durch Belohnung und Agentengruppen.

**Voraussetzungen:** Für die Lektionen 21 und 23 sind nur wenige Kenntnisse aus früheren Phasen nötig. Lektion 22 baut auf den Lektionen zu neuronalen Netzen auf.

| Reihenfolge | Lektion | Aufgabe | Frameworks | Geschätzte Dauer |
| -- | -- | -- | -- | -- |
| 21 | [Genetische Algorithmen](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Genetik-Notebook](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Aufgabe: [Diophantische Gleichung](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Ein Notebook | 1 bis 2 Std. |
| 22 | [Deep Reinforcement Learning](./lessons/6-Other/22-DeepRL/README.md) | Ein CartPole-Notebook: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) oder [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Praktikum: [Mountain Car trainieren](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5 bis 3 Std., Praktikum zusätzlich 1 bis 3 Std. |
| 23 | [Multi-Agent-Systeme](./lessons/6-Other/23-MultiagentSystems/README.md) | Lektüre und NetLogo-Modelle. Aufgabe: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Keine | 1 bis 2 Std. |

Lektion 22 verwendet Gymnasium. Nachdem du ein Notebook zu Policy-Gradienten oder Actor-Critic ausprobiert hast, vergleiche es mit [Deep Q-Networks in PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), das den Wert jeder Aktion lernt. Plane zusätzliche Zeit für die 400 Trainingsdurchläufe ein. Um die Umgebung auf dem Bildschirm darzustellen, sind zusätzliche Bibliotheken und ein Display erforderlich. Ergebnisse aus einem Lauf mit festgelegtem Startwert belegen nicht, dass das Verfahren über mehrere Läufe hinweg zuverlässig ist.

**Kontrollpunkt.** Du bist bereit weiterzumachen, wenn du Folgendes kannst:

- Die Schritte eines genetischen Algorithmus beschreiben: Population, Selektion, Crossover und Mutation.
- Mit eigenen Worten erklären, was eine Policy und eine Belohnung beim Reinforcement Learning sind.
- Eine Gymnasium-Umgebung ausführen und beschreiben, was der Agent beobachtet und tut.
- Beschreiben, was ein NetLogo-Modell simuliert und wo seine Grenzen liegen.

### Phase 6: Ethik (Lektion 24)

**Ziel:** Die Prinzipien verantwortungsvoller KI kennenlernen und erfahren, warum sie für das, was du entwickelst, wichtig sind.

**Voraussetzungen:** Im Lektionstext steht, dass du an diesem Punkt den Kurs fast abgeschlossen hast. Daher eignet sich diese Lektion am besten als letzte. Du kannst sie aber auch früher lesen.

| Reihenfolge | Lektion | Aufgabe | Frameworks | Geschätzte Dauer |
| -- | -- | -- | -- | -- |
| 24 | [KI-Ethik und verantwortungsvolle KI](./lessons/7-Ethics/README.md) | Quizze, Lektüre und der verlinkte Microsoft-Learn-Lernpfad zum Selbststudium. | Keine | 20 bis 40 Min. |

**Kontrollpunkt.** Du bist bereit, den Kurs abzuschließen, wenn du Folgendes kannst:

- Die sechs Prinzipien verantwortungsvoller KI aus der Lektion nennen und jeweils ein Beispiel geben.
- Erklären, warum allein ein Ausgleich der Daten keine Fairness garantiert.
- Zwei Tools aus der Responsible AI Toolbox nennen.

## Lerntipps

1. **Neu starten und alles ausführen.** Bevor du einem Notebook vertraust, starte den Kernel neu und führe alle Zellen von Anfang an aus. Die Anleitung zur Ausführung empfiehlt dies, denn alte Ausgaben zeigen nicht, ob der aktuelle Code funktioniert.
2. **Immer nur eine Sache ändern.** Viele Notebooks enthalten Aufgaben, bei denen du den Code anpassen sollst. Ändere eine Einstellung, führe den Code aus und notiere, was sich geändert hat.
3. **Ein Lerntagebuch führen.** Schreibe nach jeder Lektion drei Zeilen: was du gelernt hast, was dich verwirrt hat und was du als Nächstes ausprobieren möchtest.
4. **Die Quizze bearbeiten.** Das erste Quiz zeigt dir, worauf du achten solltest. Das zweite zeigt, was du behalten hast.
5. **Ein Framework auswählen.** Laut den Lektionen kannst du einem Framework folgen. Ein Wechsel in der Mitte erschwert Vergleiche.
6. **Eine kleinere Variante verwenden, wenn das Training langsam ist.** Die Anleitung zur Fehlerbehebung empfiehlt Beispieldaten. Das NLP-README empfiehlt eine kleinere Minibatch-Größe, wenn der Speicher knapp wird. Wenn du nicht warten kannst, lies die gespeicherten Ausgaben im Notebook.
7. **Vor dem Ausführen lesen.** Überprüfe den Code, bevor du ihn ausführst, und lade keine Notebooks oder Modelldateien aus Quellen, denen du nicht vertraust.
8. **Umgebungen getrennt halten.** Wenn eine Lektion eine andere Bibliotheksversion benötigt, erstelle eine neue Umgebung. Aktualisiere nicht alles in deiner Kursumgebung.

## Weiterlernen

### Microsoft Learn

Das Kurs-README verlinkt auf diese Module und Sammlungen:

- [Microsoft-Learn-Sammlung für diesen Kurs](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Einführung in Computer Vision mit TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Einführung in die Verarbeitung natürlicher Sprache mit TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Prinzipien und Praktiken verantwortungsvoller KI verinnerlichen](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Erste Schritte mit KI-Anwendungen und Agents in Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Generative-KI-Apps in Microsoft Foundry entwickeln](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Weitere Lehrpläne

Das Kurs-README führt verwandte Kurse desselben Teams auf. Diese eignen sich gut als nächste Schritte:

| Wenn du Folgendes lernen möchtest … | Probiere Folgendes aus |
| -- | -- |
| Klassisches maschinelles Lernen | [ML for Beginners](https://aka.ms/ml-beginners) |
| Mit Daten arbeiten | [Data Science for Beginners](https://aka.ms/datascience-beginners) |
| Anwendungen mit generativer KI | [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) |
| Agents | [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) |
| Das Model Context Protocol | [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) |

Den vollständigen Überblick findest du im Abschnitt „Other Curricula“ des [Kurs-README](./README.md) .

### Community

- Tritt dem [Microsoft Foundry Discord-Server](https://discord.gg/nTYy5BXMWG) bei, um andere Lernende kennenzulernen.
- Stelle Fragen zu Produkten im [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum).
- Beteilige dich an den [Kursdiskussionen](https://github.com/microsoft/AI-For-Beginners/discussions) oder [melde ein Problem](https://github.com/microsoft/AI-For-Beginners/issues) , wenn dir ein Fehler auffällt.

## Häufige Probleme

Diese Einträge findest du in der [Anleitung zur Fehlerbehebung](./troubleshoot.md). Beginne dort mit den Schritten.

| Wenn Folgendes auftritt … | Lies |
| -- | -- |
| `ModuleNotFoundError` oder Importfehler oder eine falsche Python-Version | Probleme mit der Python-Umgebung (Eintrag 2) |
| `jupyter: command not found` | Jupyter nicht installiert (Eintrag 3) |
| Versionskonflikte oder Warnungen zu inkompatiblen Paketen | Konflikte bei Abhängigkeitsversionen (Eintrag 4) |
| Eine fehlende Konfiguration oder `KeyError` für eine Einstellung | Umgebungsvariablen nicht festgelegt (Eintrag 5) |
| Ein Notebook, das sich nicht öffnen lässt | Notebook lässt sich nicht öffnen oder ausführen (Eintrag 6) |
| Der Kernel stürzt ab oder startet neu, oder der Speicher reicht nicht aus | Kernel stürzt ab oder friert ein (Eintrag 7) |
| Langsame Notebooks | Notebooks laufen langsam (Eintrag 8) |
| Das Klonen schlägt fehl | Repository lässt sich nicht richtig klonen (Eintrag 1) |

Du kommst immer noch nicht weiter? Durchsuche zuerst die [vorhandenen Issues](https://github.com/microsoft/AI-For-Beginners/issues) und öffne dann ein neues Issue mit dem Namen der Lektion und der vollständigen Fehlermeldung.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->