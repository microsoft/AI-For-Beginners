# Klassificering av Oxford Pets med överföringsinlärning

Laborationsuppgift från [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Uppgift

Tänk dig att du behöver utveckla en app för ett djurdagis för att katalogisera alla djur. En av de praktiska funktionerna i en sådan app skulle vara att automatiskt känna igen rasen utifrån ett fotografi. I den här uppgiften använder vi överföringsinlärning för att klassificera bilder av verkliga husdjur från [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) husdjursdatasetet.

## Datasetet

Vi använder det ursprungliga [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) husdjursdatasetet, som innehåller 37 olika raser av hundar och katter.

Använd det här kodavsnittet för att ladda ned datasetet:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Starta anteckningsboken

Börja laborationen genom att öppna [OxfordPets.ipynb](OxfordPets.ipynb)

## Slutsats

Överföringsinlärning och förtränade nätverk gör det relativt enkelt att lösa verkliga problem med bildklassificering. Förtränade nätverk fungerar dock bra på bilder av liknande slag, och om vi börjar klassificera helt andra bilder (t.ex. medicinska bilder), får vi sannolikt mycket sämre resultat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->