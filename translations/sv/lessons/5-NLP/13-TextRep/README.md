# Representera text som tensorer

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Textklassificering

Under den första delen av det här avsnittet fokuserar vi på **textklassificerings** uppgiften. Vi använder [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) datasetet, som innehåller nyhetsartiklar som följande:

* Kategori: Sci/Tech
* Rubrik: Företag i Kentucky får bidrag för att studera peptider (AP)
* Brödtext: AP – Ett företag som grundades av en kemiforskare vid University of Louisville fick ett bidrag för att utveckla...

Vårt mål är att klassificera nyheten i en av kategorierna utifrån texten.

## Representera text

Om vi vill lösa uppgifter inom behandling av naturligt språk (NLP) med neurala nätverk behöver vi något sätt att representera text som tensorer. Datorer representerar redan texttecken som tal som kopplas till teckensnitt på skärmen med hjälp av kodningar som ASCII eller UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/sv/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Bildkälla](https://www.seobility.net/en/wiki/ASCII)

Som människor förstår vi vad varje bokstav **representerar**, och hur alla tecken tillsammans bildar orden i en mening. Datorer har däremot ingen sådan förståelse i sig, och det neurala nätverket måste lära sig betydelsen under träningen.

Därför kan vi använda olika metoder för att representera text:

* **Teckenbaserad representation**, där vi representerar text genom att behandla varje tecken som ett tal. Om det finns *C* olika tecken i vår textkorpus, skulle ordet *Hello* representeras av en tensor med storleken 5 ×*C* . Varje bokstav skulle motsvara en tensor-kolumn i one-hot-kodning.
* **Ordnivåbaserad representation**, där vi skapar ett **ordförråd** med alla ord i texten och sedan representerar orden med one-hot-kodning. Den här metoden är på sätt och vis bättre, eftersom varje bokstav för sig inte har särskilt mycket betydelse. Genom att använda semantiska begrepp på en högre nivå – ord – förenklar vi därför uppgiften för det neurala nätverket. Men eftersom ordförrådet är stort måste vi hantera glesa tensorer med hög dimensionalitet.

Oavsett representation behöver vi först omvandla texten till en sekvens av **token**, där varje token kan vara ett tecken, ett ord eller ibland till och med en del av ett ord. Sedan omvandlar vi tokenen till ett tal, vanligtvis med hjälp av ett **ordförråd**, och det här talet kan matas in i ett neuralt nätverk med one-hot-kodning.

## N-gram

I naturligt språk kan ords exakta betydelse bara avgöras utifrån sammanhanget. Till exempel är betydelserna av *neuralt nätverk* och *fiskenät* helt olika. Ett sätt att ta hänsyn till detta är att bygga modellen på ordpar och behandla ordpar som separata token i ordförrådet. På så sätt representeras meningen *Jag gillar att fiska* av följande sekvens av token: *Jag gillar*, *gillar att*, *att fiska*, *fiska*. Problemet med den här metoden är att ordförrådets storlek ökar avsevärt, och kombinationer som *att fiska* och *att shoppa* representeras av olika token, som inte delar någon semantisk likhet trots att verbet är detsamma.  

I vissa fall kan vi även överväga att använda tri-gram – kombinationer av tre ord. Därför kallas metoden ofta **n-gram**. Det är också meningsfullt att använda n-gram med teckenbaserad representation. Då motsvarar n-gram ungefär olika stavelser.

## Påse med ord och TF/IDF

När vi löser uppgifter som textklassificering behöver vi kunna representera text med en enda vektor av fast storlek, som vi använder som indata till den slutliga täta klassificeraren. Ett av de enklaste sätten att göra det är att kombinera representationerna för alla enskilda ord, till exempel genom att addera dem. Om vi adderar one-hot-kodningarna för varje ord får vi en frekvensvektor som visar hur många gånger varje ord förekommer i texten. En sådan textrepresentation kallas **påse med ord** (BoW).

<img src="../../../../../translated_images/sv/bow.3811869cff59368d.webp" width="90%"/>

> Bild av författaren

En BoW-representation visar i princip vilka ord som förekommer i texten och i vilka mängder, vilket faktiskt kan ge en bra indikation på vad texten handlar om. En nyhetsartikel om politik innehåller till exempel sannolikt ord som *president* och *land*, medan en vetenskaplig publikation kan innehålla ord som *kolliderare*, *upptäckt*, och så vidare. Därför kan ordfrekvenser i många fall vara en bra indikator på textens innehåll.

Problemet med BoW är att vissa vanliga ord, som *och*, *är*, och så vidare, förekommer i de flesta texter och har de högsta frekvenserna, vilket döljer orden som verkligen är viktiga. Vi kan minska betydelsen av dessa ord genom att ta hänsyn till hur ofta orden förekommer i hela dokumentsamlingen. Det är huvudidén bakom TF/IDF-metoden, som behandlas mer ingående i anteckningsböckerna som hör till den här lektionen.

Ingen av dessa metoder kan dock fullt ut ta hänsyn till textens **semantik** . För att göra det behöver vi kraftfullare modeller med neurala nätverk, som vi diskuterar senare i det här avsnittet.

## ✍️ Övningar: Textrepresentation

Fortsätt lära dig i följande anteckningsböcker:

* [Textrepresentation med PyTorch](TextRepresentationPyTorch.ipynb)
* [Textrepresentation med TensorFlow](TextRepresentationTF.ipynb)

## Slutsats

Hittills har vi studerat tekniker som kan ge olika ord en frekvensvikt. De kan däremot inte representera betydelse eller ordningsföljd. Som den berömde lingvisten J. R. Firth sa 1935: ”Den fullständiga betydelsen av ett ord är alltid beroende av sammanhanget, och ingen studie av betydelse utan sammanhang kan tas på allvar.” Senare i kursen lär vi oss hur man fångar kontextuell information från text med hjälp av språkmodellering.

## 🚀 Utmaning

Prova några andra övningar med påse-med-ord-metoden och olika datamodeller. Du kan få inspiration från den här [tävlingen på Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Repetition och självstudier

Öva på dina färdigheter med textinbäddningar och tekniker med påse med ord på [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Uppgift: Anteckningsböcker](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->