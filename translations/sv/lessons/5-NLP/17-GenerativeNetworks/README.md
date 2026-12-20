# Generativa nätverk

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Rekurrenta neurala nätverk (RNN) och deras grindade cellvarianter, såsom Long Short Term Memory-celler (LSTM) och gated recurrent units (GRU) tillhandahöll en mekanism för språkmodellering, eftersom de kan lära sig ordningsföljden mellan ord och förutsäga nästa ord i en sekvens. Det gör att vi kan använda RNN för **generativa uppgifter**, som vanlig textgenerering, maskinöversättning och till och med bildtextning.

> ✅ Tänk på alla gånger du har haft nytta av generativa uppgifter, till exempel textkomplettering medan du skriver. Läs på om dina favoritprogram för att ta reda på om de använder RNN.

I den RNN-arkitektur som vi diskuterade i föregående enhet producerade varje RNN-enhet nästa dolda tillstånd som utdata. Men vi kan också lägga till ytterligare en utgång till varje rekurrent enhet, vilket gör att vi kan ge ut en **sekvens** (som är lika lång som den ursprungliga sekvensen). Dessutom kan vi använda RNN-enheter som inte tar emot någon indata vid varje steg, utan bara utgår från en initial tillståndsvektor och sedan producerar en sekvens av utdata.

Detta möjliggör olika neurala arkitekturer, som visas på bilden nedan:

![Bild som visar vanliga mönster för rekurrenta neurala nätverk.](../../../../../translated_images/sv/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Bild från blogginlägget [Rekurrenta neurala nätverks orimliga effektivitet](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) av [Andrej Karpaty](http://karpathy.github.io/)

* **En-till-en** är ett traditionellt neuralt nätverk med en indata och en utdata
* **En-till-många** är en generativ arkitektur som tar emot ett indatavärde och genererar en sekvens av utdatavärden. Om vi till exempel vill träna ett **bildtextnings** nätverk som skapar en textbeskrivning av en bild, kan vi använda en bild som indata, skicka den genom ett CNN för att få fram dess dolda tillstånd och sedan låta en rekurrent kedja generera bildtexten ord för ord
* **Många-till-en** motsvarar de RNN-arkitekturer som vi beskrev i föregående enhet, till exempel textklassificering
* **Många-till-många**, eller **sekvens-till-sekvens** motsvarar uppgifter som **maskinöversättning**, där den första RNN:en samlar all information från indatasekvensen i det dolda tillståndet och en annan RNN-kedja vecklar ut detta tillstånd till utdatasekvensen.

I den här enheten fokuserar vi på enkla generativa modeller som hjälper oss att generera text. För enkelhetens skull använder vi teckennivåtokenisering.

Vi tränar denna RNN att generera text steg för steg. Vid varje steg tar vi en teckensekvens med längden `nchars`och ber nätverket generera nästa tecken i utdata för varje indatatecken:

![Bild som visar ett exempel på hur en RNN genererar ordet ”HELLO”.](../../../../../translated_images/sv/rnn-generate.56c54afb52f9781d.webp)

När vi genererar text (under inferens), börjar vi med en **prompt**, som skickas genom RNN-celler för att skapa dess mellanliggande tillstånd. Därefter börjar genereringen från detta tillstånd. Vi genererar ett tecken i taget och skickar tillståndet och det genererade tecknet till en annan RNN-cell för att generera nästa tecken, tills vi har genererat tillräckligt många tecken.

<img src="../../../../../translated_images/sv/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Bild av författaren

## ✍️ Övningar: Generativa nätverk

Fortsätt lära dig i följande notebook-filer:

* [Generativa nätverk med PyTorch](GenerativePyTorch.ipynb)
* [Generativa nätverk med TensorFlow](GenerativeTF.ipynb)

## Mjuk textgenerering och temperatur

Utdata från varje RNN-cell är en sannolikhetsfördelning över tecken. Om vi alltid väljer tecknet med högst sannolikhet som nästa tecken i den genererade texten, kan texten ofta börja ”loopa” mellan samma teckensekvenser om och om igen, som i det här exemplet:

```
today of the second the company and a second the company ...
```

Om vi däremot tittar på sannolikhetsfördelningen för nästa tecken kan skillnaden mellan några av de högsta sannolikheterna vara liten, till exempel kan ett tecken ha sannolikheten 0,2 och ett annat 0,19. När vi till exempel ska välja nästa tecken i sekvensen '*play*', kan nästa tecken lika gärna vara ett mellanslag som **e** (som i ordet *player*).

Detta leder oss till slutsatsen att det inte alltid är ”rättvist” att välja tecknet med högre sannolikhet, eftersom det näst mest sannolika tecknet ändå kan leda till meningsfull text. Det är klokare att **sampla** tecken från sannolikhetsfördelningen som nätverket ger som utdata. Vi kan också använda en parameter, **temperatur**, som jämnar ut sannolikhetsfördelningen om vi vill lägga till mer slumpmässighet, eller gör den brantare om vi vill hålla oss mer till tecknen med högst sannolikhet.

Utforska hur denna mjuka textgenerering implementeras i notebook-filerna som länkas ovan.

## Slutsats

Även om textgenerering kan vara användbar i sig, ligger de största fördelarna i möjligheten att generera text med RNN utifrån en initial egenskapsvektor. Textgenerering används till exempel som en del av maskinöversättning (sekvens-till-sekvens, där tillståndsvektorn från *kodaren* används för att generera eller *avkoda* det översatta meddelandet), eller för att generera en textbeskrivning av en bild (då egenskapsvektorn kommer från en CNN-extraktor).

## 🚀 Utmaning

Gå igenom några lektioner om ämnet på Microsoft Learn

* Textgenerering med [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Repetition och självstudier

Här är några artiklar som kan fördjupa dina kunskaper

* Olika metoder för textgenerering med Markovkedja, LSTM och GPT-2: [blogginlägg](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Exempel på textgenerering i [Keras-dokumentationen](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Uppgift](lab/README.md)

Vi har sett hur man genererar text tecken för tecken. I laborationen får du utforska textgenerering på ordnivå.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->