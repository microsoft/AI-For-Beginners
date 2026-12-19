# Háziállatok arcainak osztályozása

Laborfeladat az [MI kezdőknek tananyagból](https://github.com/microsoft/ai-for-beginners).

## Feladat

Képzeld el, hogy egy állatmenhely számára olyan alkalmazást kell fejlesztened, amely nyilvántartja az összes állatot. Egy ilyen alkalmazás egyik nagyszerű funkciója lehetne, hogy egy fénykép alapján automatikusan felismeri a fajtát. Ez neurális hálózatok segítségével sikeresen megvalósítható.

Különböző macska- és kutyafajták osztályozásához konvolúciós neurális hálózatot kell betanítanod a **Pet Faces** adathalmaz felhasználásával.

## Az adathalmaz

A [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/)37 különböző kutya- és macskafajta képeit tartalmazza.

![Az adathalmaz, amellyel dolgozni fogunk](../../../../../../translated_images/hu/data.50b2a9d5484bdbf0.webp)

Az adathalmaz letöltéséhez használd ezt a kódrészletet:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Megjegyzés:** Az Oxford-IIIT Pet Dataset képei fájlnév szerint vannak rendszerezve (pl. `Abyssinian_1.jpg`, `Bengal_2.jpg`). A jegyzetfüzet olyan kódot tartalmaz, amely a képeket a könnyebb osztályozás érdekében fajtánként külön alkönyvtárakba rendezi.

## A jegyzetfüzet elindítása

A laborfeladat elkezdéséhez nyisd meg a [PetFaces.ipynb](PetFaces.ipynb)

## Összefoglalás

A képosztályozás viszonylag összetett feladatát oldottad meg az alapoktól! Elég sok osztály volt, mégis sikerült elfogadható pontosságot elérned! Nagy-k pontosságot is érdemes mérni, mert könnyű összetéveszteni néhány olyan osztályt, amelyek még az emberek számára sem különböztethetők meg egyértelműen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->