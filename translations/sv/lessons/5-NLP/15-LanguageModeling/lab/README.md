# Träna en Skip-Gram-modell

Laborationsuppgift från [AI for Beginners-kursplanen](https://github.com/microsoft/ai-for-beginners).

## Uppgift

I den här laborationen utmanar vi dig att träna en Word2Vec-modell med Skip-Gram-tekniken. Träna ett nätverk med inbäddningar för att förutsäga närliggande ord inom $N$-tokenbrett Skip-Gram-fönster. Du kan använda [koden från den här lektionen](../CBoW-TF.ipynb), och göra några mindre ändringar i den.

## Datamängden

Du får gärna använda vilken bok som helst. Du hittar många kostnadsfria texter på [Project Gutenberg](https://www.gutenberg.org/), till exempel finns här en direktlänk till [Alice i Underlandet](https://www.gutenberg.org/files/11/11-0.txt)) av Lewis Carroll. Eller så kan du använda Shakespeares pjäser, som du kan hämta med följande kod:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Utforska!

Om du har tid och vill fördjupa dig i ämnet kan du utforska några saker:

* Hur påverkar inbäddningsstorleken resultaten?
* Hur påverkar olika textstilar resultatet?
* Välj flera mycket olika ordtyper och deras synonymer, ta fram deras vektorrepräsentationer, använd PCA för att minska dimensionerna till 2 och rita upp dem i ett tvådimensionellt koordinatsystem. Ser du några mönster?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->