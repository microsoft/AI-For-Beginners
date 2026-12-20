# Bevezetés a neurális hálózatokba: perceptron

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/5)

A modern neurális hálózathoz hasonló eszköz megvalósítására tett egyik első kísérletet Frank Rosenblatt végezte a Cornell Aeronautical Laboratory munkatársaként 1957-ben. Ez egy „Mark-1” nevű hardveres megvalósítás volt, amelyet egyszerű geometriai alakzatok, például háromszögek, négyzetek és körök felismerésére terveztek.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/hu/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/hu/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Képek [a Wikipédiáról](https://en.wikipedia.org/wiki/Perceptron)

A bemeneti képet egy 20×20-as fotocella-rács reprezentálta, így a neurális hálózatnak 400 bemenete és egy bináris kimenete volt. Egy egyszerű hálózat egy neuront tartalmazott, amelyet **küszöbérték-logikai egységnek**. is neveztek. A neurális hálózat súlyai potenciométerekként működtek, amelyeket a tanítási szakaszban kézzel kellett beállítani.

> ✅ A potenciométer olyan eszköz, amely lehetővé teszi a felhasználó számára az áramkör ellenállásának beállítását.

> A The New York Times akkoriban ezt írta a perceptronról: *„egy elektronikus számítógép embriója, amely [the Navy] a várakozások szerint képes lesz járni, beszélni, látni, írni, szaporodni, és tudatában lesz saját létezésének.*

## A perceptron modellje

Tegyük fel, hogy a modellünkben N jellemző van; ebben az esetben a bemeneti vektor N méretű vektor lesz. A perceptron egy **bináris osztályozási** modell, azaz képes megkülönböztetni a bemeneti adatok két osztályát. Feltételezzük, hogy minden x bemeneti vektor esetén a perceptron kimenete az osztálytól függően +1 vagy -1. A kimenetet a következő képlettel számítjuk ki:

y(x) = f(w<sup>T</sup>x)

ahol f egy lépcsős aktivációs függvény

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/hu/activation-func.b4924007c7ce7764.webp"/>

## A perceptron tanítása

A perceptron tanításához meg kell találnunk azt a w súlyvektort, amely a legtöbb értéket helyesen osztályozza, vagyis amely mellett a lehető legkisebb a **hiba**. Ez az E hiba a **perceptronkritérium** szerint a következőképpen van meghatározva:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

ahol:

* az összeg azokra az i-edik tanítópontokra terjed ki, amelyek helytelen osztályozást eredményeznek
* x<sub>i</sub> a bemeneti adat, t<sub>i</sub> pedig a negatív, illetve pozitív példák esetében -1 vagy +1.

Ezt a kritériumot a w súlyok függvényének tekintjük, és minimalizálnunk kell. Gyakran az úgynevezett **gradiensmódszert** használjuk; ilyenkor néhány kezdeti w súlyból indulunk ki<sup>(0)</sup>, majd minden lépésben a következő képlet szerint frissítjük a súlyokat:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Itt &eta; az úgynevezett **tanulási ráta**, és &nabla;E(w) az E **gradiensét** jelöli. A gradiens kiszámítása után a következőhöz jutunk:

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Az algoritmus Pythonban így néz ki:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## Összefoglalás

Ebben a leckében megismerted a perceptront, egy bináris osztályozási modellt, valamint azt, hogyan tanítható súlyvektor segítségével.

## 🚀 Kihívás

Ha szeretnéd kipróbálni saját perceptronod megépítését, próbáld ki a [kétosztályos átlagolt perceptron komponensreferenciáját](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) az [Azure ML designerben](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Áttekintés és önálló tanulás

Ha meg szeretnéd nézni, hogyan használhatjuk a perceptront egy egyszerű, illetve valós problémák megoldására, és folytatnád a tanulást, látogass el a [Perceptron](Perceptron.ipynb) jegyzetfüzethez.

Íme egy érdekes [cikk a perceptronokról](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) is.

## [Feladat](lab/README.md)

Ebben a leckében megvalósítottunk egy perceptront bináris osztályozási feladatra, és két kézzel írott számjegy megkülönböztetésére használtuk. Ebben a laborfeladatban a teljes számjegyosztályozási problémát kell megoldanod, vagyis meg kell határoznod, hogy egy adott kép melyik számjegyet ábrázolja a legnagyobb valószínűséggel.

* [Útmutató](lab/README.md)
* [Jegyzetfüzet](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->