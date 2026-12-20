# Klassificering af Oxford Pets ved hjælp af transfer learning

Laboratorieopgave fra [AI for Beginners-læseplanen](https://github.com/microsoft/ai-for-beginners).

## Opgave

Forestil dig, at du skal udvikle en applikation til en dyrepension, så den kan katalogisere alle kæledyr. En af de nyttige funktioner i en sådan applikation ville være automatisk at identificere racen ud fra et fotografi. I denne opgave bruger vi transfer learning til at klassificere billeder af kæledyr fra det virkelige liv fra [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) kæledyrsdatasættet.

## Datasættet

Vi bruger det originale [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) kæledyrsdatasæt, som indeholder 37 forskellige racer af hunde og katte.

Brug dette kodestykke til at downloade datasættet:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Start notebooken

Start laboratorieopgaven ved at åbne [OxfordPets.ipynb](OxfordPets.ipynb)

## Konklusion

Transfer learning og fortrænede netværk gør det relativt nemt for os at løse klassificeringsproblemer med billeder fra den virkelige verden. Fortrænede netværk fungerer dog godt på billeder af lignende typer, og hvis vi begynder at klassificere meget forskellige billeder (f.eks. medicinske billeder), vil vi sandsynligvis få langt dårligere resultater.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->