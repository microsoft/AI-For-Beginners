# Flerklassklassificering med perceptron

Laborationsuppgift från [Läroplanen AI för nybörjare](https://github.com/microsoft/ai-for-beginners).

## Uppgift

Använd koden som vi har utvecklat i den här lektionen för binär klassificering av handskrivna MNIST-siffror och skapa en flerklassklassificerare som kan känna igen vilken siffra som helst. Beräkna klassificeringsnoggrannheten på tränings- och testdata och skriv ut förväxlingsmatrisen.

## Tips

1. Skapa för varje siffra en datauppsättning för en binär klassificerare av typen ”den här siffran kontra alla andra siffror”.
1. Träna 10 olika perceptroner för binär klassificering (en för varje siffra)
1. Definiera en funktion som klassificerar en inmatad siffra

> **Tips**: Om vi kombinerar vikterna från alla 10 perceptroner i en matris bör vi kunna tillämpa alla 10 perceptroner på de inmatade siffrorna med en enda matrismultiplikation. Den mest sannolika siffran kan sedan hittas genom att helt enkelt tillämpa `argmax` -operationen på utdata.

## Starta anteckningsboken

Starta laborationen genom att öppna [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->