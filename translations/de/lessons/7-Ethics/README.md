# Ethische und verantwortungsvolle KI

Du hast diesen Kurs fast abgeschlossen, und ich hoffe, dass du inzwischen klar erkennst, dass KI auf einer Reihe formaler mathematischer Methoden basiert, mit denen wir Beziehungen in Daten finden und Modelle trainieren können, um bestimmte Aspekte menschlichen Verhaltens nachzubilden. In der heutigen Zeit betrachten wir KI als ein sehr leistungsfähiges Werkzeug, um Muster aus Daten zu extrahieren und diese Muster zur Lösung neuer Probleme anzuwenden.

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

In Science-Fiction sehen wir jedoch oft Geschichten, in denen KI eine Gefahr für die Menschheit darstellt. In der Regel drehen sich diese Geschichten um eine Art Aufstand der KI, bei dem die KI beschließt, sich den Menschen entgegenzustellen. Das setzt voraus, dass die KI eine Art Emotion empfindet oder Entscheidungen treffen kann, die ihre Entwickler nicht vorhergesehen haben.

Die tatsächlichen Risiken sind alltäglicher. Viele Modelle in diesem Kurs verwenden numerische Berechnungen, um Muster zu erlernen, während andere KI-Systeme symbolische Regeln verwenden. Beide Arten können durch Missbrauch oder durch Fehler und Designentscheidungen Schaden verursachen, selbst wenn niemand Schaden beabsichtigt.

## Grundsätze für verantwortungsvolle KI

Um einen versehentlichen oder absichtlichen Missbrauch von KI zu vermeiden, nennt Microsoft die wichtigen [Grundsätze für verantwortungsvolle KI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste). Die sechs Grundsätze sind:

* **Fairness**: KI-Systeme sollten alle Menschen fair behandeln. Ein Einstellungsmodell, das mit früheren Einstellungsentscheidungen trainiert wurde, kann frühere Diskriminierung wiederholen. Überprüfe die Trainingsdaten und die Ergebnisse für verschiedene Personengruppen und beziehe die betroffenen Menschen ein. Allein durch den Ausgleich der Daten wird ein System nicht fair.
* **Zuverlässigkeit und Sicherheit**: KI-Systeme sollten zuverlässig und sicher funktionieren. Modelle machen Fehler und können sich bei Daten anders verhalten als bei den Daten, mit denen sie getestet wurden. Teste das Modell in der Umgebung, in der es eingesetzt werden soll. Überlege, wie es versagen könnte, und füge Schutzmaßnahmen hinzu, die dem möglichen Schaden angemessen sind. Der Wert eines Modells ist nicht immer eine echte Wahrscheinlichkeit: Ein Modell, das „zu 90 % sicher“ ist, kann in weniger als 90 % der Fälle richtig liegen.
* **Datenschutz und Sicherheit**: KI-Systeme sollten sicher sein und die Privatsphäre respektieren. Ein Modell kann Teile seiner Trainingsdaten speichern und später preisgeben. Erhebe nur die sensiblen Daten, die du benötigst, beschränke den Zugriff darauf und prüfe die Risiken während des gesamten Lebenszyklus des Systems. Das Training eines Modells mit Daten macht diese Daten nicht privat.
* **Inklusion**: KI-Systeme sollten alle Menschen stärken und einbeziehen, unabhängig von ihrer Herkunft. Beziehe bei der Entwicklung und beim Testen eines Systems Menschen mit unterschiedlichen Bedürfnissen und Hintergründen ein, darunter auch Menschen mit Behinderungen. Überprüfe, ob das System barrierefrei ist und für Gruppen, die in den Daten selten vorkommen, gut funktioniert.
* **Transparenz**: KI-Systeme sollten verständlich sein. Informiere Menschen darüber, wann KI eingesetzt wird, wozu sie dient und wo ihre Grenzen liegen. Ein interpretierbares Modell ist ein Modell, dessen Entscheidungen Menschen erklären können. Das ist hilfreich, beweist für sich genommen aber nicht, dass ein System sicher oder fair ist.
* **Verantwortlichkeit**: Menschen sollten für KI-Systeme verantwortlich sein. Lege fest, welche Personen und Organisationen für Entscheidungen, Überwachung und die Behebung von Problemen zuständig sind. Menschliche Aufsicht funktioniert nur dann, wenn diese Personen befugt sind, ein Ergebnis anzufechten oder zu korrigieren. Es reicht nicht aus, eine Person in einen Arbeitsablauf einzubinden.

## Werkzeuge für verantwortungsvolle KI

Microsoft hat die [Responsible AI Toolbox](https://github.com/microsoft/responsible-ai-toolbox) entwickelt, die eine Reihe von Werkzeugen umfasst:

* Interpretierbarkeits-Dashboard (InterpretML)
* Fairness-Dashboard (FairLearn)
* Fehleranalyse-Dashboard
* Responsible AI Dashboard mit

   - EconML – Werkzeug für kausale Analysen, das sich auf Was-wäre-wenn-Fragen konzentriert
   - DiCE – ein Werkzeug für kontrafaktische Analysen, mit dem du erkennen kannst, welche Merkmale geändert werden müssen, um die Entscheidung des Modells zu beeinflussen

Weitere Informationen zur KI-Ethik findest du in [dieser Lektion](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) im Lehrplan für maschinelles Lernen, der Aufgaben enthält.

## Wiederholung und Selbststudium

Bearbeite dieses [Learn-Modul](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) um mehr über verantwortungsvolle KI zu erfahren.

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->