# Klassificering av Pet Faces

Laboration från [AI för nybörjare-kursplanen](https://github.com/microsoft/ai-for-beginners).

## Uppgift

Tänk dig att du behöver utveckla en applikation för ett djurdagis som katalogiserar alla husdjur. En av de fantastiska funktionerna i en sådan applikation skulle vara att automatiskt identifiera rasen från ett fotografi. Det går att göra med hjälp av neurala nätverk.

Du behöver träna ett konvolutionellt neuralt nätverk för att klassificera olika raser av katter och hundar med hjälp av **Pet Faces** datasetet.

## Datasetet

Vi kommer att använda [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), som innehåller bilder av 37 olika hund- och kattraser.

![Datasetet vi kommer att arbeta med](../../../../../../translated_images/sv/data.50b2a9d5484bdbf0.webp)

Använd det här kodavsnittet för att ladda ner datasetet:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Obs:** Bilderna i Oxford-IIIT Pet Dataset är organiserade efter filnamn (t.ex. `Abyssinian_1.jpg`, `Bengal_2.jpg`). Anteckningsboken innehåller kod för att organisera bilderna i rasspecifika underkataloger, vilket underlättar klassificeringen.

## Starta anteckningsboken

Starta laborationen genom att öppna [PetFaces.ipynb](PetFaces.ipynb)

## Slutsats

Du har löst ett relativt komplext problem med bildklassificering från grunden! Det fanns ganska många klasser, och du kunde ändå uppnå rimlig noggrannhet! Det är också meningsfullt att mäta top-k-noggrannhet, eftersom det är lätt att förväxla vissa klasser som inte tydligt skiljer sig åt ens för människor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->