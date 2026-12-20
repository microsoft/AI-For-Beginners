# Az Oxford-IIIT háziállatok osztályozása transzfertanulással

Laborfeladat a [kezdőknek szóló MI-tananyagból](https://github.com/microsoft/ai-for-beginners).

## Feladat

Képzelje el, hogy egy kisállatmegőrző számára olyan alkalmazást kell fejlesztenie, amely nyilvántartásba veszi az összes háziállatot. Az alkalmazás egyik nagyszerű funkciója lehetne, hogy egy fénykép alapján automatikusan felismeri a fajtát. Ebben a feladatban transzfertanulással fogunk valós háziállatokról készült képeket osztályozni az [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) háziállat-adatkészletből.

## Az adatkészlet

Az eredeti [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) háziállat-adatkészletet fogjuk használni, amely 37 különböző kutya- és macskafajtát tartalmaz.

Az adatkészlet letöltéséhez használja ezt a kódrészletet:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## A jegyzetfüzet indítása

A laborfeladatot a következő megnyitásával kezdje: [OxfordPets.ipynb](OxfordPets.ipynb)

## Összefoglalás

A transzfertanulás és az előtanított hálózatok lehetővé teszik, hogy viszonylag könnyen oldjunk meg valós képosztályozási feladatokat. Az előtanított hálózatok azonban hasonló típusú képeken működnek jól, és ha egészen eltérő képeket kezdünk osztályozni (pl. orvosi képeket), valószínűleg sokkal rosszabb eredményeket kapunk.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->