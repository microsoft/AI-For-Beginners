# Wissensrepräsentation und Expertensysteme

![Zusammenfassung der Inhalte zu symbolischer KI](../../../../translated_images/de/ai-symbolic.715a30cb610411a6.webp)

> Sketchnote von [Tomomi Imura](https://twitter.com/girlie_mac)

Das Streben nach künstlicher Intelligenz basiert auf der Suche nach Wissen, um die Welt ähnlich wie Menschen zu verstehen. Aber wie kann man dabei vorgehen?

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/3)

In den frühen Tagen der KI war der Top-down-Ansatz zur Entwicklung intelligenter Systeme (in der vorherigen Lektion besprochen) beliebt. Die Idee bestand darin, Wissen von Menschen in eine maschinenlesbare Form zu übertragen und es dann zur automatischen Problemlösung zu verwenden. Dieser Ansatz beruhte auf zwei großen Ideen:

* Wissensrepräsentation
* Schlussfolgern

## Wissensrepräsentation

Eines der wichtigen Konzepte in der symbolischen KI ist **Wissen**. Es ist wichtig, Wissen von *Information* oder *Daten*. zu unterscheiden. Man kann zum Beispiel sagen, dass Bücher Wissen enthalten, weil man Bücher studieren und dadurch zum Experten werden kann. Was Bücher jedoch enthalten, nennt man eigentlich *Daten*, und indem wir Bücher lesen und diese Daten in unser Weltmodell integrieren, wandeln wir sie in Wissen um.

> ✅ **Wissen** ist etwas, das in unserem Kopf enthalten ist und unser Verständnis der Welt darstellt. Es entsteht durch einen aktiven **Lern** prozess, bei dem Informationen, die wir erhalten, in unser aktives Weltmodell integriert werden.

Meist definieren wir Wissen nicht streng, sondern ordnen es mithilfe anderer verwandter Konzepte in die [DIKW-Pyramide](https://en.wikipedia.org/wiki/DIKW_pyramid). Sie umfasst die folgenden Konzepte:

* **Daten** sind etwas, das in physischen Medien wie geschriebenem Text oder gesprochenen Worten dargestellt wird. Daten existieren unabhängig von Menschen und können zwischen Menschen weitergegeben werden.
* **Information** ist die Art und Weise, wie wir Daten in unserem Kopf interpretieren. Wenn wir zum Beispiel das Wort *Computer*, hören, verstehen wir ungefähr, worum es sich handelt.
* **Wissen** entsteht, wenn Informationen in unser Weltmodell integriert werden. Wenn wir zum Beispiel lernen, was ein Computer ist, entwickeln wir Vorstellungen davon, wie er funktioniert, wie viel er kostet und wofür er verwendet werden kann. Dieses Netz miteinander verbundener Konzepte bildet unser Wissen.
* **Weisheit** ist eine weitere Ebene unseres Weltverständnisses und steht für *Metawissen*, z. B. eine Vorstellung davon, wie und wann Wissen eingesetzt werden sollte.

<img src="../../../../translated_images/de/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Bild [aus Wikipedia](https://commons.wikimedia.org/w/index.php?curid=37705247), von Longlivetheux – eigene Arbeit, CC BY-SA 4.0*

Das Problem der **Wissensrepräsentation** besteht also darin, eine effektive Möglichkeit zu finden, Wissen in Form von Daten in einem Computer darzustellen, damit es automatisch genutzt werden kann. Dies lässt sich als Spektrum auffassen:

![Spektrum der Wissensrepräsentation](../../../../translated_images/de/knowledge-spectrum.b60df631852c0217.webp)

> Bild von [Dmitry Soshnikov](http://soshnikov.com)

* Auf der linken Seite finden sich sehr einfache Formen der Wissensrepräsentation, die von Computern effektiv genutzt werden können. Die einfachste ist die algorithmische Repräsentation, bei der Wissen durch ein Computerprogramm dargestellt wird. Dies ist jedoch nicht die beste Art, Wissen darzustellen, da sie unflexibel ist. Wissen in unserem Kopf ist häufig nicht algorithmisch.
* Auf der rechten Seite stehen Repräsentationen wie natürliche Texte. Sie sind am leistungsfähigsten, lassen sich aber nicht für automatisches Schlussfolgern verwenden.

> ✅ Überlege eine Minute lang, wie du Wissen in deinem Kopf repräsentierst und in Notizen überführst. Gibt es ein bestimmtes Format, das dir hilft, dir Dinge besser einzuprägen?

## Klassifizierung von Repräsentationen des Computerwissens

Wir können verschiedene Methoden zur Repräsentation von Computerwissen in die folgenden Kategorien einteilen:

* **Netzwerkrepräsentationen** beruhen auf der Tatsache, dass wir in unserem Kopf ein Netzwerk miteinander verbundener Konzepte haben. Wir können versuchen, dieselben Netzwerke als Graph in einem Computer nachzubilden – als sogenanntes **semantisches Netzwerk**.

1. **Objekt-Attribut-Wert-Tripel** oder **Attribut-Wert-Paare**. Da ein Graph in einem Computer als Liste von Knoten und Kanten dargestellt werden kann, können wir ein semantisches Netzwerk mithilfe einer Liste von Tripeln repräsentieren, die Objekte, Attribute und Werte enthalten. Zum Beispiel erstellen wir die folgenden Tripel zu Programmiersprachen:

Objekt | Attribut | Wert
-------|-----------|------
Python | ist eine | dynamisch typisierte Sprache
Python | entwickelt von | Guido van Rossum
Python | Blocksyntax | Einrückung
Dynamisch typisierte Sprache | ordnet zu | Typen zur Laufzeit Werte zu

> ✅ Überlege, wie sich Tripel zur Repräsentation anderer Wissensarten verwenden lassen.

2. **Hierarchische Repräsentationen** heben hervor, dass wir in unserem Kopf oft eine Hierarchie von Objekten bilden. Zum Beispiel wissen wir, dass ein Kanarienvogel ein Vogel ist und dass alle Vögel Flügel haben. Wir haben auch eine Vorstellung davon, welche Farbe ein Kanarienvogel normalerweise hat und wie schnell er fliegt.

   - **Die Frame-Repräsentation** basiert darauf, jedes Objekt oder jede Objektklasse als einen **Frame** darzustellen, der **Slots**. enthält. Slots können mögliche Standardwerte, Werteinschränkungen oder gespeicherte Prozeduren haben, die aufgerufen werden können, um den Wert eines Slots abzurufen. Alle Frames bilden eine Hierarchie, ähnlich einer Objekthierarchie in objektorientierten Programmiersprachen.
   - **Szenarien** sind eine besondere Art von Frames, die komplexe Situationen darstellen, die sich im Laufe der Zeit entwickeln können.

**Python**

Slot | Wert | Standardwert | Bereich |
-----|-------|---------------|----------|
Name | Python | | |
Ist-ein | Dynamisch typisierte Sprache | | |
Schreibweise von Variablen | | CamelCase | |
Programmlänge | | | 5–5000 Zeilen |
Blocksyntax | Einrückung | | |

3. **Prozedurale Repräsentationen** basieren darauf, Wissen durch eine Liste von Aktionen darzustellen, die ausgeführt werden können, wenn eine bestimmte Bedingung eintritt.
   - Produktionsregeln sind Wenn-dann-Aussagen, mit denen sich Schlussfolgerungen ziehen lassen. Eine einfache Beispielregel könnte lauten: **WENN** ein Tier Federn hat **DANN** ordne es als Vogel ein. Regeln aus der realen Welt haben normalerweise Ausnahmen, daher müssen Experten sie überprüfen, bevor ein System sich auf sie stützt.
   - Algorithmen können als eine weitere Form der prozeduralen Repräsentation betrachtet werden, werden in wissensbasierten Systemen jedoch fast nie direkt eingesetzt.

4. **Logik** wurde ursprünglich von Aristoteles als Möglichkeit vorgeschlagen, universelles menschliches Wissen darzustellen.
   - Die Prädikatenlogik ist als mathematische Theorie zu ausdrucksstark, um berechenbar zu sein. Daher verwendet man normalerweise eine Teilmenge davon, etwa die in Prolog verwendeten Horn-Klauseln.
   - Beschreibungslogik ist eine Familie logischer Systeme, mit denen sich Objekthierarchien und verteilte Wissensrepräsentationen wie das *Semantic Web*.

## Expertensysteme

Zu den frühen Erfolgen der symbolischen KI gehörten sogenannte **Expertensysteme** – Computersysteme, die als Experten in einem begrenzten Problembereich agieren sollten. Sie basierten auf einer **Wissensbasis** die aus einem oder mehreren menschlichen Experten gewonnen wurde, und enthielten eine **Inferenzmaschine** die darauf aufbauend Schlussfolgerungen zog.

![Architektur des Menschen](../../../../translated_images/de/arch-human.5d4d35f1bba3ab1c.webp) | ![Wissensbasiertes System](../../../../translated_images/de/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Vereinfachte Struktur des menschlichen Nervensystems | Architektur eines wissensbasierten Systems

Expertensysteme sind nach dem Vorbild des menschlichen Schlussfolgerungssystems aufgebaut, das **Kurzzeitgedächtnis** und **Langzeitgedächtnis**. enthält. Ebenso unterscheiden wir in wissensbasierten Systemen die folgenden Komponenten:

* **Problemspeicher**: enthält Wissen über das gerade bearbeitete Problem, z. B. die Temperatur oder den Blutdruck eines Patienten und ob er eine Entzündung hat. Dieses Wissen wird auch **statisches Wissen**, genannt, weil es eine Momentaufnahme unseres aktuellen Wissens über das Problem darstellt – den sogenannten *Problemzustand*.
* **Wissensbasis**: repräsentiert langfristiges Wissen über einen Problembereich. Es wird manuell aus menschlichen Experten gewonnen und ändert sich nicht von einer Konsultation zur nächsten. Da es uns ermöglicht, von einem Problemzustand zu einem anderen zu gelangen, wird es auch **dynamisches Wissen**.
* **Inferenzmaschine**: koordiniert den gesamten Suchprozess im Zustandsraum des Problems und stellt bei Bedarf Fragen an den Benutzer. Sie ist außerdem dafür zuständig, die passenden Regeln zu finden, die auf jeden Zustand angewendet werden sollen.

Betrachten wir als Beispiel das folgende Expertensystem, das ein Tier anhand seiner körperlichen Merkmale bestimmt:

![UND-ODER-Baum](../../../../translated_images/de/AND-OR-Tree.5592d2c70187f283.webp)

> Bild von [Dmitry Soshnikov](http://soshnikov.com)

Dieses Diagramm wird als **UND-ODER-Baum**, bezeichnet und stellt eine Menge von Produktionsregeln grafisch dar. Einen Baum zu zeichnen ist zu Beginn der Wissenserfassung von einem Experten hilfreich. Um das Wissen im Computer darzustellen, ist es praktischer, Regeln zu verwenden:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Man sieht, dass jede Bedingung auf der linken Seite der Regel und die Aktion im Wesentlichen Objekt-Attribut-Wert- (OAV) Tripel sind. **Der Arbeitsspeicher** enthält die Menge der OAV-Tripel, die dem gerade bearbeiteten Problem entsprechen. Eine **Regelmaschine** sucht nach Regeln, deren Bedingungen erfüllt sind, und wendet sie an, indem sie dem Arbeitsspeicher ein weiteres Tripel hinzufügt.

> ✅ Zeichne deinen eigenen UND-ODER-Baum zu einem Thema, das dir gefällt!

### Vorwärts- und Rückwärtsinferenz

Der oben beschriebene Prozess wird **Vorwärtsinferenz**. genannt. Er beginnt mit einigen Anfangsdaten zum Problem im Arbeitsspeicher und führt dann die folgende Schlussfolgerungsschleife aus:

1. Wenn das Zielattribut im Arbeitsspeicher vorhanden ist, anhalten und das Ergebnis ausgeben
2. Alle Regeln suchen, deren Bedingung derzeit erfüllt ist – die **Konfliktmenge** von Regeln ermitteln.
3. Eine **Konfliktauflösung** durchführen – eine Regel auswählen, die in diesem Schritt ausgeführt wird. Es gibt verschiedene Strategien zur Konfliktauflösung:
   - Die erste anwendbare Regel in der Wissensbasis auswählen
   - Eine zufällige Regel auswählen
   - Eine *spezifischere* Regel auswählen, d. h. diejenige, deren linke Seite die meisten Bedingungen erfüllt (LHS)
4. Die ausgewählte Regel anwenden und neues Wissen in den Problemzustand einfügen
5. Mit Schritt 1 fortfahren.

In manchen Fällen möchten wir jedoch mit noch leerem Wissen über das Problem beginnen und Fragen stellen, die uns zur Schlussfolgerung führen. Bei einer medizinischen Diagnose führen wir zum Beispiel normalerweise nicht alle medizinischen Untersuchungen im Voraus durch, bevor wir mit der Diagnose des Patienten beginnen. Stattdessen möchten wir Untersuchungen dann durchführen, wenn eine Entscheidung getroffen werden muss.

Dieser Prozess lässt sich mithilfe der **Rückwärtsinferenz**. modellieren. Sie wird durch das **Ziel** gesteuert – den Attributwert, den wir ermitteln möchten:

1. Alle Regeln auswählen, die uns den Wert eines Ziels liefern können (d. h. mit dem Ziel auf der RHS („rechten Seite“)) – eine Konfliktmenge bilden
1. Gibt es keine Regeln für dieses Attribut oder besagt eine Regel, dass wir den Wert beim Benutzer erfragen sollen, fragen wir ihn ab. Andernfalls:
1. Mithilfe der Konfliktauflösungsstrategie eine Regel auswählen, die wir als *Hypothese* verwenden – wir versuchen, sie zu beweisen
1. Den Vorgang rekursiv für alle Attribute auf der LHS der Regel wiederholen und versuchen, sie als Ziele zu beweisen
1. Scheitert der Prozess an irgendeiner Stelle, eine andere Regel aus Schritt 3 verwenden.

> ✅ In welchen Situationen ist die Vorwärtsinferenz geeigneter? Und wie sieht es mit der Rückwärtsinferenz aus?

### Implementierung von Expertensystemen

Expertensysteme lassen sich mit verschiedenen Werkzeugen implementieren:

* Sie direkt in einer höheren Programmiersprache programmieren. Das ist nicht die beste Idee, denn der Hauptvorteil eines wissensbasierten Systems besteht darin, dass Wissen und Inferenz voneinander getrennt sind. Außerdem sollte ein Experte für den Problembereich idealerweise Regeln formulieren können, ohne die Details des Inferenzprozesses zu verstehen.
* Mit einer **Expertensystem-Shell**, arbeiten, also einem System, das speziell dafür entwickelt wurde, mithilfe einer Wissensrepräsentationssprache mit Wissen befüllt zu werden.

## ✍️ Übung: Tier-Inferenz

Siehe [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) für ein Beispiel zur Implementierung eines Expertensystems mit Vorwärts- und Rückwärtsinferenz.

> **Hinweis**: Dieses Beispiel ist recht einfach und vermittelt nur eine Vorstellung davon, wie ein Expertensystem aussieht. Sobald man mit der Entwicklung eines solchen Systems beginnt, wird man erst ab einer bestimmten Anzahl von Regeln, etwa 200 oder mehr, ein gewisses *intelligentes* Verhalten feststellen. Irgendwann werden die Regeln zu komplex, um sie alle im Kopf zu behalten. Dann fragt man sich vielleicht, warum ein System bestimmte Entscheidungen trifft. Ein wichtiges Merkmal wissensbasierter Systeme ist jedoch, dass man immer *erklären* kann, wie genau eine Entscheidung zustande gekommen ist.

## Ontologien und das Semantic Web

Ende des 20. Jahrhunderts gab es eine Initiative, Wissensrepräsentation zur Annotation von Internetressourcen einzusetzen, damit sich Ressourcen finden ließen, die sehr spezifischen Suchanfragen entsprechen. Diese Initiative wurde **Semantic Web**, genannt und stützte sich auf mehrere Konzepte:

- Eine spezielle Wissensrepräsentation auf Grundlage von **[Beschreibungslogiken](https://en.wikipedia.org/wiki/Description_logic)** (DL). Sie ähnelt der Frame-Wissensrepräsentation, da sie eine Hierarchie von Objekten mit Eigenschaften aufbaut. Sie verfügt jedoch über eine formale logische Semantik und Inferenz. Es gibt eine ganze Familie von DLs, die zwischen Ausdrucksstärke und algorithmischer Komplexität der Inferenz abwägen.
- Verteilte Wissensrepräsentation, bei der alle Konzepte durch eine globale Kennung namens IRI dargestellt werden. Dadurch lassen sich Wissenshierarchien erstellen, die sich über das Internet erstrecken.
- Eine Familie von Standards zur Wissensbeschreibung: RDF (Resource Description Framework), RDFS (RDF Schema), und OWL (Web Ontology Language). RDF kann in mehreren Textformaten geschrieben werden, etwa Turtle und RDF/XML, und ist daher nicht auf XML beschränkt.

Ein Kernkonzept des Semantic Web ist das Konzept einer **Ontologie**. Dabei handelt es sich um eine explizite Spezifikation eines Problembereichs mithilfe einer formalen Wissensrepräsentation. Die einfachste Ontologie kann lediglich eine Hierarchie von Objekten in einem Problembereich sein, komplexere Ontologien umfassen jedoch Regeln, die für Schlussfolgerungen verwendet werden können.

RDF speichert jede Tatsache als **Tripel**: Subjekt, Prädikat, Objekt. Subjekte und Prädikate werden üblicherweise durch IRIs identifiziert, die wie Webadressen aussehen. Das Objekt kann eine IRI oder ein einfacher Wert sein, etwa ein Datum. Zum Beispiel geben diese veranschaulichenden Tripel ein Erstellungsdatum und einen Urheber an:

<img src="../../../../translated_images/de/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ Das `example.com` Der Bezeichner für das Erstellungsdatum ist illustrativ und kein standardisierter Begriff. Der Bezeichner für den Urheber stammt aus dem Dublin-Core-Vokabular.

RDF-Tripel ähneln den zuvor in dieser Lektion behandelten Objekt-Attribut-Wert-Tripeln, verwenden jedoch andere Bezeichnungen. Das RDF-Subjekt übernimmt die Rolle des zuvor erwähnten Objekts, das Prädikat die des Attributs und das RDF-Objekt die des Werts.

In komplexeren Fällen können wir, wenn wir eine Liste von Urhebern definieren möchten, einige in RDF definierte Datenstrukturen verwenden.

<img src="../../../../translated_images/de/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Diagramme oben von [Dmitry Soshnikov](http://soshnikov.com)

Der Fortschritt beim Aufbau des Semantic Web wurde durch den Erfolg von Suchmaschinen und Techniken zur Verarbeitung natürlicher Sprache etwas gebremst, die es ermöglichen, strukturierte Daten aus Texten zu extrahieren. In einigen Bereichen werden jedoch weiterhin erhebliche Anstrengungen unternommen, um Ontologien und Wissensdatenbanken zu pflegen. Einige erwähnenswerte Projekte:

* [WikiData](https://wikidata.org/) ist eine Sammlung maschinenlesbarer Wissensdatenbanken, die mit Wikipedia verknüpft sind. Die meisten Daten werden aus Wikipedia extrahiert *Infoboxen*, Abschnitte mit strukturierten Inhalten auf Wikipedia-Seiten. Du kannst [abfragen](https://query.wikidata.org/) Wikidata mit SPARQL, einer speziellen Abfragesprache für das Semantic Web. Hier ist eine Beispielabfrage, die die beliebtesten Augenfarben bei Menschen anzeigt:

```sparql
#defaultView:BubbleChart
SELECT ?eyeColorLabel (COUNT(?human) AS ?count)
WHERE
{
  ?human wdt:P31 wd:Q5.       # human instance-of homo sapiens
  ?human wdt:P1340 ?eyeColor. # human eye-color ?eyeColor
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?eyeColorLabel
```

* [DBpedia](https://www.dbpedia.org/) ist ein weiteres Projekt, das WikiData ähnelt.

> ✅ Wenn du mit dem Erstellen eigener Ontologien oder dem Öffnen vorhandener experimentieren möchtest, gibt es einen großartigen visuellen Ontologieeditor namens [Protégé](https://protege.stanford.edu/). Lade ihn herunter oder verwende ihn online.

<img src="../../../../translated_images/de/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Web-Protégé-Editor mit geöffneter Romanow-Familienontologie. Screenshot von Dmitry Soshnikov*

## ✍️ Übung: Eine Familienontologie


Sieh dir das [Familienontologie-Notebook](FamilyOntology.ipynb) an. Es zeigt beispielhaft, wie sich Semantic-Web-Techniken zur Untersuchung von Familienbeziehungen einsetzen lassen. Wir nehmen einen Stammbaum, der im gängigen GEDCOM-Format dargestellt ist, sowie eine Ontologie für Familienbeziehungen und erstellen einen Graphen aller Familienbeziehungen für eine bestimmte Gruppe von Personen.

## Microsoft Concept Graph

In den meisten Fällen werden Ontologien sorgfältig von Hand erstellt. Es ist jedoch auch möglich, Ontologien aus unstrukturierten Daten zu **gewinnen** , zum Beispiel aus natürlichsprachlichen Texten.

Ein solcher Versuch wurde von Microsoft Research unternommen und führte zum [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (dem Probase-Forschungsprojekt).

Es handelt sich um eine große Sammlung von Entitäten, die mithilfe einer `is-a` Vererbungsbeziehung gruppiert werden. Damit lassen sich Fragen wie „Was ist Microsoft?“ beantworten – etwa mit der Antwort „ein Unternehmen mit einer Wahrscheinlichkeit von 0,87 und eine Marke mit einer Wahrscheinlichkeit von 0,75“.

Das ursprüngliche Projekt veröffentlichte außerdem eine herunterladbare Textdatei mit Entitätspaaren. Die folgende Übung verwendet ConceptNet statt der ursprünglichen Microsoft-Concept-Graph-API.

## ✍️ Übung: Ein Concept Graph

Probiere das [Concept-Graph-Notebook](MSConceptGraph.ipynb) aus, um zu untersuchen, wie ConceptNet-Beziehungen dabei helfen können, Nachrichtenartikel mehreren Kategorien zuzuordnen.

## Fazit

Heutzutage wird KI oft als Synonym für *maschinelles Lernen* oder *Neuronale Netze*. angesehen. Ein Mensch zeigt jedoch auch explizites Schlussfolgern, das derzeit von neuronalen Netzen nicht bewältigt wird. In realen Projekten wird explizites Schlussfolgern weiterhin für Aufgaben eingesetzt, die Erklärungen erfordern oder bei denen sich das Verhalten des Systems kontrolliert verändern lassen muss.

## 🚀 Herausforderung

Im Family-Ontology-Notebook zu dieser Lektion kannst du mit weiteren Familienbeziehungen experimentieren. Versuche, neue Verbindungen zwischen Personen im Stammbaum zu entdecken.

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Wiederholung & Selbststudium

Recherchiere im Internet, um Bereiche zu entdecken, in denen Menschen versucht haben, Wissen zu quantifizieren und zu kodifizieren. Sieh dir die Bloom'sche Taxonomie an und gehe in der Geschichte zurück, um zu erfahren, wie Menschen versucht haben, ihre Welt zu verstehen. Befasse dich mit Linnaeus' Arbeit zur Erstellung einer Taxonomie von Organismen und beobachte, wie Dmitri Mendelejew eine Möglichkeit entwickelte, chemische Elemente zu beschreiben und zu gruppieren. Welche anderen interessanten Beispiele findest du?

**Aufgabe**: [Erstelle eine Ontologie](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->