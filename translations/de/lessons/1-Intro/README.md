# Einführung in die KI

![Zusammenfassung der Inhalte zur Einführung in die KI als Kritzelei](../../../../translated_images/de/ai-intro.bf28d1ac4235881c.webp)

> Sketchnote von [Tomomi Imura](https://twitter.com/girlie_mac)

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/1)

**Künstliche Intelligenz** (kurz KI) ist eine spannende wissenschaftliche Disziplin, die untersucht, wie wir Computer intelligentes Verhalten zeigen lassen können, also beispielsweise Dinge tun, die Menschen gut können.

Ursprünglich wurden Computer von [Charles Babbage](https://en.wikipedia.org/wiki/Charles_Babbage) erfunden, um Zahlen nach einem genau festgelegten Verfahren – einem Algorithmus – zu verarbeiten. Moderne Computer folgen, obwohl sie wesentlich fortschrittlicher sind als das ursprüngliche Modell aus dem 19. Jahrhundert, immer noch derselben Idee kontrollierter Berechnungen. Daher lässt sich ein Computer so programmieren, dass er etwas tut, wenn wir die genaue Abfolge der Schritte kennen, die zum Erreichen des Ziels erforderlich sind.

![Foto einer Person](../../../../translated_images/de/dsh_age.d212a30d4e54fb5f.webp)

> Foto von [Vickie Soshnikova](http://twitter.com/vickievalerie)

> ✅ Das Alter einer Person anhand eines Fotos zu schätzen, lässt sich nur schwer als vollständiger Satz expliziter Regeln ausdrücken. Eine Schätzung kann falsch oder verzerrt sein und sollte daher nicht als bestätigtes Alter einer Person behandelt werden.

---

Es gibt jedoch Aufgaben, für die sich nur schwer vollständige Regeln formulieren lassen. Betrachten wir die Schätzung des Alters einer Person anhand eines Fotos. Statt von Hand geschriebener Regeln kann ein Computer anhand vieler Fotos lernen, denen das richtige Alter zugeordnet ist. Dieser Ansatz wird **maschinelles Lernen**, genannt und wird später in dieser Lektion behandelt. Die Schätzungen können weiterhin ungenau sein.

✅ Überlege dir Aufgaben, die du einem Computer übertragen könntest und bei denen KI hilfreich wäre. Denke an die Bereiche Finanzen, Medizin und Kunst – wie profitieren diese Bereiche heute von KI?

## Schwache KI vs. starke KI

Schwache KI | Starke KI
---------------------------------------|-------------------------------------
Schwache KI bezeichnet KI-Systeme, die für eine bestimmte Aufgabe oder eine eng umrissene Gruppe von Aufgaben entwickelt und trainiert wurden.|Starke KI oder künstliche allgemeine Intelligenz (AGI)bezeichnet KI-Systeme mit menschenähnlicher Intelligenz und Verständnis.
Diese KI-Systeme können die Aufgaben ausführen, für die sie entwickelt oder trainiert wurden, und oft sehr gut. Das allein belegt jedoch keine allgemeine Intelligenz auf menschlichem Niveau.|Die Definitionen unterscheiden sich, aber AGI bezeichnet im Allgemeinen die Fähigkeit, ein breites Spektrum intellektueller Aufgaben zu erlernen und auszuführen. Bewusstsein ist eine separate, umstrittene Frage und keine allgemein anerkannte Voraussetzung.
Beispiele für schwache KI sind virtuelle Assistenten wie Siri oder Alexa, Empfehlungsalgorithmen von Streamingdiensten und Chatbots, die für bestimmte Kundendienstaufgaben entwickelt wurden.|Das Erreichen starker KI ist ein langfristiges Ziel der KI-Forschung und würde die Entwicklung von KI-Systemen erfordern, die über ein breites Spektrum von Aufgaben und Kontexten hinweg schlussfolgern, lernen, verstehen und sich anpassen können.
Schwache KI ist hoch spezialisiert und verfügt außerhalb ihres eng begrenzten Bereichs weder über menschenähnliche kognitive Fähigkeiten noch über allgemeine Problemlösungsfähigkeiten.|Starke KI ist derzeit ein theoretisches Konzept, und kein KI-System hat dieses Niveau allgemeiner Intelligenz erreicht.

Weitere Informationen findest du unter **[Künstliche allgemeine Intelligenz](https://en.wikipedia.org/wiki/Artificial_general_intelligence)** (AGI).
## Die Definition von Intelligenz und der Turing-Test

Eines der Probleme im Umgang mit dem Begriff **[Intelligenz](https://en.wikipedia.org/wiki/Intelligence)** besteht darin, dass es keine klare Definition dieses Begriffs gibt. Man kann argumentieren, dass Intelligenz mit **abstraktem Denken**, oder mit **Selbstbewusstsein**, zusammenhängt, doch wir können sie nicht genau definieren.

![Foto einer Katze](../../../../translated_images/de/photo-cat.8c8e8fb760ffe457.webp)

> [Foto](https://unsplash.com/photos/75715CVEJhI) von [Amber Kipp](https://unsplash.com/@sadmax) auf Unsplash

Um die Mehrdeutigkeit des Begriffs *Intelligenz*, zu erkennen, versuche, folgende Frage zu beantworten: „Ist eine Katze intelligent?“ Verschiedene Menschen beantworten diese Frage oft unterschiedlich, da es keinen allgemein anerkannten Test gibt, der die Aussage belegt oder widerlegt. Und falls du meinst, es gäbe einen – versuche doch einmal, deine Katze einem IQ-Test zu unterziehen …

✅ Überlege kurz, wie du Intelligenz definierst. Ist eine Krähe, die ein Labyrinth lösen und an Futter gelangen kann, intelligent? Ist ein Kind intelligent?

---

Bei der Diskussion über AGI überlegen Forschende, wie sich die Fähigkeiten eines Systems bewerten lassen. [Alan Turing](https://en.wikipedia.org/wiki/Alan_Turing) schlug ein Imitationsspiel vor, das heute allgemein als **[Turing-Test](https://en.wikipedia.org/wiki/Turing_test)**. bezeichnet wird. Bei einer Variante versucht eine menschliche Versuchsperson in einem Textgespräch, einen Computer von einem Menschen zu unterscheiden. Das Ergebnis misst die Leistung in diesem bestimmten Szenario; für sich genommen belegt es weder allgemeine Intelligenz noch Bewusstsein.

> Ein Chatbot namens [Eugene Goostman](https://en.wikipedia.org/wiki/Eugene_Goostman), der in St. Petersburg entwickelt wurde, kam 2014 dem Bestehen des Turing-Tests nahe, indem er einen cleveren Persönlichkeitstrick einsetzte. Gleich zu Beginn gab er an, ein 13-jähriger ukrainischer Junge zu sein, was seinen Wissensmangel und einige Unstimmigkeiten im Text erklären sollte. Nach einem fünfminütigen Dialog überzeugte der Bot 30 % der Richter davon, dass er ein Mensch sei – ein Maßstab, von dem Turing glaubte, dass eine Maschine ihn bis zum Jahr 2000 erreichen könnte. Man sollte jedoch verstehen, dass dies nicht bedeutet, dass wir ein intelligentes System geschaffen haben oder dass ein Computersystem die menschliche Verhörperson getäuscht hat – das System täuschte die Menschen nicht, sondern die Bot-Entwickler taten es.!

✅ Wurdest du schon einmal von einem Chatbot getäuscht und dachtest, du würdest mit einem Menschen sprechen? Wie hat er dich überzeugt?

## Verschiedene Ansätze zur KI

Wenn ein Computer sich wie ein Mensch verhalten soll, müssen wir irgendwie unsere Denkweise im Computer modellieren. Deshalb müssen wir versuchen zu verstehen, was einen Menschen intelligent macht.

> Um Intelligenz in eine Maschine programmieren zu können, müssen wir verstehen, wie unsere eigenen Entscheidungsprozesse funktionieren. Wenn du ein wenig Selbstbeobachtung betreibst, wirst du feststellen, dass manche Vorgänge unbewusst ablaufen – zum Beispiel können wir eine Katze von einem Hund unterscheiden, ohne darüber nachzudenken –, während andere Schlussfolgerungen erfordern.

Für dieses Problem gibt es zwei mögliche Ansätze:

Top-down-Ansatz (Symbolisches Schlussfolgern) | Bottom-up-Ansatz (Neuronale Netze)
---------------------------------------|-------------------------------------
Ein Top-down-Ansatz modelliert, wie ein Mensch schlussfolgert, um ein Problem zu lösen. Dabei wird **Wissen** von einem Menschen erfasst und in einer für Computer lesbaren Form dargestellt. Außerdem müssen wir eine Methode entwickeln, um **Schlussfolgerungen** in einem Computer zu modellieren. | Ein Bottom-up-Ansatz modelliert die Struktur des menschlichen Gehirns, das aus einer enormen Anzahl einfacher Einheiten besteht, den sogenannten **Neuronen.**. Jedes Neuron funktioniert wie ein gewichteter Durchschnitt seiner Eingaben. Wir können ein Netzwerk aus Neuronen trainieren, nützliche Probleme zu lösen, indem wir ihm **Trainingsdaten**.

bereitstellen.

* Ein **emergenter**, **synergetischer** oder **Multi-Agenten-Ansatz** beruht auf der Tatsache, dass komplexes intelligentes Verhalten durch das Zusammenwirken einer großen Anzahl einfacher Agenten entstehen kann. Der [evolutionären Kybernetik](https://en.wikipedia.org/wiki/Global_brain#Evolutionary_cybernetics)zufolge kann Intelligenz *aus einfacheren, reaktiven Verhaltensweisen* im Prozess des *Metasystemübergangs*.

* entstehen. **Ein evolutionärer Ansatz**, oder **genetischer Algorithmus** ist ein Optimierungsverfahren, das auf den Prinzipien der Evolution beruht.

Diese Ansätze betrachten wir später im Kurs. Im Moment konzentrieren wir uns jedoch auf zwei Hauptrichtungen: Top-down und Bottom-up.

### Der Top-down-Ansatz

Bei einem **Top-down-Ansatz**, versuchen wir, unser Schlussfolgern zu modellieren. Da wir unsere Gedanken beim Schlussfolgern nachvollziehen können, können wir versuchen, diesen Prozess zu formalisieren und im Computer zu programmieren. Das nennt man **symbolisches Schlussfolgern.**.

Menschen haben oft bestimmte Regeln im Kopf, die ihre Entscheidungsprozesse leiten. Wenn eine Ärztin oder ein Arzt beispielsweise einen Patienten untersucht, kann sie oder er feststellen, dass die Person Fieber hat und daher möglicherweise eine Entzündung im Körper vorliegt. Durch die Anwendung einer großen Zahl von Regeln auf ein konkretes Problem kann eine Ärztin oder ein Arzt möglicherweise eine abschließende Diagnose stellen.

Dieser Ansatz stützt sich stark auf **Wissensrepräsentation** und **Schlussfolgern.**. Wissen von einer menschlichen Fachperson zu erfassen, kann schwierig sein, da Menschen nicht immer jeden Schritt einer Entscheidung erklären können. Bei Aufgaben wie der Schätzung des Alters anhand eines Fotos kann es besonders schwierig sein, einen vollständigen und zuverlässigen Regelsatz zu formulieren.

### Der Bottom-up-Ansatz

Alternativ können wir versuchen, die einfachsten Elemente unseres Gehirns zu modellieren – ein Neuron. Wir können ein sogenanntes **künstliches neuronales Netz** in einem Computer aufbauen und ihm dann anhand von Beispielen beibringen, Probleme zu lösen. Dieser Prozess ähnelt der Art und Weise, wie ein neugeborenes Kind durch Beobachtungen seine Umgebung kennenlernt.

✅ Informiere dich ein wenig darüber, wie Babys lernen. Was sind die grundlegenden Bestandteile des Gehirns eines Babys?

> | Was ist mit ML?         |      |
> |--------------|-----------|
> | Ein Teilgebiet der künstlichen Intelligenz, bei dem Computer anhand von Daten lernen, ein Problem zu lösen, heißt **maschinelles Lernen.**. Klassisches maschinelles Lernen behandeln wir in diesem Kurs nicht – dafür verweisen wir auf einen separaten Kurs: [Maschinelles Lernen für Anfänger](http://aka.ms/ml-beginners) . |   ![ML für Anfänger](../../../../translated_images/de/ml-for-beginners.9e4fed176fd5817d.webp)    |

## Ein kurzer Überblick über die Geschichte der KI

Die künstliche Intelligenz entstand Mitte des 20. Jahrhunderts als Forschungsgebiet. Anfangs war symbolisches Schlussfolgern ein vorherrschender Ansatz, der zu einer Reihe wichtiger Erfolge führte, darunter Expertensysteme – Computerprogramme, die in begrenzten Problembereichen wie Fachleute handeln konnten. Es wurde jedoch bald klar, dass sich ein solcher Ansatz nur schlecht skalieren lässt. Wissen von einer Fachperson zu erfassen, es in einem Computer darzustellen und die Wissensbasis korrekt zu halten, erweist sich als sehr komplex und ist in vielen Fällen zu teuer, um praktisch umsetzbar zu sein. Das führte zum sogenannten [KI-Winter](https://en.wikipedia.org/wiki/AI_winter) in den 1970er-Jahren.

<img alt="Brief History of AI" src="../../../../translated_images/de/history-of-ai.7e83efa70b537f5a.webp" width="70%"/>

> Bild von [Dmitry Soshnikov](http://soshnikov.com)

Im Laufe der Zeit wurden Rechenressourcen günstiger und mehr Daten verfügbar. Daher erzielten Ansätze mit neuronalen Netzen zunehmend große Erfolge im Vergleich mit Menschen, etwa bei Computer Vision oder Spracherkennung. Im letzten Jahrzehnt wurde der Begriff künstliche Intelligenz meist als Synonym für neuronale Netze verwendet, da die meisten KI-Erfolge, von denen wir hören, auf ihnen beruhen.

Wir können beobachten, wie sich die Ansätze verändert haben, zum Beispiel bei der Entwicklung eines Schachprogramms:

* Frühe Schachprogramme beruhten auf Suche – ein Programm versuchte ausdrücklich, mögliche Züge eines Gegners für eine bestimmte Anzahl der folgenden Züge vorauszuberechnen und wählte anhand der besten in wenigen Zügen erreichbaren Stellung einen optimalen Zug aus. Dies führte zur Entwicklung des sogenannten [Alpha-Beta-Suchalgorithmus](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) .
* Suchstrategien funktionieren gegen Ende des Spiels gut, wenn der Suchraum durch eine geringe Anzahl möglicher Züge begrenzt ist. Zu Beginn des Spiels ist der Suchraum jedoch riesig. Der Algorithmus lässt sich verbessern, indem er aus bereits gespielten Partien zwischen Menschen lernt. Bei späteren Experimenten kam das sogenannte [fallbasierte Schließen](https://en.wikipedia.org/wiki/Case-based_reasoning)zum Einsatz, bei dem das Programm in der Wissensbasis nach Fällen suchte, die der aktuellen Spielsituation sehr ähnlich waren.
* Moderne Programme, die menschliche Spieler besiegen, beruhen auf neuronalen Netzen und [bestärkendem Lernen](https://en.wikipedia.org/wiki/Reinforcement_learning), wobei die Programme ausschließlich dadurch Schach lernen, dass sie lange gegen sich selbst spielen und aus ihren eigenen Fehlern lernen – ähnlich wie Menschen beim Schachlernen. Ein Computerprogramm kann jedoch in viel kürzerer Zeit wesentlich mehr Partien spielen und daher viel schneller lernen.

✅ Informiere dich ein wenig über andere Spiele, die von KI-Systemen gespielt wurden.

Ähnlich lässt sich beobachten, wie sich der Ansatz zur Entwicklung „sprechender Programme“ (verändert hat, die den Turing-Test bestehen könnten) :

* Frühe Programme dieser Art, wie [Eliza](https://en.wikipedia.org/wiki/ELIZA), beruhten auf sehr einfachen grammatikalischen Regeln und der Umformulierung des Eingabesatzes in eine Frage.
* Sprachassistenten wie Siri oder Alexa sind Hybridsysteme. Sie verwenden neuronale Netze, um Sprache in Text umzuwandeln und unsere Absicht zu erkennen, und setzen dann Schlussfolgerungsverfahren oder explizite Algorithmen ein, um die gewünschten Aktionen auszuführen. Produkte in diesem Bereich verändern sich schnell: Microsoft stellte Cortana 2023 und 2024 ein, und Google begann im September 2026 damit, Google Assistant auf Smartphones durch Gemini zu ersetzen.
* Moderne große Sprachmodelle können Dialoge zu vielen Themen führen. Anwendungen können sie mit Werkzeugen oder anderen Komponenten kombinieren, doch ihre flüssig formulierten Antworten können trotzdem falsch sein.

<img alt="the Turing test's evolution" src="../../../../translated_images/de/turing-test-evol.4184696701293ead.webp" width="70%"/>

> Bild von Dmitry Soshnikov, [Foto](https://unsplash.com/photos/r8LmVbUKgns) von [Marina Abrosimova](https://unsplash.com/@abrosimova_marina_foto), Unsplash

## Aktuelle KI-Forschung

Das starke Wachstum der Forschung zu neuronalen Netzen begann um 2010, als große öffentliche Datensätze verfügbar wurden. Eine riesige Bildersammlung namens [ImageNet](https://en.wikipedia.org/wiki/ImageNet), die rund 14 Millionen annotierte Bilder enthält, führte zur Entstehung der [ImageNet Large Scale Visual Recognition Challenge](https://image-net.org/challenges/LSVRC/).

![Genauigkeit bei ILSVRC](../../../../lessons/1-Intro/images/ilsvrc.gif)

> Bild von [Dmitry Soshnikov](http://soshnikov.com)

Im Jahr 2012 [AlexNet](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) zeigte die Wirksamkeit tiefer [Convolutional Neural Networks](../4-ComputerVision/07-ConvNets/README.md) bei der ImageNet-Klassifikation. CNNs wurden bereits vor 2012 zur Bildklassifikation eingesetzt. 2015 erzielte die ResNet-Architektur eine weitere Verbesserung beim ImageNet-Klassifizierungsbenchmark ([ResNet-Artikel](https://doi.org/10.1109/CVPR.2016.90)).

Seitdem haben sich neuronale Netze bei vielen Aufgaben als sehr leistungsfähig erwiesen:

---

Jahr | Berichtete Benchmark-Vergleiche mit Menschen
-----|--------
2015 | [Bildklassifikation](https://doi.org/10.1109/ICCV.2015.123)
2016 | [Konversationelle Spracherkennung](https://arxiv.org/abs/1610.05256)
2018 | [Automatische maschinelle Übersetzung](https://arxiv.org/abs/1803.05567) (Chinesisch-Englisch)
2020 | [Bildbeschreibung](https://arxiv.org/abs/2009.13682)

Diese Vergleiche beziehen sich auf bestimmte Datensätze, Evaluierungsmethoden und Aufgaben; sie bedeuten nicht, dass ein System in jeder Situation mit menschlichen Fähigkeiten gleichzieht.

Große Sprachmodelle wie BERT und GPT werden mit großen Textsammlungen trainiert und können für spezifischere Aufgaben angepasst werden. Ihre Ausgaben müssen evaluiert werden, insbesondere wenn Fehler Schaden verursachen können. Mehr über [die Verarbeitung natürlicher Sprache](../5-NLP/README.md) erfahren wir später in diesem Kurs.

## 🚀 Herausforderung

Unternimm eine Tour durchs Internet, um herauszufinden, wo deiner Meinung nach KI am effektivsten eingesetzt wird. Ist es eine Karten-App, ein Sprach-zu-Text-Dienst oder ein Videospiel? Recherchiere, wie das System entwickelt wurde.

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/2)

## Wiederholung und Selbststudium

Lies zur Wiederholung die Geschichte der KI und des maschinellen Lernens in [dieser Lektion](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/2-history-of-ML)durch. Wähle ein Element aus der Sketchnote am Anfang jener Lektion oder dieser hier aus und recherchiere es eingehender, um den kulturellen Kontext zu verstehen, der seine Entwicklung geprägt hat.

**Aufgabe**: [Game Jam](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->