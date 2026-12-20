# Lemmikloomade nägude klassifitseerimine

Laboriülesanne õppekavast [Tehisintellekt algajatele](https://github.com/microsoft/ai-for-beginners).

## Ülesanne

Kujutage ette, et peate arendama lemmikloomade hoiukodu jaoks rakenduse, mis kataloogib kõik lemmikloomad. Sellise rakenduse üks suurepäraseid funktsioone oleks tõu automaatne tuvastamine foto põhjal. Seda saab edukalt teha närvivõrkude abil.

Peate treenima konvolutsioonilist närvivõrku, et klassifitseerida eri koera- ja kassitõuge, kasutades **Pet Faces** andmestikku.

## Andmestik

Andmestikuna kasutame [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), mis sisaldab pilte 37 eri koera- ja kassitõust.

![Andmestik, millega töötame](../../../../../../translated_images/et/data.50b2a9d5484bdbf0.webp)

Andmestiku allalaadimiseks kasutage järgmist koodilõiku:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Märkus:** Oxford-IIIT Pet Dataseti pildid on korraldatud failinime järgi (nt `Abyssinian_1.jpg`, `Bengal_2.jpg`). Märkmik sisaldab koodi nende piltide korraldamiseks tõupõhistesse alamkataloogidesse, et klassifitseerimine oleks lihtsam.

## Märkmiku käivitamine

Alustage laborit, avades [PetFaces.ipynb](PetFaces.ipynb)

## Kokkuvõte

Olete lahendanud suhteliselt keeruka piltide klassifitseerimise probleemi täiesti algusest peale! Klasse oli üsna palju, kuid suutsite siiski saavutada mõistliku täpsuse! Samuti tasub mõõta top-k täpsust, sest mõnda klassi on lihtne segi ajada, kuna need ei erine selgelt isegi inimeste jaoks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->