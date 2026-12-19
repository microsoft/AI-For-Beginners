# Többosztályos osztályozás perceptronnal

Laborfeladat innen: [MI-kezdőknek szóló tananyag](https://github.com/microsoft/ai-for-beginners).

## Feladat

Az ebben a leckében kidolgozott, az MNIST kézzel írott számjegyeinek bináris osztályozására szolgáló kód felhasználásával hozzon létre egy többosztályos osztályozót, amely bármely számjegyet képes felismerni. Számítsa ki az osztályozás pontosságát a tanító- és tesztadatkészleten, és írja ki a konfúziós mátrixot.

## Ötletek

1. Minden számjegyhez hozzon létre egy adatkészletet a „ez a számjegy a többi ellenében” bináris osztályozóhoz
1. Tanítson be 10 különböző perceptront bináris osztályozásra (egyet minden számjegyhez)
1. Definiáljon egy függvényt, amely osztályozza a bemeneti számjegyet

> **Tipp**: Ha mind a 10 perceptron súlyait egyetlen mátrixba rendezzük, akkor egyetlen mátrixszorzással mind a 10 perceptront alkalmazhatjuk a bemeneti számjegyekre. A legvalószínűbb számjegyet ezután úgy találhatjuk meg, hogy egyszerűen alkalmazzuk az `argmax` műveletet a kimenetre.

## A jegyzetfüzet megnyitása

A laborfeladat indításához nyissa meg a [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->