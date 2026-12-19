# Multimodale Netzwerke

Nach dem Erfolg von Transformer-Modellen bei der Lösung von NLP-Aufgaben wurden ähnliche Architekturen auf die Computer Vision angewendet. Multimodale Modelle kombinieren verschiedene Arten von Daten, etwa Bilder und Text. In dieser Lektion stellen wir CLIP vor, das Bilder Texten zuordnet, und anschließend die Generatoren, die Bilder aus Text erstellen: DALL·E (ein eingestelltes Modell, das der Vollständigkeit halber erhalten bleibt) und die gehosteten Text-zu-Bild-Modelle, die es ersetzt haben.

## Kontrastives Sprach-Bild-Vortraining (CLIP)

Die Grundidee von CLIP besteht darin, Text-Prompts mit einem Bild zu vergleichen und festzustellen, wie gut das Bild zum Prompt passt.

![CLIP verwendet separate Bild- und Text-Encoder, um gepaarte Repräsentationen zu vergleichen](../../../../../translated_images/de/clip-arch.b3dbf20b4e8ed8be.webp)

> *Bild aus [OpenAIs CLIP-Blogbeitrag](https://openai.com/index/clip/)*

Das Modell wird mit Bildern aus dem Internet und ihren Bildunterschriften trainiert. Für jeden Batch nehmen wir N Paare aus (Bild und Text), und wandeln sie in Vektorrepräsentationen I<sub>1</sub>, ..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Diese Repräsentationen werden dann miteinander abgeglichen. Die Verlustfunktion ist so definiert, dass die Kosinusähnlichkeit zwischen Vektoren maximiert wird, die zu einem Paar gehören (z. B. I<sub>i</sub> und T<sub>i</sub>), und die Kosinusähnlichkeit zwischen allen anderen Paaren minimiert wird. Daher wird dieser Ansatz als **kontrastiv**.

Das CLIP-Modell und die Bibliothek sind verfügbar im [GitHub-Repository von OpenAI](https://github.com/openai/CLIP). Der Ansatz wird beschrieben im [CLIP-Blogbeitrag von OpenAI](https://openai.com/index/clip/)und ausführlicher in der Arbeit [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf).

Sobald dieses Modell vortrainiert ist, können wir ihm Bilder und Text-Prompts geben, um Ähnlichkeitswerte zu erhalten. Die Anwendung von Softmax auf die Werte ergibt relative Werte für die angegebenen Kandidaten, aber keine kalibrierten Wahrscheinlichkeiten dafür, dass eine Beschreibung zutrifft. Die Werte und Vorhersagen hängen von den gewählten Prompts und Alternativen ab. CLIP lässt sich für verschiedene Aufgaben verwenden:

**Bildklassifizierung**

Angenommen, wir müssen Bilder beispielsweise in Katzen, Hunde und Menschen einteilen. In diesem Fall können wir dem Modell ein Bild und eine Reihe von Text-Prompts geben: "*ein Bild einer Katze*", "*ein Bild eines Hundes*", "*ein Bild eines Menschen*". Wähle den Prompt mit dem höchsten Ähnlichkeitswert aus und beachte dabei, dass die richtige Beschreibung möglicherweise nicht unter den Optionen ist.

![Dasselbe CLIP-Diagramm: Jedes Bild wird in einem Raster mit jedem Text-Prompt abgeglichen; bei der Klassifizierung wird der höchste Wert in der Zeile eines Bildes ausgewählt](../../../../../translated_images/de/clip-class.3af42ef0b2b19369.webp)

> *Bild aus [OpenAIs CLIP-Blogbeitrag](https://openai.com/index/clip/)*

**Textbasierte Bildsuche**

Wir können auch umgekehrt vorgehen. Wenn wir eine Bildersammlung haben, können wir diese dem Modell zusammen mit einem Text-Prompt übergeben. Dadurch erhalten wir das Bild, das einem bestimmten Prompt am ähnlichsten ist.

## ✍️ Beispiel: [CLIP für Bildklassifizierung und Bildsuche verwenden](Clip.ipynb)

Öffne das [Clip.ipynb](Clip.ipynb) -Notebook, um CLIP in Aktion zu sehen.

## Bildgenerierung mit VQGAN+CLIP

CLIP kann auch zur **Bildgenerierung** aus einem Text-Prompt verwendet werden. Dazu benötigen wir ein **Generatormodell** das Bilder anhand einer Vektoreingabe erzeugen kann. Ein solches Modell heißt [VQGAN](https://compvis.github.io/taming-transformers/) (Vektorquantisiertes GAN).

Der VQGAN-Ansatz kombiniert einen Faltungsbild-Encoder und -Decoder mit einem erlernten **Codebuch**, einer Sammlung wiederverwendbarer Bildteile. Während des Trainings hilft ein patchbasierter **Diskriminator** dem Decoder, realistische Details zu erzeugen. Der Diskriminator ist ein Netzwerk, das beurteilt, ob jeder Bildausschnitt echt aussieht. Anschließend lernt ein autoregressiver Transformer, Folgen von Codebucheinträgen vorherzusagen. So erzeugt die ursprüngliche Arbeit neue Bilder. Eine separate CLIP-gesteuerte Optimierung kann den Decoder verwenden, ohne Stichproben aus diesem Transformer zu ziehen.

Erfahre mehr über VQGAN auf der Website [Taming Transformers](https://compvis.github.io/taming-transformers/) .

Weder VQGAN noch ein herkömmliches GAN garantiert für jede Eingabe ein stimmiges Bild. Mit der CLIP-Steuerung lässt sich die Generierung an einer Textbeschreibung ausrichten, ohne zu garantieren, dass das Ergebnis tatsächlich dazu passt.

![Ein Generator erzeugt ein Bild, das CLIP mit einem Text-Prompt vergleicht; der Vergleich steuert die Optimierung](../../../../../translated_images/de/vqgan.5027fe05051dfa31.webp)

Um ein Bild zu erzeugen, das zu einem Text-Prompt passt, beginnen wir mit einem zufälligen Kodierungsvektor, den wir durch VQGAN leiten, um ein Bild zu erzeugen. Anschließend wird CLIP verwendet, um eine Verlustfunktion zu berechnen, die angibt, wie gut das Bild zum Text-Prompt passt. Ziel ist es dann, diesen Verlust zu minimieren und die Parameter des Eingabevektors durch Backpropagation anzupassen.

Eine Bibliothek, die VQGAN+CLIP implementierte, war [Pixray](https://github.com/pixray/pixray). Der Hauptzweig wurde seit 2022 nicht mehr geändert. Betrachte es daher als historisches Beispiel und nicht als ein Tool, mit dem du jetzt anfangen solltest.

![Von Pixray erzeugtes Bild](../../../../../translated_images/de/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Von Pixray erzeugtes Bild](../../../../../translated_images/de/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Von Pixray erzeugtes Bild](../../../../../translated_images/de/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Mit diesem Prompt erzeugtes Bild *Nahaufnahme eines Aquarellporträts eines jungen Literaturlehrers mit einem Buch* | Mit diesem Prompt erzeugtes Bild *Nahaufnahme eines Ölporträts einer jungen Informatiklehrerin mit einem Computer* | Mit diesem Prompt erzeugtes Bild *Nahaufnahme eines Ölporträts eines älteren Mathematiklehrers vor einer Tafel*

> Bilder aus der Sammlung **Artificial Teachers** von [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (eingestellt) und sein Ersatz

DALL·E war OpenAIs erste weithin bekannte Text-zu-Bild-Modellfamilie. Sie ist **eingestellt**, und kann daher heute nicht mehr ausgeführt werden. Als Teil der Geschichte ist sie dennoch wissenswert, denn die beiden Versionen beruhten auf zwei unterschiedlichen Ideen.

* **DALL·E 1** ([Ankündigung](https://openai.com/index/dall-e/)) war eine Version von GPT-3 mit 12 Milliarden Parametern. Sie verarbeitete Text und Bild als einen einzigen Tokenstrom und konnte daher einen Text-Prompt mit Bild-Tokens fortsetzen.
* **DALL·E 2** ([Ankündigung](https://openai.com/index/dall-e-2/)) verwendete ein **Diffusionsmodell** das von CLIP-Bildeinbettungen gesteuert wurde, statt einen einzigen Tokenstrom zu verwenden. Ein Diffusionsmodell beginnt mit zufälligem Rauschen und entfernt dieses schrittweise. Siehe die [Forschungsbeschreibung der Autorinnen und Autoren](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

Auf OpenAIs [Seite zu Einstellungen](https://developers.openai.com/api/docs/deprecations) (abgerufen am 11.12.2026) sind `dall-e-2` und `dall-e-3` mit einem Abschaltdatum am 12. Mai 2026 aufgeführt; als Ersatz wird auf den Leitfaden zur Bildgenerierung verwiesen. Microsoft Learns [Liste der direkt über Azure verkauften Modelle](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (abgerufen am 11.12.2026) führt kein DALL·E-Modell mehr auf. Wir konnten nicht bestätigen, wann DALL·E 1 nicht mehr verfügbar war.

### Aktuelle Text-zu-Bild-Modelle

In Microsoft Foundry stammen Text-zu-Bild-Modelle inzwischen hauptsächlich aus zwei Modellfamilien: den **gpt-image** Modellen von OpenAI und den **MAI-Image** Modellen von Microsoft. Die oben verlinkte Learn-Seite führt die gpt-image-Modelle auf, und das optionale [Labor zu MAI-Bildmodellen](../../4-ComputerVision/X1-MAIVision/README.md) verwendet die MAI-Image-API.

Wie unterscheiden sie sich von den Ansätzen aus den Jahren 2021 und 2022? Diffusion, die Idee hinter DALL·E 2, ist inzwischen eine gängige Grundlage für Bildgeneratoren, und Microsoft beschreibt MAI-Image 2.7 in seiner [Modellkarte](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (das von uns eingesehene PDF stammt vom November 2026)als diffusionsbasiert. Eine vergleichbare Architekturbeschreibung für die gpt-image-Modelle konnten wir nicht finden und machen daher keine entsprechende Aussage. Zwei praktische Unterschiede lassen sich leichter feststellen: Aktuelle Modelle können auch Bilder **bearbeiten** die du bereitstellst, und werden als gehosteter Dienst mit deiner eigenen Bereitstellung aufgerufen, statt dass du ein Modell selbst ausführst.

Modellnamen und Termine ändern sich schnell. Diese Tabelle ist daher eine Momentaufnahme und keine Empfehlung. Sieh dir vor der Verwendung eines Modells den [Zeitplan für die Einstellung von Foundry-Modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) an.

**Bildmodelle im Dezember 2026** (Microsoft Learn, abgerufen am 11.12.2026)

| Modell | Status | Einstellungsdatum |
|---|---|---|
| gpt-image-1 | Vorschau | 2026-10-28 (bereits eingestellt) |
| gpt-image-1-mini | Allgemein verfügbar | 2027-04-07 |
| gpt-image-1.5 | Allgemein verfügbar | 2027-06-16 |
| gpt-image-2 | Allgemein verfügbar | 2027-10-21 |
| gpt-image-2.5-flare | Allgemein verfügbar | 2027-09-09 |
| gpt-image-2.5-sunburst | Allgemein verfügbar | 2027-09-09 |
| MAI-Image-2.6 und 2.6-Flash | Im Zeitplan für Einstellungen allgemein verfügbar, auf der Modellseite in der Vorschau | 2027-05-01 |
| MAI-Image-2.7 und 2.7-Flash | Vorschau | nicht aufgeführt |

Die Termine für OpenAIs eigene API können von den Azure-Terminen abweichen. So führt OpenAIs Seite zu Einstellungen `gpt-image-2` mit einem Abschaltdatum am 10. Februar 2027 auf, das früher liegt als das oben angegebene Azure-Datum. Prüfe immer die Plattform, die du verwenden willst. Wir konnten auch nicht bestätigen, ob jedes Modell für neue Nutzer verfügbar ist oder eine Registrierung erfordert. Microsofts [Seite zu eingeschränktem Zugriff](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) zufolge ist eine Registrierung nur für Modelle erforderlich, die als eingeschränkt zugänglich gekennzeichnet sind.

### Text-zu-Video

Modelle können auch kurze Videos aus Text erzeugen. OpenAIs Sora ist das bekannteste Beispiel. OpenAIs [Hilfeartikel](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (abgerufen am 11.12.2026) zufolge wurden die Sora-Web- und App-Angebote am 26. April 2026 und die Sora-API am 24. September 2026 eingestellt. Auf derselben Seite zu Einstellungen ist `sora-2` aufgeführt, ohne dass ein direkter Ersatz genannt wird. Dennoch wurde es auf Microsoft Learns Modellseite am selben Tag weiterhin als `sora-2` „in der Vorschau“ beschrieben, und wir konnten das Datum seiner Einstellung auf Azure nicht überprüfen. Da sich die Quellen widersprechen, verwendet oder empfiehlt diese Lektion kein Videomodell.

## Bilder aus dem Jahr 2023

Diese drei Bilder wurden im Juni 2023 mit DALL·E 2 erstellt, das inzwischen eingestellt wurde. Sie zeigen, was Bildgeneratoren damals leisten konnten. Wenn du das Experiment wiederholen möchtest, verwende ein aktuelles Modell.

![Nahaufnahme eines Aquarellporträts eines jungen Literaturlehrers mit einem Buch](../../../../../translated_images/de/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Nahaufnahme eines Ölporträts einer jungen Informatiklehrerin mit einem Computer](../../../../../translated_images/de/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Ölporträt eines älteren Mathematiklehrers vor einer Tafel](../../../../../translated_images/de/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Juni 2023, DALL·E 2 (eingestellt). Prompt: *Nahaufnahme eines Aquarellporträts eines jungen Literaturlehrers mit einem Buch* | Juni 2023, DALL·E 2 (eingestellt). Prompt: *Nahaufnahme eines Ölporträts einer jungen Informatiklehrerin mit einem Computer* | Juni 2023, DALL·E 2 (eingestellt). Prompt: *Nahaufnahme eines Ölporträts eines älteren Mathematiklehrers vor einer Tafel*

Erzeugte Bilder können Vorurteile aus den Trainingsdaten widerspiegeln oder Personen und Details falsch darstellen. Prüfe die Ergebnisse im Hinblick auf den vorgesehenen Verwendungszweck, informiere andere darüber, wenn ein Bild KI-generiert ist, und behandle erzeugte Inhalte nicht als Belege.

## Ein gehostetes Text-zu-Bild-Modell ausprobieren

Wenn du Bilder mit einem aktuellen gehosteten Modell generieren und bearbeiten möchtest, sieh dir das optionale [Labor zu MAI-Bildmodellen](../../4-ComputerVision/X1-MAIVision/README.md)an. Dafür benötigst du ein Azure-Konto, und jedes Bild kostet Geld. Der Live-Test wurde am 11.12.2026 mit einem Modell durchgeführt.

## Referenzen

* VQGAN-Arbeit: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIP-Arbeit: [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->