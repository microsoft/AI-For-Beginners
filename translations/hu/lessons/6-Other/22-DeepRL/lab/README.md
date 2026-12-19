# A Mountain Car betanítása a menekülésre

Laborfeladat a [kezdőknek szóló mesterségesintelligencia-tantervből](https://github.com/microsoft/ai-for-beginners).

## Feladat

A célod egy RL-ügynök betanítása, hogy irányítsa a [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) környezetet a Gymnasiumban.

<img alt="Mountain Car" src="../../../../../../translated_images/hu/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## A környezet

A Mountain Car egy völgybe szorult autóból áll. A cél, hogy elérje a zászlót a jobb oldali dombon. A lehetséges műveletek: gyorsítás balra, gyorsítás jobbra vagy gyorsítás nélkül. A megfigyelések a pozíció és a sebesség. Minden lépés jutalma -1; az epizód akkor ér véget, amikor az autó eléri a célt, vagy az időkorlát miatt megszakad.

## Kezdő notebook

A laborfeladatot a következő megnyitásával kezdd: [MountainCar.ipynb](MountainCar.ipynb)

## Teendők

Alakítsd át a lecke CartPole-kódját a Mountain Carhoz. A Gymnasium minden környezethez ugyanazt a felületet biztosítja, de az algoritmusodnak továbbra is illeszkednie kell az adott környezet megfigyeléseihez, műveleteihez, jutalmaihoz és befejezési feltételeihez. A Mountain Carnak két megfigyelése van (pozíció és sebesség) és három művelete, a jutalmai pedig eltérnek a CartPole jutalmaitól.

Ha végeztél, teszteld a betanított házirendedet sok különálló epizódban, és hasonlítsd össze a notebookban szereplő véletlenszerű alappal. Jegyezd fel a véletlenmagokat és a beállításokat, hogy mások is megismételhessék a futtatást.

## Tanulság

A Gymnasium minden környezethez ugyanazt a felületet biztosítja, ezért gyakran egyszerű egy RL-algoritmust új környezetben kipróbálni. Ettől függetlenül ellenőrizned kell, hogy az algoritmus illeszkedik-e a környezet megfigyeléseihez, műveleteihez és jutalmaihoz.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->