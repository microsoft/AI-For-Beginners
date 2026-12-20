# Rekurrente neuronale Netze

## [Quiz vor der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/31)

In vorherigen Abschnitten haben wir reichhaltige semantische Repräsentationen von Text und einen einfachen linearen Klassifikator auf den Embeddings verwendet. Diese Architektur erfasst die aggregierte Bedeutung der Wörter in einem Satz, berücksichtigt jedoch nicht die **Reihenfolge** der Wörter, da die Aggregationsoperation auf den Embeddings diese Information aus dem ursprünglichen Text entfernt. Da diese Modelle die Wortreihenfolge nicht modellieren können, können sie komplexere oder mehrdeutige Aufgaben wie die Textgenerierung oder die Beantwortung von Fragen nicht lösen.

Um die Bedeutung einer Textsequenz zu erfassen, müssen wir eine andere neuronale Netzwerkarchitektur verwenden, die als **rekurrentes neuronales Netz**, oder RNN bezeichnet wird. Bei einem RNN geben wir unseren Satz Symbol für Symbol durch das Netzwerk, und das Netzwerk erzeugt einen **Zustand**, den wir dann zusammen mit dem nächsten Symbol erneut in das Netzwerk eingeben.

![RNN](../../../../../translated_images/de/rnn.27f5c29c53d727b5.webp)

> Abbildung des Autors

Bei der Eingabesequenz von Tokens X<sub>0</sub>,...,X<sub>n</sub>erstellt das RNN eine Folge neuronaler Netzwerkblöcke und trainiert diese Folge mithilfe von Backpropagation durchgängig. Jeder Netzwerkblock nimmt ein Paar (X<sub>i</sub>,S<sub>i</sub>) als Eingabe und erzeugt S<sub>i+1</sub> als Ergebnis. Der finale Zustand S<sub>n</sub> oder (Ausgabe Y<sub>n</sub>) wird in einen linearen Klassifikator eingegeben, um das Ergebnis zu erzeugen. Alle Netzwerkblöcke verwenden dieselben Gewichte und werden in einem einzigen Backpropagation-Durchlauf durchgängig trainiert.

Da Zustandsvektoren S<sub>0</sub>,...,S<sub>n</sub> durch das Netzwerk weitergegeben werden, kann es die sequenziellen Abhängigkeiten zwischen Wörtern erlernen. Wenn beispielsweise das Wort *nicht* irgendwo in der Sequenz vorkommt, kann das Netzwerk lernen, bestimmte Elemente im Zustandsvektor zu negieren, wodurch eine Negation entsteht.

> ✅ Da die Gewichte aller RNN-Blöcke in der obigen Abbildung gemeinsam genutzt werden, lässt sich dieselbe Abbildung als ein einzelner Block darstellen (auf der rechten Seite) mit einer rekurrenten Rückkopplungsschleife, die den Ausgabezustand des Netzwerks an dessen Eingabe zurückgibt.

## Aufbau einer RNN-Zelle

Sehen wir uns an, wie eine einfache RNN-Zelle aufgebaut ist. Sie nimmt den vorherigen Zustand S<sub>i-1</sub> und das aktuelle Symbol X<sub>i</sub> als Eingaben und muss den Ausgabezustand S<sub>i</sub> (erzeugen. Manchmal interessiert uns außerdem eine weitere Ausgabe Y<sub>i</sub>, wie bei generativen Netzwerken).

Eine einfache RNN-Zelle enthält zwei Gewichtsmatrizen: Eine transformiert ein Eingabesymbol (nennen wir sie W), und die andere transformiert einen Eingabezustand (H). In diesem Fall wird die Ausgabe des Netzwerks wie folgt berechnet: &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), wobei &sigma; die Aktivierungsfunktion ist und b einen zusätzlichen Bias darstellt.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/de/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Abbildung des Autors

In vielen Fällen werden Eingabetokens vor der Eingabe in das RNN durch eine Embedding-Schicht geleitet, um die Dimensionalität zu verringern. Wenn in diesem Fall die Dimension der Eingabevektoren *emb_size*, und die des Zustandsvektors *hid_size* beträgt – die Größe von W ist *emb_size*&times;*hid_size*, und die Größe von H ist *hid_size*&times;*hid_size*.

## Long Short-Term Memory (LSTM)

Eines der Hauptprobleme klassischer RNNs sind die sogenannten **verschwindenden Gradienten** . Da RNNs in einem einzigen Backpropagation-Durchlauf durchgängig trainiert werden, fällt es ihnen schwer, den Fehler bis zu den ersten Netzwerkschichten zurückzuführen. Daher kann das Netzwerk keine Beziehungen zwischen weit auseinanderliegenden Tokens erlernen. Eine Möglichkeit, dieses Problem zu umgehen, besteht darin, eine **explizite Zustandsverwaltung** mithilfe sogenannter **Gates**. einzuführen. Zwei bekannte Architekturen dieser Art sind: **Long Short-Term Memory** (LSTM) und **Gated Relay Unit** (GRU).

![Abbildung eines Beispiels für eine Long-Short-Term-Memory-Zelle](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Bildquelle noch festzulegen

Das LSTM-Netzwerk ist ähnlich wie ein RNN aufgebaut, doch werden zwei Zustände von Schicht zu Schicht weitergegeben: der eigentliche Zustand C und der verborgene Vektor H. In jeder Einheit wird der verborgene Vektor H<sub>i</sub> mit der Eingabe X<sub>i</sub>verkettet; gemeinsam steuern sie über **Gates**. die Vorgänge am Zustand C. Jedes Gate ist ein neuronales Netzwerk mit Sigmoid-Aktivierung und einer (Ausgabe im Bereich [0,1]), die sich bei der Multiplikation mit dem Zustandsvektor als bitweise Maske auffassen lässt. Es gibt die folgenden Gates (von links nach rechts in der obigen Abbildung):

* Das **Forget-Gate** nimmt einen verborgenen Vektor entgegen und bestimmt, welche Komponenten des Vektors C vergessen und welche weitergegeben werden sollen.
* Das **Input-Gate** nimmt Informationen aus den Eingabe- und verborgenen Vektoren und fügt sie dem Zustand hinzu.
* Das **Output-Gate** transformiert den Zustand mithilfe einer linearen Schicht mit *tanh* Aktivierung und wählt anschließend mithilfe eines verborgenen Vektors H einige seiner Komponenten aus<sub>i</sub> , um einen neuen Zustand C<sub>i+1</sub>.

Komponenten des Zustands C lassen sich als Flags auffassen, die ein- und ausgeschaltet werden können. Wenn wir beispielsweise auf einen Namen wie *Alice* in der Sequenz stoßen, können wir annehmen wollen, dass er sich auf eine weibliche Figur bezieht, und im Zustand ein Flag setzen, das anzeigt, dass der Satz ein weibliches Substantiv enthält. Wenn wir später auf Ausdrücke wie *und Tom*, stoßen, setzen wir das Flag, das anzeigt, dass ein Substantiv im Plural vorliegt. Durch die Veränderung des Zustands können wir also vermeintlich die grammatikalischen Eigenschaften von Satzteilen im Blick behalten.

> ✅ Eine hervorragende Quelle, um die Funktionsweise von LSTM im Detail zu verstehen, ist dieser ausgezeichnete Artikel [Understanding LSTM Networks](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) von Christopher Olah.

## Bidirektionale und mehrschichtige RNNs

Wir haben rekurrente Netzwerke besprochen, die in eine Richtung arbeiten, vom Anfang einer Sequenz bis zu ihrem Ende. Das erscheint naheliegend, da es der Art und Weise ähnelt, wie wir lesen und Sprache hören. Da wir in vielen praktischen Fällen jedoch wahlfreien Zugriff auf die Eingabesequenz haben, kann es sinnvoll sein, die rekurrente Berechnung in beide Richtungen auszuführen. Solche Netzwerke werden **bidirektionale** RNNs genannt. Bei einem bidirektionalen Netzwerk benötigen wir zwei verborgene Zustandsvektoren, einen für jede Richtung.

Ein rekurrentes Netzwerk, ob unidirektional oder bidirektional, erfasst bestimmte Muster innerhalb einer Sequenz und kann sie in einem Zustandsvektor speichern oder an die Ausgabe weitergeben. Wie bei Faltungsnetzwerken können wir eine weitere rekurrente Schicht auf die erste setzen, um Muster höherer Ebenen zu erfassen und auf den von der ersten Schicht extrahierten Mustern niedrigerer Ebenen aufzubauen. Dies führt uns zum Konzept eines **mehrschichtigen RNNs** , das aus zwei oder mehr rekurrenten Netzwerken besteht, wobei die Ausgabe der vorherigen Schicht als Eingabe an die nächste Schicht weitergegeben wird.

![Abbildung eines mehrschichtigen Long-Short-Term-Memory-RNNs](../../../../../translated_images/de/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Abbildung aus [diesem großartigen Beitrag](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) von Fernando López*

## ✍️ Übungen: Embeddings

Setze dein Lernen in den folgenden Notebooks fort:

* [RNNs mit PyTorch](RNNPyTorch.ipynb)
* [RNNs mit TensorFlow](RNNTF.ipynb)

## Fazit

In dieser Einheit haben wir gesehen, dass RNNs für die Sequenzklassifikation verwendet werden können. Tatsächlich können sie jedoch noch viele weitere Aufgaben bewältigen, etwa Textgenerierung, maschinelle Übersetzung und mehr. Diese Aufgaben behandeln wir in der nächsten Einheit.

## 🚀 Herausforderung

Lies einige Texte über LSTMs und denke über ihre Anwendungen nach:

- [Grid Long Short-Term Memory](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Show, Attend and Tell: Neural Image Caption
Generation with Visual Attention](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Quiz nach der Vorlesung](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Wiederholung und Selbststudium

- [Understanding LSTM Networks](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) von Christopher Olah.

## [Aufgabe: Notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->