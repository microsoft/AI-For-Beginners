# Deep Reinforcement Learning

Bestärkendes Lernen (RL) gilt neben überwachtem und unüberwachtem Lernen als eines der grundlegenden Paradigmen des maschinellen Lernens. Während wir beim überwachten Lernen auf einen Datensatz mit bekannten Ergebnissen zurückgreifen, basiert RL auf **Lernen durch Ausprobieren**. Wenn wir zum Beispiel zum ersten Mal ein Computerspiel sehen, fangen wir an zu spielen, auch ohne die Regeln zu kennen. Schon bald können wir unsere Fähigkeiten allein dadurch verbessern, dass wir spielen und unser Verhalten anpassen.

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Für RL benötigen wir:

* Eine **Umgebung** oder einen **Simulator** der die Spielregeln festlegt. Wir sollten Experimente im Simulator ausführen und die Ergebnisse beobachten können.
* Eine **Belohnungsfunktion**, die angibt, wie erfolgreich unser Experiment war. Beim Lernen eines Computerspiels wäre unsere Endpunktzahl die Belohnung.

Ein Agent nutzt Belohnungen, um sein Verhalten über viele Episoden hinweg anzupassen, auch wenn sich nicht jede einzelne Episode verbessern muss. Manche Umgebungen geben nach jeder Aktion Rückmeldung, andere liefern nur spärliche oder verzögerte Belohnungen. Eine einzelne Belohnung zeigt nicht immer, wie stark eine frühere Aktion zum Endergebnis beigetragen hat.

Beim RL führen wir typischerweise viele Experimente durch. Bei jedem Experiment müssen wir zwischen dem Befolgen der bisher erlernten optimalen Strategie (**Ausnutzung**) und dem Erkunden neuer möglicher Zustände (**Erkundung**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) ist der gepflegte Nachfolger von OpenAI Gym. Es bietet eine einheitliche Schnittstelle zu Umgebungen wie CartPole und Mountain Car; für manche Umgebungen sind zusätzliche Pakete erforderlich. Siehe den [Leitfaden zur grundlegenden Verwendung](https://gymnasium.farama.org/introduction/basic_usage/) für die Einrichtung.

> Die folgenden CartPole-Notebooks verwenden Gymnasium. Eines verwendet TensorFlow und zwei verwenden PyTorch. Für die optionale Visualisierung werden `classic-control` Zusatzpaket (`pip install "gymnasium[classic-control]"`) und ein Display benötigt. Die Trainingsergebnisse variieren von Durchlauf zu Durchlauf, und ein Agent muss möglicherweise länger trainieren, bevor er die Stange im Gleichgewicht hält.

## CartPole im Gleichgewicht halten

Wahrscheinlich habt ihr alle schon moderne Gleichgewichtsgeräte wie den *Segway* oder *Gyroscooter*. gesehen. Sie halten automatisch das Gleichgewicht, indem sie ihre Räder als Reaktion auf ein Signal eines Beschleunigungsmessers oder Gyroskops anpassen. In diesem Abschnitt lernen wir, ein ähnliches Problem zu lösen: eine Stange im Gleichgewicht zu halten. Das ähnelt der Situation, in der ein Zirkusartist eine Stange auf seiner Hand balanciert – hier erfolgt das Balancieren der Stange jedoch nur in einer Dimension.

Eine vereinfachte Version des Balancierens ist als **CartPole** Problem bekannt. In der CartPole-Umgebung haben wir einen horizontalen Schlitten, der sich nach links oder rechts bewegen kann. Ziel ist es, eine senkrechte Stange auf dem Schlitten im Gleichgewicht zu halten, während er sich bewegt.

<img alt="a cartpole" src="../../../../../translated_images/de/cartpole.f52a67f27e058170.webp" width="200"/>

Um diese Umgebung zu erstellen und zu verwenden, benötigen wir einige Zeilen Python-Code:

```python
import gymnasium as gym
env = gym.make("CartPole-v1")

# The seeds make this random run repeatable.
observation, info = env.reset(seed=42)
env.action_space.seed(42)
done = False
total_reward = 0
while not done:
    action = env.action_space.sample()
    observation, reward, terminated, truncated, info = env.step(action)
    total_reward += reward
    done = terminated or truncated

print(f"Total reward: {total_reward}")
env.close()
```

Auf jede Umgebung kann genau auf dieselbe Weise zugegriffen werden:
* `env.reset()` startet eine Episode. Es gibt die erste Beobachtung und ein `info` Dictionary mit zusätzlichen Informationen zurück.
* `env.step(action)` führt eine Aktion aus und gibt fünf Werte zurück: die nächste Beobachtung, die Belohnung, `terminated`, `truncated` sowie `info`.
  * `terminated` gibt an, ob `True` die Aufgabe einen Endzustand erreicht hat. Bei CartPole geschieht das, wenn die Stange zu weit kippt oder sich der Schlitten zu weit von der Mitte entfernt.
  * `truncated` gibt an, ob `True` eine äußere Grenze, etwa eine maximale Anzahl von Schritten, die Episode beendet.
  * Beides beendet die Episode. Daher wiederholen wir die Schleife, bis `terminated or truncated`.

Warum gibt es zwei Flags? Nach Ablauf eines Zeitlimits hätte die Stange weiter im Gleichgewicht bleiben können. Ein Lernalgorithmus kann daher seine eigene Schätzung der noch zu erwartenden Belohnung verwenden. Das Lernen anhand der eigenen Schätzung der zukünftigen Belohnung, anstatt auf die tatsächlichen Belohnungen zu warten, nennt man **Bootstrapping**. Nach einem Sturz kann nichts mehr verdient werden, daher gibt es nichts zu schätzen. In den Actor-Critic-Notebooks begegnet euch diese Idee wieder.

Dieses Beispiel läuft ohne Display und verwendet eine zufällige Strategie, trainiert also keinen Agenten. Für ein visuelles Fenster erstellt eine separate Umgebung mit `render_mode="human"`; für die Darstellung ist ein kompatibles Display samt den Abhängigkeiten von classic-control erforderlich.

> Viele ältere Tutorials wurden für frühere Versionen des `gym` Pakets geschrieben, in denen `step()` vier Werte zurückgibt. Wenn ihr `ValueError: too many values to unpack (expected 4)`seht, erwartet der Code vier Werte; Gymnasium gibt wie oben gezeigt fünf zurück.

Im obigen Beispiel führen wir bei jedem Schritt eine zufällige Aktion aus. Deshalb ist die Lebensdauer des Experiments sehr kurz:

![CartPole ohne Gleichgewicht](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Ziel eines RL-Algorithmus ist es, ein Modell zu trainieren – die sogenannte **Strategie** &pi; –, das als Reaktion auf einen gegebenen Zustand eine Aktion zurückgibt. Wir können die Strategie auch als probabilistisch betrachten: Für jeden Zustand *s* und jede Aktion *a* gibt sie die Wahrscheinlichkeit &pi;(*a*|*s*) zurück, *a* im Zustand *s*.

## Policy-Gradient-Algorithmus

Am naheliegendsten lässt sich eine Strategie durch ein neuronales Netz modellieren, das Zustände als Eingabe erhält und die entsprechenden Aktionen zurückgibt (oder vielmehr die Wahrscheinlichkeiten aller Aktionen). In gewisser Hinsicht wäre das einer gewöhnlichen Klassifikationsaufgabe ähnlich, mit einem wichtigen Unterschied: Wir wissen nicht im Voraus, welche Aktionen wir bei den einzelnen Schritten ausführen sollten.

Die Idee besteht darin, diese Wahrscheinlichkeiten zu schätzen. Für jeden Schritt berechnen wir eine **abgezinste Rendite**: die Belohnung in diesem Schritt plus zukünftige Belohnungen, gewichtet mit aufeinanderfolgenden Potenzen von &gamma; (zum Beispiel 0,99). Belohnungen, die weiter in der Zukunft liegen, haben aus der Perspektive dieses Schritts also ein geringeres Gewicht. Durch die Aktualisierung der Strategie steigt die Wahrscheinlichkeit von Aktionen, die mit höheren Renditen verbunden sind.

> Im [Beispiel-Notebook](CartPole-RL-TF.ipynb).

## Actor-Critic-Algorithmus

Eine verbesserte Version des Policy-Gradient-Ansatzes heißt **Actor-Critic**. Die Grundidee dabei ist, das neuronale Netz so zu trainieren, dass es zwei Dinge zurückgibt:

* Die Strategie, die bestimmt, welche Aktion ausgeführt werden soll. Dieser Teil heißt **Actor**
* Die Schätzung der Gesamtbelohnung, die wir in diesem Zustand erwarten können – dieser Teil heißt **Critic**.

Anders als die gegensätzlichen Rollen in einem [GAN](../../4-ComputerVision/10-GANs/README.md)arbeiten Actor und Critic zusammen: Der Critic schätzt die erwartete Rendite und hilft beim Trainieren des Actors. Sie können einige Netzwerkschichten gemeinsam nutzen.

Da wir sowohl die tatsächlichen kumulierten Belohnungen als auch die vom Critic während des Experiments zurückgegebenen Ergebnisse kennen, lässt sich relativ einfach eine Verlustfunktion erstellen, die den Unterschied zwischen ihnen minimiert. So erhalten wir den **Critic-Verlust**. Den **Actor-Verlust** können wir mit demselben Ansatz wie beim Policy-Gradient-Algorithmus berechnen.

Nach der Ausführung eines dieser Algorithmen können wir erwarten, dass sich unser CartPole etwa so verhält:

![ein CartPole im Gleichgewicht](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## Wertbasiertes RL: Deep-Q-Netzwerke (DQN)

Policy-Gradient-Verfahren, einschließlich Actor-Critic, lernen die **Strategie** direkt. Eine andere Familie von RL-Algorithmen lernt, wie **wertvoll** jede Aktion ist, und leitet daraus die Strategie ab.

Das zentrale Element ist die **Q-Funktion** (Q steht für *Qualität*). *Q*(*s*, *a*) ist die gesamte abgezinste Belohnung, die wir voraussichtlich erhalten, wenn wir die Aktion *a* im Zustand *s*, ausführen und anschließend so gut wie möglich weiterspielen. Wenn wir *Q*, kennen würden, wäre die Strategie ganz einfach: In jedem Zustand wählen wir die Aktion mit dem höchsten Wert aus:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ Im Abschnitt zu Actor-Critic hat der *Critic* den Wert eines **Zustands** *V*(*s*)geschätzt. Die Q-Funktion ist ähnlich, schätzt aber den Wert eines **Zustands-Aktions-Paars**, wodurch wir zwischen Aktionen wählen können, ohne einen separaten Actor zu benötigen.

### Die Bellman-Gleichung

Die Q-Funktion hat eine nützliche rekursive Eigenschaft. Der Wert der Aktion *a* im Zustand *s* entspricht der Belohnung *r* die wir sofort erhalten, plus dem abgezinsten Wert der besten Aktion im nächsten Zustand *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Hier &gamma; ist derselbe Abzinsungsfaktor wie bei den Policy-Gradienten. Klassisches **Q-Learning** speichert *Q* in einer Tabelle (eine Zeile pro Zustand, eine Spalte pro Aktion) und nähert jeden Eintrag wiederholt der rechten Seite dieser Gleichung an. Die Lernrate &alpha; bestimmt die Größe jeder Aktualisierung:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Eine Tabelle funktioniert nur bei wenigen Zuständen. Bei CartPole besteht der Zustand aus vier kontinuierlichen Zahlen, daher gibt es unendlich viele Zustände. Die Idee des **Deep-Q-Netzwerks (DQN)** besteht darin, die Tabelle durch ein neuronales Netz zu ersetzen, das einen Zustand entgegennimmt und für jede Aktion einen Q-Wert zurückgibt (bei CartPole zwei Werte: „nach links schieben“ und „nach rechts schieben“). Wir trainieren es wie ein Regressionsmodell, dessen Zielwert aus der Bellman-Gleichung stammt:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Das Notebook verwendet **Huber-Verlust** (`smooth_l1_loss` mit dem Standardgrenzwert von 1): Bei kleinen Fehlern ist er quadratisch und bei großen linear. Dadurch haben gelegentlich auftretende große Fehler weniger Einfluss als bei einem Fehlerquadrat. Nur `terminated` schneidet zukünftige Belohnungen ab. Eine Zeitlimit-Unterbrechung beendet zwar die Episodenschleife, ermöglicht aber weiterhin Bootstrapping anhand der letzten Beobachtung.

### Tricks, die DQN funktionieren lassen

Ein Netz anhand seiner eigenen Vorhersagen zu trainieren, ist instabil, weil sich das Ziel während des Lernens ständig verschiebt und aufeinanderfolgende Schritte einer Episode stark korreliert sind (anders als zufällig durchmischte Beispiele in einem gewöhnlichen Datensatz). Der durch [DeepMinds Ergebnisse mit Atari-Spielen](https://www.nature.com/articles/nature14236)bekannt gewordene DQN-Algorithmus verwendet drei Komponenten, um damit umzugehen:

* **Replay-Puffer**. Wir speichern jeden Übergang (*s*, *a*, *r*, *s'*, *beendet*) in einem großen Speicher und trainieren mit kleinen zufälligen Stichproben daraus. Das verringert die Korrelation zwischen den Beispielen eines Stapels und ermöglicht es, jede Erfahrung viele Male wiederzuverwenden.
* **Zielnetzwerk**. Wir behalten eine zweite Kopie des Netzwerks, die nur zur Berechnung der Zielwerte verwendet und langsam aktualisiert wird (entweder indem die Gewichte gelegentlich kopiert oder bei jedem Schritt ein wenig angepasst werden). Das Ziel bleibt eine Weile unverändert, wodurch das Regressionsproblem wesentlich stabiler wird.
* **&epsilon;-gierige Erkundung**. Mit Wahrscheinlichkeit &epsilon; führen wir eine zufällige Aktion aus, andernfalls wählen wir die Aktion mit dem höchsten Q-Wert. Wir beginnen mit einem Wert &epsilon; nahe 1 (also überwiegend **Erkundung**) und verringern ihn allmählich zugunsten von (immer stärkerer **Ausnutzung**). Genau um dieses Gleichgewicht ging es am Anfang dieser Lektion.

### Wertbasierte und strategiegestützte Verfahren

| | **Wertbasiert** (Q-Learning, DQN) | **Strategiebasiert** (Policy Gradients, Actor-Critic) |
|---|---|---|
| Was das Netzwerk lernt | Q-Wert jeder Aktion | Wahrscheinlichkeit jeder Aktion (und bei Actor-Critic auch den Zustandswert) |
| Wie wir eine Aktion auswählen | Höchster Q-Wert (die Strategie ist *implizit*) | Auswahl aus dem Strategienetzwerk (die Strategie ist *explizit*) |
| Aktionsraum | Nur diskrete Aktionen (wir müssen das Maximum über die Aktionen bestimmen) | Diskrete oder kontinuierliche Aktionen |
| Erkundung | &epsilon;-gierig, manuell hinzugefügt | Ergibt sich aus der Zufälligkeit der Strategie selbst |
| Wiederverwendung von Daten | Hoch – ältere Erfahrungen bleiben nützlich (Replay-Puffer) | Gering – typischerweise wird jede Erfahrung für eine Aktualisierung verwendet |
| Typische Schwäche | Kann instabil und empfindlich gegenüber Hyperparametern sein | Hohe Varianz; es werden viele Episoden benötigt |

**Welche Methode sollte man wählen?** DQN eignet sich für eine kleine Menge diskreter Aktionen, etwa um den CartPole-Schlitten nach links oder rechts zu schieben. Bei kontinuierlichen Aktionen, etwa dem Drehmoment eines Robotergelenks, empfiehlt sich ein Policy-Gradient- oder Actor-Critic-Verfahren für kontinuierliche Aktionen. Die Tabelle beschreibt diese einführenden Implementierungen, nicht jede Variante der jeweiligen Methode.

## ✍️ Übungen: Policy Gradients, Actor-Critic und DQN

Setze dein Lernen in den folgenden Notebooks fort:

* [RL mit TensorFlow](CartPole-RL-TF.ipynb)
* [RL mit PyTorch](CartPole-RL-PyTorch.ipynb)
* [Deep-Q-Netzwerk (DQN) mit PyTorch](CartPole-DQN-PyTorch.ipynb)

### DQN-Ausführungsprotokoll

**VOLLSTÄNDIG AUSGEFÜHRT, 12. Dezember 2026:** Alle 11 Codezellen wurden in einem frischen Linux-Docker-Container ohne Netzwerkzugriff ausgeführt, mit Python 3.12.16, PyTorch 2.15.0+cu132 (nur CPU), Gymnasium 1.4.0, NumPy 1.26.4 und Matplotlib 3.9.4. Der Container war auf zwei CPUs beschränkt; PyTorch verwendete einen CPU-Thread. Beim Training mit Seed 0 wurden alle 400 Episoden und 46.301 Umgebungsschritte ausgeführt. Die Trainingslaufzeit betrug 83,2 Sekunden; das vollständige Notebook benötigte 89,688 Sekunden.

Der beste Trainingsdurchschnitt über 20 Episoden des ausgewählten Checkpoints lag bei 282,4. In 10 separaten Evaluierungsepisoden (Seeds 10000–10009), erzielte die Greedy-Policy eine durchschnittliche Belohnung von 277,6, eine Standardabweichung von 60,3 und eine Spannweite von 188 bis 420. Die zufällige Baseline über 50 Episoden (Seeds 10000–10049) erzielte einen Durchschnitt von 20,2, eine Standardabweichung von 8,0 und eine Spannweite von 9 bis 50. Das Notebook enthält die tatsächlichen Ausgaben und das Trainingsdiagramm. Dieser Lauf schnitt besser ab als zufällige Aktionen, löste CartPole aber **nicht** bei seinem Limit von 500 Schritten.

**NICHT AUSGEFÜHRT:** GPU-Ausführung, interaktives Rendering, andere Betriebssysteme und die optionalen Herausforderungs-Experimente. Diese Ergebnisse beschreiben einen Trainings-Seed, keine Zuverlässigkeit über mehrere Seeds hinweg und keine Garantie für einen anderen Computer.

## Weitere RL-Aufgaben

Reinforcement Learning ist heutzutage ein schnell wachsendes Forschungsgebiet. Zu den interessanten Beispielen für Reinforcement Learning gehören:

* Einem Computer beibringen, **Atari-Spiele**. zu spielen. Ein Agent kann Bildschirmbilder als Beobachtungen verwenden und mit einem CNN Merkmale extrahieren; die Umgebung liefert die Belohnung. Für Atari-Umgebungen wird das separate `ale-py` Paket benötigt; siehe die [Installationsanleitung für die Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Einem Computer beibringen, Brettspiele wie Schach und Go zu spielen. 2017 **AlphaZero** erlernte Schach, Shogi und Go von Grund auf, indem es gegen sich selbst spielte und sich mit jedem Schritt verbesserte.
* In der Industrie wird RL verwendet, um Steuerungssysteme anhand von Simulationen zu erstellen. Microsofts Project Bonsai wurde dafür entwickelt, ist aber nicht mehr verfügbar (die Produktseite wurde entfernt).

## Fazit

Wir haben drei Möglichkeiten vorgestellt, Agenten anhand von Belohnungen zu trainieren: Policy-Gradienten, Actor-Critic-Lernen und Deep Q-Networks. Die Ergebnisse hängen von der Umgebung, dem Algorithmus und Zufallsentscheidungen ab, daher ist ein Trainingslauf nicht immer erfolgreich. Das ist beim Reinforcement Learning normal; erneute Versuche mit mehr Training oder anderen Einstellungen gehören dazu.

So beurteilst du einen Agenten fair:

* Notiere die verwendeten Bibliotheksversionen, Hyperparameter, Umgebung und Zufalls-Seeds.
* Teste die trainierte Policy in separaten Episoden mit Seeds, die du nicht fürs Training verwendet hast.
* Vergleiche sie mit einem Agenten, der zufällige Aktionen auswählt.
* Gib den Durchschnitt und die Streuung der Rückgaben über viele Episoden und mehrere Trainingsläufe an, nicht nur deinen besten Wert.

Seeds erleichtern die Wiederholung eines Laufs, aber auf anderer Hard- oder Software können die Ergebnisse dennoch abweichen.

Das ist erst der Anfang deiner Reise in die Welt des RL. Mit der untenstehenden Challenge und Aufgabe kannst du üben; am besten vertiefst du dein Wissen mit einem separaten Kurs.

## 🚀 Herausforderung

Erkunde die im Abschnitt „Weitere RL-Aufgaben“ aufgeführten Anwendungen und versuche, eine davon zu implementieren!

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Wiederholung und Selbststudium

Erfahre mehr über klassisches Reinforcement Learning in unserem [Lehrplan „Machine Learning für Anfänger“](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Sieh dir [dieses großartige Video](https://www.youtube.com/watch?v=qv6UVOQ0F44) an, in dem es darum geht, wie ein Computer lernen kann, Super Mario zu spielen.

## Aufgabe: [Trainiere einen Mountain Car](lab/README.md)

Dein Ziel bei dieser Aufgabe ist es, einen Agenten in einer anderen Gymnasium-Umgebung zu trainieren: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->