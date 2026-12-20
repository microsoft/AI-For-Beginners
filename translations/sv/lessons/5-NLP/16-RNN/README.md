# Rekurrenta neurala nätverk

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/31)

I tidigare avsnitt har vi använt rika semantiska representationer av text och en enkel linjär klassificerare ovanpå inbäddningarna. Den här arkitekturen fångar den sammanlagda betydelsen av orden i en mening, men tar inte hänsyn till ordens **ordning** , eftersom aggregeringen ovanpå inbäddningarna har tagit bort den informationen från originaltexten. Eftersom de här modellerna inte kan modellera ordens ordningsföljd kan de inte lösa mer komplexa eller tvetydiga uppgifter, till exempel textgenerering eller frågebesvarande.

För att fånga betydelsen i en textsekvens behöver vi använda en annan arkitektur för neurala nätverk, som kallas ett **rekurrent neuralt nätverk**, eller RNN. I en RNN skickar vi meningen genom nätverket en symbol i taget, och nätverket producerar ett **tillstånd**, som vi sedan skickar tillbaka in i nätverket tillsammans med nästa symbol.

![RNN](../../../../../translated_images/sv/rnn.27f5c29c53d727b5.webp)

> Bild av författaren

Givet indatasekvensen av token X<sub>0</sub>,...,X<sub>n</sub>skapar RNN en sekvens av block för neurala nätverk och tränar sekvensen från början till slut med backpropagering. Varje nätverksblock tar emot ett par (X<sub>i</sub>,S<sub>i</sub>) som indata och producerar S<sub>i+1</sub> som resultat. Det slutliga tillståndet S<sub>n</sub> eller (utdata Y<sub>n</sub>) skickas till en linjär klassificerare som producerar resultatet. Alla nätverksblock delar samma vikter och tränas från början till slut med en enda backpropageringsomgång.

Eftersom tillståndsvektorerna S<sub>0</sub>,...,S<sub>n</sub> skickas genom nätverket kan det lära sig de sekventiella beroendena mellan ord. När till exempel ordet *inte* förekommer någonstans i sekvensen kan nätverket lära sig att negera vissa element i tillståndsvektorn, vilket resulterar i negation.

> ✅ Eftersom vikterna i alla RNN-block i bilden ovan delas kan samma bild representeras som ett enda block (till höger) med en rekurrent återkopplingsslinga som skickar nätverkets utdatatillstånd tillbaka till indata.

## Anatomi hos en RNN-cell

Låt oss se hur en enkel RNN-cell är uppbyggd. Den tar emot det föregående tillståndet S<sub>i-1</sub> och den aktuella symbolen X<sub>i</sub> som indata och ska producera utdatatillståndet S<sub>i</sub> (och ibland är vi också intresserade av någon annan utdata Y<sub>i</sub>, som i fallet med generativa nätverk).

En enkel RNN-cell innehåller två viktmatriser: den ena transformerar en indatasymbol (låt oss kalla den W)och den andra transformerar ett indatatillstånd (H). I det här fallet beräknas nätverkets utdata som &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), där &sigma; är aktiveringsfunktionen och b är en extra bias.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/sv/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Bild av författaren

I många fall skickas indatatoken genom inbäddningslagret innan de går in i RNN:en, för att minska dimensionaliteten. I det här fallet, om dimensionen hos indavektorerna är *emb_size*, och tillståndsvektorns dimension är *hid_size* – storleken på W är *emb_size*&times;*hid_size*, och storleken på H är *hid_size*&times;*hid_size*.

## Långt korttidsminne (LSTM)

Ett av de största problemen med klassiska RNN är det så kallade problemet med **försvinnande gradienter** . Eftersom RNN tränas från början till slut i en enda backpropageringsomgång är det svårt att föra felet tillbaka till nätverkets första lager, och därför kan nätverket inte lära sig samband mellan token som ligger långt ifrån varandra. Ett sätt att undvika det här problemet är att införa **explicit tillståndshantering** med hjälp av så kallade **grindar**. Det finns två välkända arkitekturer av det här slaget: **Långt korttidsminne** (LSTM) och **grindad reläenhet** (GRU).

![Bild som visar ett exempel på en lång-korttidsminnescell](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Bildkälla saknas

LSTM-nätverket är uppbyggt på ett sätt som liknar RNN, men två tillstånd förs vidare från lager till lager: det faktiska tillståndet C och den dolda vektorn H. I varje enhet sammanfogas den dolda vektorn H<sub>i</sub> med indata X<sub>i</sub>, och tillsammans styr de vad som händer med tillståndet C via **grindar**. Varje grind är ett neuralt nätverk med sigmoidaktivering (med utdata i intervallet [0,1]), vilket kan betraktas som en bitvis mask när den multipliceras med tillståndsvektorn. Följande grindar finns (från vänster till höger i bilden ovan):

* Den **glömskegrinden** tar en dold vektor och avgör vilka komponenter i vektorn C vi ska glömma och vilka vi ska låta passera.
* Indata- **grinden** hämtar viss information från indata- och de dolda vektorerna och lägger in den i tillståndet.
* Utdata- **grinden** transformerar tillståndet via ett linjärt lager med *tanh* aktivering och väljer sedan ut några av dess komponenter med hjälp av den dolda vektorn H<sub>i</sub> för att skapa ett nytt tillstånd C<sub>i+1</sub>.

Tillståndet C:s komponenter kan betraktas som flaggor som kan slås på och av. När vi till exempel stöter på ett namn som *Alice* i sekvensen kan vi anta att det syftar på en kvinnlig person och höja flaggan i tillståndet som anger att det finns ett feminint substantiv i meningen. När vi sedan stöter på fraser som *och Tom*, höjer vi flaggan som anger att det finns ett substantiv i plural. Genom att manipulera tillståndet kan vi alltså hålla reda på de grammatiska egenskaperna hos meningens delar.

> ✅ En utmärkt resurs för att förstå hur LSTM fungerar på insidan är den här fina artikeln [Understanding LSTM Networks](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) av Christopher Olah.

## Dubbelriktade RNN och RNN med flera lager

Vi har diskuterat rekurrenta nätverk som arbetar i en riktning, från början till slutet av en sekvens. Det känns naturligt eftersom det liknar hur vi läser och lyssnar på tal. Men eftersom vi i många praktiska fall har slumpmässig åtkomst till indatasekvensen kan det vara rimligt att utföra rekurrenta beräkningar i båda riktningarna. Sådana nätverk kallas **dubbelriktade** RNN. När vi arbetar med ett dubbelriktat nätverk behöver vi två dolda tillståndsvektorer, en för varje riktning.

Ett rekurrent nätverk, oavsett om det är enkelriktat eller dubbelriktat, fångar vissa mönster i en sekvens och kan lagra dem i en tillståndsvektor eller skicka dem till utdata. Precis som med konvolutionella nätverk kan vi bygga ytterligare ett rekurrent lager ovanpå det första för att fånga mönster på en högre nivå och bygga vidare på de mönster på låg nivå som det första lagret har extraherat. Detta leder oss till begreppet **RNN med flera lager** som består av två eller flera rekurrenta nätverk, där utdata från det föregående lagret skickas vidare till nästa lager som indata.

![Bild som visar ett RNN med flera lager av typen lång-korttidsminne](../../../../../translated_images/sv/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Bild från [det här fantastiska inlägget](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) av Fernando López*

## ✍️ Övningar: Inbäddningar

Fortsätt lära dig med följande anteckningsböcker:

* [RNN med PyTorch](RNNPyTorch.ipynb)
* [RNN med TensorFlow](RNNTF.ipynb)

## Slutsats

I det här avsnittet har vi sett att RNN kan användas för sekvensklassificering, men de kan faktiskt hantera många fler uppgifter, till exempel textgenerering, maskinöversättning och mycket annat. Vi går igenom dessa uppgifter i nästa avsnitt.

## 🚀 Utmaning

Läs lite om LSTM och fundera över deras tillämpningar:

- [Grid Long Short-Term Memory](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Show, Attend and Tell: Neural Image Caption
Generation with Visual Attention](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Repetition och självstudier

- [Understanding LSTM Networks](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) av Christopher Olah.

## [Uppgift: Anteckningsböcker](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->