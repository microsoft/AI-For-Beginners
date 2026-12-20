# Multiagentensysteme

Eine der möglichen Arten, Intelligenz zu erreichen, ist der sogenannte **emergente** (oder **synergetische**) Ansatz, der auf der Tatsache beruht, dass das gemeinsame Verhalten vieler relativ einfacher Agenten zu einem insgesamt komplexeren (oder intelligenten) Verhalten des Systems als Ganzes führen kann. Theoretisch basiert dies auf den Prinzipien der [kollektiven Intelligenz](https://en.wikipedia.org/wiki/Collective_intelligence), [des Emergentismus](https://en.wikipedia.org/wiki/Emergentism) und [der evolutionären Kybernetik](https://en.wikipedia.org/wiki/Global_brain), denen zufolge Systeme höherer Ebenen einen Mehrwert gewinnen, wenn sie richtig aus Systemen niedrigerer Ebenen zusammengesetzt werden (sogenanntes *Prinzip des metasystemischen Übergangs*).

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Die Richtung der **Multiagentensysteme** hat sich in den 1990er-Jahren als Reaktion auf das Wachstum des Internets und verteilter Systeme in der KI herausgebildet. Eines der klassischen KI-Lehrbücher, [Artificial Intelligence: A Modern Approach](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), betrachtet die klassische KI aus der Perspektive von Multiagentensystemen.

Im Mittelpunkt des Multiagentenansatzes steht der Begriff des **Agenten** – einer Entität, die in einer bestimmten **Umgebung**, lebt, die sie wahrnehmen und beeinflussen kann. Dies ist eine sehr weit gefasste Definition, und es gibt viele verschiedene Arten und Klassifizierungen von Agenten:

* Nach ihrer Fähigkeit zum Schlussfolgern:
   - **Reaktive** Agenten zeigen in der Regel ein einfaches Anfrage-Antwort-Verhalten
   - **Deliberative** Agenten verwenden eine Art logisches Schlussfolgern und/oder verfügen über Planungsfähigkeiten
* Nach dem Ort, an dem der Agent seinen Code ausführt:
   - **Statische** Agenten arbeiten auf einem dedizierten Netzwerkknoten
   - **Mobile** Agenten können ihren Code zwischen Netzwerkknoten verschieben
* Nach ihrem Verhalten:
   - **Passive Agenten** haben keine spezifischen Ziele. Solche Agenten können auf äußere Reize reagieren, leiten aber selbst keine Handlungen ein. 
   - **Aktive Agenten** verfolgen eigene Ziele
   - **Kognitive Agenten** beinhalten komplexe Planung und Schlussfolgerungen

Multiagentensysteme werden heute in einer Reihe von Anwendungsbereichen eingesetzt:

* In Spielen verwenden viele Nicht-Spieler-Charaktere eine Art KI und können als intelligente Agenten betrachtet werden
* In der Videoproduktion wird das Rendern komplexer 3D-Szenen mit Menschenmengen typischerweise mithilfe von Multiagentensimulationen durchgeführt
* Bei der Systemmodellierung wird der Multiagentenansatz verwendet, um das Verhalten eines komplexen Modells zu simulieren. Beispielsweise wurde der Multiagentenansatz erfolgreich eingesetzt, um die weltweite Ausbreitung von COVID-19 vorherzusagen. Ein ähnlicher Ansatz kann verwendet werden, um den Stadtverkehr zu modellieren und zu untersuchen, wie er auf Änderungen der Verkehrsregeln reagiert.
* In komplexen Automatisierungssystemen kann jedes Gerät als unabhängiger Agent agieren. Dadurch wird das Gesamtsystem weniger monolithisch und robuster.

Wir werden uns nicht ausführlich mit Multiagentensystemen beschäftigen, sondern betrachten ein Beispiel für **Multiagentenmodellierung**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) ist eine Umgebung zur Multiagentenmodellierung, die auf einer modifizierten Version der [Logo-](https://en.wikipedia.org/wiki/Logo_(programming_language)) Programmiersprache basiert. Diese Sprache wurde entwickelt, um Kindern Programmierkonzepte beizubringen, und ermöglicht es, einen Agenten namens **Schildkröte**, zu steuern, der sich bewegen und dabei eine Spur hinterlassen kann. So lassen sich komplexe geometrische Figuren erstellen – eine sehr anschauliche Möglichkeit, das Verhalten eines Agenten zu verstehen.

In NetLogo können wir mithilfe des `create-turtles` Befehls viele Schildkröten erstellen. Anschließend können wir alle Schildkröten anweisen, bestimmte Aktionen auszuführen (im folgenden Beispiel bewegt sich jede Schildkröte 10 Schritte vorwärts):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Natürlich ist es nicht interessant, wenn alle Schildkröten dasselbe tun. Daher können wir `ask` Gruppen von Schildkröten erstellen, z. B. solche, die sich in der Nähe eines bestimmten Punkts befinden. Wir können auch Schildkröten verschiedener *Rassen* mithilfe des `breed [cats cat]` Befehls erstellen. Hier ist `cat` der Name einer Rasse. Wir müssen sowohl die Singular- als auch die Pluralform angeben, da verschiedene Befehle aus Gründen der Klarheit unterschiedliche Formen verwenden.

> ✅ Wir werden nicht die NetLogo-Sprache selbst lernen – bei Interesse findest du in der hervorragenden Ressource [Interaktives NetLogo-Wörterbuch für Einsteiger](https://ccl.northwestern.edu/netlogo/bind/) weitere Informationen.

Du kannst NetLogo [herunterladen](https://ccl.northwestern.edu/netlogo/download.shtml) und installieren, um es auszuprobieren.

### Modellbibliothek

Eine tolle Sache an NetLogo ist, dass es eine Bibliothek mit fertigen Modellen enthält, die du ausprobieren kannst. Gehe zu **Datei &rightarrow; Modellbibliothek**, und du kannst aus vielen Modellkategorien wählen.

<img alt="NetLogo Models Library" src="../../../../../translated_images/de/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Ein Screenshot der Modellbibliothek von Dmitry Soshnikov

Du kannst eines der Modelle öffnen, zum Beispiel **Biologie &rightarrow; Schwarmbildung**.

### Grundprinzipien

Nach dem Öffnen des Modells gelangst du zum NetLogo-Hauptbildschirm. Hier ist ein Beispielmodell, das die Population von Wölfen und Schafen bei begrenzten Ressourcen beschreibt (Gras).

![NetLogo-Hauptbildschirm](../../../../../translated_images/de/NetLogo-Main.32653711ec1a01b3.webp)

> Screenshot von Dmitry Soshnikov

Auf diesem Bildschirm siehst du:

* Den Bereich **Benutzeroberfläche** mit folgenden Elementen:
  - Das Hauptfeld, in dem alle Agenten leben
  - Verschiedene Steuerelemente: Schaltflächen, Schieberegler usw.
  - Diagramme, mit denen du Simulationsparameter darstellen kannst
* Den Reiter **Code** mit dem Editor, in dem du NetLogo-Programme eingeben kannst

In den meisten Fällen enthält die Benutzeroberfläche eine Schaltfläche **Setup** , die den Simulationszustand initialisiert, und eine Schaltfläche **Go** , die die Ausführung startet. Diese werden durch entsprechende Handler im Code verarbeitet, die folgendermaßen aussehen:

```netlogo
to go
...
end
```

Die NetLogo-Welt besteht aus den folgenden Objekten:

* **Agenten** (Schildkröten) , die sich über das Feld bewegen und Aktionen ausführen können. Du steuerst Agenten mithilfe der `ask turtles [...]` Syntax; der Code in den Klammern wird von allen Agenten im *Schildkrötenmodus*.
* **Flecken** sind quadratische Bereiche des Felds, in denen Agenten leben. Du kannst auf alle Agenten auf demselben Fleck verweisen oder die Farben der Flecken und einige weitere Eigenschaften ändern. Du kannst außerdem `ask patches` verwenden, um etwas auszuführen.
* **Beobachter** ist ein einzigartiger Agent, der die Welt steuert. Alle Schaltflächen-Handler werden im *Beobachtermodus*.

> **Hinweis:** In NetLogo `ask` erteilt (beispielsweise allen Schildkröten) nacheinander und in zufälliger Reihenfolge Befehle, nicht allen gleichzeitig. Die Reihenfolge kann die Ergebnisse beeinflussen (siehe den [NetLogo-Programmierleitfaden](https://docs.netlogo.org/programming.html#ask)). Trotzdem genügt es, ein wenig Code für einzelne Agenten zu schreiben, um ein komplexes Verhalten der Gesamtsimulation zu erzeugen.

### Schwarmbildung

Betrachten wir als Beispiel für Multiagentenverhalten die **[Schwarmbildung](https://en.wikipedia.org/wiki/Flocking_(behavior))**. Schwarmbildung ist ein komplexes Muster, das dem Flug von Vogelschwärmen sehr ähnlich ist. Wenn man ihnen beim Fliegen zusieht, könnte man meinen, sie folgten einem kollektiven Algorithmus oder besäßen eine Form von *kollektiver Intelligenz*. Dieses komplexe Verhalten entsteht jedoch, wenn jeder einzelne Agent (in diesem Fall ein *Vogel*) nur einige andere Agenten in kurzer Entfernung beobachtet und drei einfache Regeln befolgt:

* **Ausrichtung** – er steuert auf die durchschnittliche Flugrichtung der benachbarten Agenten zu
* **Zusammenhalt** – er versucht, auf die durchschnittliche Position der Nachbarn zuzusteuern (*Fernanziehung*)
* **Abstandhalten** – wenn andere Vögel zu nahe kommen, versucht er, sich von ihnen zu entfernen (*Nahbereichsabstoßung*)

Du kannst das Schwarmbeispiel ausführen und das Verhalten beobachten. Du kannst auch Parameter anpassen, etwa den *Grad der Abstandhaltung*, oder die *Sichtweite*, , die festlegt, wie weit jeder Vogel sehen kann. Beachte, dass alle Vögel blind werden und die Schwarmbildung aufhört, wenn du die Sichtweite auf 0 verringerst. Wenn du den Abstand auf 0 verringerst, sammeln sich alle Vögel in einer geraden Linie.

> ✅ Wechsle zum Reiter **Code** und sieh nach, wo die drei Regeln der Schwarmbildung – (Ausrichtung, Zusammenhalt und Abstandhalten –) im Code implementiert sind. Beachte, dass wir nur auf diejenigen Agenten verweisen, die sich im Sichtfeld befinden.

### Weitere Modelle zum Ausprobieren

Es gibt noch einige interessante Modelle, mit denen du experimentieren kannst:

* **Kunst &rightarrow; Feuerwerk** zeigt, wie ein Feuerwerk als kollektives Verhalten einzelner Feuerwerksströme betrachtet werden kann
* **Sozialwissenschaften &rightarrow; Verkehr – Grundlagen** und **Sozialwissenschaften &rightarrow; Verkehr im Raster** zeigen ein Verkehrsmodell für eine Stadt auf einem ein- oder zweidimensionalen Raster, mit oder ohne Ampeln. Jedes Auto in der Simulation befolgt die folgenden Regeln:
   - Wenn der Weg vor ihm frei ist, beschleunigt es (bis zu einer bestimmten Höchstgeschwindigkeit)
   - Wenn es ein Hindernis vor sich sieht, bremst es (und du kannst einstellen, wie weit ein Fahrer sehen kann)
* **Sozialwissenschaften &rightarrow; Party** zeigt, wie sich Menschen während einer Cocktailparty zu Gruppen zusammenfinden. Du kannst die Parameterkombination ermitteln, die zu einem möglichst schnellen Anstieg der Zufriedenheit in der Gruppe führt.

Wie diese Beispiele zeigen, können Multiagentensimulationen sehr nützlich sein, um das Verhalten eines komplexen Systems zu verstehen, das aus Individuen besteht, die derselben oder einer ähnlichen Logik folgen. Sie können auch zur Steuerung virtueller Agenten verwendet werden, etwa [NPCs](https://en.wikipedia.org/wiki/NPC) in Computerspielen oder Agenten in animierten 3D-Welten.

## Deliberative Agenten

Die oben beschriebenen Agenten sind sehr einfach und reagieren mithilfe einer Art Algorithmus auf Veränderungen in der Umgebung. Daher sind sie **reaktive Agenten**. Manchmal können Agenten jedoch Schlussfolgerungen ziehen und ihre Handlungen planen. In diesem Fall werden sie als **deliberativ**.

Ein hypothetisches Beispiel ist ein persönlicher Agent, der gebeten wird, eine Reise zu planen. Er könnte andere Agenten kontaktieren, die er verwenden darf, etwa Agenten von Fluggesellschaften und Hotels, um verfügbare Flüge und Hotelpreise zu ermitteln und einen guten Preis auszuhandeln. Bevor er etwas bucht oder bezahlt, sollte er seinem Besitzer den Plan zeigen und dessen ausdrückliche Zustimmung abwarten. Seine Zugriffsrechte und Aktionen sollten auf das für die Aufgabe Erforderliche beschränkt sein.

Dazu müssen Agenten **kommunizieren**. Für eine erfolgreiche Kommunikation benötigen sie:

* Einige **standardisierte Sprachen zum Austausch von Wissen**, wie zum Beispiel [Knowledge Interchange Format](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) und [Knowledge Query and Manipulation Language](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Diese Sprachen basieren auf der [Sprechakttheorie](https://en.wikipedia.org/wiki/Speech_act).
* Diese Sprachen sollten außerdem einige **Verhandlungsprotokolle**, auf der Grundlage verschiedener **Auktionstypen**.
* Eine **gemeinsame Ontologie** , damit sie dieselben Konzepte verwenden und deren Semantik kennen
* Eine Möglichkeit, **herauszufinden,** was verschiedene Agenten leisten können, ebenfalls auf der Grundlage einer Ontologie

Deliberative Agenten sind deutlich komplexer als reaktive Agenten, da sie nicht nur auf Veränderungen in der Umgebung reagieren, sondern auch selbst *Handlungen* einleiten können. Eine der vorgeschlagenen Architekturen für deliberative Agenten ist der sogenannte Belief-Desire-Intention- (BDI-) Agent:

* **Überzeugungen** bilden eine Wissensmenge über die Umgebung eines Agenten. Sie kann als Wissensbasis oder als Regelsatz strukturiert sein, den ein Agent auf eine bestimmte Situation in der Umgebung anwenden kann.
* **Wünsche** legen fest, was ein Agent tun möchte, also seine Ziele. Das Ziel des oben erwähnten persönlichen Assistenten ist beispielsweise, eine Reise zu planen, die sein Besitzer genehmigt, während das Ziel eines Hotelagenten darin besteht, den Gewinn zu maximieren.
* **Absichten** sind konkrete Handlungen, mit denen ein Agent seine Ziele zu erreichen plant. Handlungen verändern typischerweise die Umgebung und führen zur Kommunikation mit anderen Agenten.

Es gibt einige Plattformen zum Aufbau von Multiagentensystemen, zum Beispiel [JADE](https://jade.tilab.com/). [Dieser Artikel](https://arxiv.org/pdf/2007.08961) bietet einen Überblick über Multiagentenplattformen sowie einen kurzen Abriss der Geschichte von Multiagentensystemen und ihrer verschiedenen Anwendungsszenarien.

## Fazit

Multiagentensysteme können sehr unterschiedliche Formen annehmen und in vielen verschiedenen Anwendungsbereichen eingesetzt werden. 
Sie konzentrieren sich in der Regel auf das einfachere Verhalten einzelner Agenten und erzielen durch den **synergetischen Effekt**.

## 🚀 Herausforderung

Übertrage diese Lektion in die reale Welt und versuche, ein Multiagentensystem zu konzipieren, das ein Problem lösen kann. Was müsste ein Multiagentensystem zum Beispiel tun, um eine Schulbusroute zu optimieren? Wie könnte es in einer Bäckerei eingesetzt werden?

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Wiederholung und Selbststudium

Informiere dich über den Einsatz dieser Art von System in der Industrie. Wähle einen Bereich wie die Fertigung oder die Videospielindustrie und finde heraus, wie Multiagentensysteme zur Lösung spezifischer Probleme eingesetzt werden können.

## [NetLogo-Aufgabe](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->