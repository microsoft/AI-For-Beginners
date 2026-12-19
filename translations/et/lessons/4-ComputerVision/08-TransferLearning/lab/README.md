# Oxfordi lemmikloomade klassifitseerimine ülekandeõppe abil

Laboriülesanne kursuselt [AI for Beginnersi õppekava](https://github.com/microsoft/ai-for-beginners).

## Ülesanne

Kujutage ette, et peate töötama välja lemmikloomade päevahoiu jaoks rakenduse kõigi lemmikloomade kataloogimiseks. Sellise rakenduse üks suurepäraseid funktsioone oleks tõu automaatne tuvastamine foto põhjal. Selles ülesandes kasutame ülekandeõpet päriseluliste lemmikloomapiltide klassifitseerimiseks, mis pärinevad [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) lemmikloomade andmestikust.

## Andmestik

Kasutame algset [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) lemmikloomade andmestikku, mis sisaldab 37 erinevat koera- ja kassitõugu.

Andmestiku allalaadimiseks kasutage järgmist koodilõiku:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Alustamine märkmikuga

Alustage laborit, avades [OxfordPets.ipynb](OxfordPets.ipynb)

## Kokkuvõte

Ülekandeõpe ja eeltreenitud võrgud võimaldavad meil lahendada pärismaailma piltide klassifitseerimise probleeme suhteliselt hõlpsalt. Eeltreenitud võrgud töötavad aga hästi sarnast tüüpi piltidega ning kui hakkame klassifitseerima väga erinevaid pilte (nt meditsiinipilte), saame tõenäoliselt palju kehvemaid tulemusi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->