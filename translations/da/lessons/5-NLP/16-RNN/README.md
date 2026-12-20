# Rekurrente neurale netværk

## [Quiz før undervisningen](https://ff-quizzes.netlify.app/en/ai/quiz/31)

I de foregående afsnit har vi brugt rige semantiske repræsentationer af tekst og en simpel lineær klassifikator oven på indlejringerne. Denne arkitektur indfanger den samlede betydning af ordene i en sætning, men tager ikke højde for **rækkefølgen** af ordene, fordi aggregeringsoperationen oven på indlejringerne fjernede disse oplysninger fra den oprindelige tekst. Da disse modeller ikke kan modellere ordenes rækkefølge, kan de ikke løse mere komplekse eller tvetydige opgaver som tekstgenerering eller besvarelse af spørgsmål.

For at indfange betydningen af en tekstsekvens skal vi bruge en anden neural netværksarkitektur, der kaldes et **rekurrent neuralt netværk**, eller RNN. I en RNN sender vi sætningen gennem netværket ét symbol ad gangen, og netværket producerer en **tilstand**, som vi derefter sender gennem netværket igen sammen med det næste symbol.

![RNN](../../../../../translated_images/da/rnn.27f5c29c53d727b5.webp)

> Billede af forfatteren

Givet inputsekvensen af tokens X<sub>0</sub>,...,X<sub>n</sub>, opretter RNN en sekvens af neurale netværksblokke og træner denne sekvens fra start til slut ved hjælp af backpropagation. Hver netværksblok modtager et par (X<sub>i</sub>,S<sub>i</sub>) som input og producerer S<sub>i+1</sub> som resultat. Den endelige tilstand S<sub>n</sub> eller (output Y<sub>n</sub>) sendes til en lineær klassifikator, der producerer resultatet. Alle netværksblokkene deler de samme vægte og trænes fra start til slut med én backpropagation-gennemgang.

Da tilstandsvektorerne S<sub>0</sub>,...,S<sub>n</sub> sendes gennem netværket, kan det lære de sekventielle afhængigheder mellem ord. Når ordet *ikke* for eksempel optræder et sted i sekvensen, kan netværket lære at negere bestemte elementer i tilstandsvektoren, hvilket resulterer i en negation.

> ✅ Da vægtene i alle RNN-blokkene på billedet ovenfor deles, kan det samme billede repræsenteres som én blok (til højre) med en rekurrent tilbagekoblingssløjfe, der sender netværkets outputtilstand tilbage til inputtet.

## Anatomien i en RNN-celle

Lad os se på, hvordan en simpel RNN-celle er opbygget. Den modtager den foregående tilstand S<sub>i-1</sub> og det aktuelle symbol X<sub>i</sub> som input og skal producere outputtilstanden S<sub>i</sub> (og nogle gange er vi også interesserede i et andet output Y<sub>i</sub>, som i tilfældet med generative netværk).

En simpel RNN-celle indeholder to vægtmatricer: Den ene transformerer et inputsymbol (lad os kalde den W), og den anden transformerer en inputtilstand (H). I dette tilfælde beregnes netværkets output som &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), hvor &sigma; er aktiveringsfunktionen, og b er en ekstra bias.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/da/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Billede af forfatteren

I mange tilfælde sendes inputtokens gennem indlejringslaget, før de går ind i RNN'en, for at reducere dimensionaliteten. I dette tilfælde gælder det, at hvis dimensionen af inputvektorerne er *emb_size*, og tilstandsvektorens dimension er *hid_size* – størrelsen af W er *emb_size*&times;*hid_size*, og størrelsen af H er *hid_size*&times;*hid_size*.

## Long Short Term Memory (LSTM)

Et af de største problemer ved klassiske RNN'er er det såkaldte problem med **forsvindende gradienter** . Da RNN'er trænes fra start til slut i én backpropagation-gennemgang, har de svært ved at føre fejlen tilbage til netværkets første lag, og derfor kan netværket ikke lære relationer mellem tokens, der ligger langt fra hinanden. En måde at undgå dette problem på er at indføre **eksplicit styring af tilstanden** ved hjælp af såkaldte **porte**. Der findes to velkendte arkitekturer af denne type: **Long Short Term Memory** (LSTM) og **Gated Relay Unit** (GRU).

![Billede, der viser et eksempel på en long short term memory-celle](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Billedkilde mangler

LSTM-netværket er opbygget på en måde, der minder om en RNN, men der sendes to tilstande fra lag til lag: den egentlige tilstand C og den skjulte vektor H. I hver enhed sammenkædes den skjulte vektor H<sub>i</sub> med inputtet X<sub>i</sub>, og tilsammen styrer de, hvad der sker med tilstanden C via **porte**. Hver port er et neuralt netværk med sigmoid-aktivering og et (output i intervallet [0,1]), som kan betragtes som en bitvis maske, når det multipliceres med tilstandsvektoren. Der findes følgende porte (fra venstre mod højre på billedet ovenfor):

* Den **glemmeport** modtager en skjult vektor og afgør, hvilke komponenter i vektoren C vi skal glemme, og hvilke vi skal lade passere.
* Inputporten **inputport** henter oplysninger fra inputvektorerne og de skjulte vektorer og føjer dem til tilstanden.
* Den **outputport** transformerer tilstanden via et lineært lag med *tanh* aktivering og udvælger derefter nogle af dens komponenter ved hjælp af en skjult vektor H<sub>i</sub> for at producere en ny tilstand C<sub>i+1</sub>.

Komponenter i tilstanden C kan betragtes som flag, der kan slås til og fra. Når vi for eksempel støder på et navn som *Alice* i sekvensen, kan vi antage, at det henviser til en kvindelig person, og sætte flaget i tilstanden, der angiver, at sætningen indeholder et navneord i hunkøn. Når vi senere støder på udtryk som *og Tom*, sætter vi flaget, der angiver, at vi har et navneord i flertal. Ved at manipulere tilstanden kan vi således holde styr på de grammatiske egenskaber ved sætningens dele.

> ✅ Denne fremragende artikel er en god ressource til at forstå, hvordan LSTM fungerer indvendigt: [Forstå LSTM-netværk](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) af Christopher Olah.

## Tovejs-RNN'er og RNN'er med flere lag

Vi har gennemgået rekurrente netværk, der arbejder i én retning, fra begyndelsen af en sekvens til slutningen. Det virker naturligt, fordi det minder om den måde, vi læser og lytter til tale på. Men da vi i mange praktiske tilfælde har tilfældig adgang til inputsekvensen, kan det give mening at udføre rekurrent beregning i begge retninger. Sådanne netværk kaldes **tovejs** RNN'er. Når man arbejder med et tovejsnetværk, skal man bruge to skjulte tilstandsvektorer, én for hver retning.

Et rekurrent netværk, uanset om det arbejder i én retning eller begge retninger, indfanger bestemte mønstre i en sekvens og kan gemme dem i en tilstandsvektor eller sende dem videre til outputtet. Ligesom med konvolutionsnetværk kan vi bygge endnu et rekurrent lag oven på det første for at indfange mønstre på højere niveau og bygge videre på de mønstre på lavt niveau, som det første lag udtrak. Dette fører os til begrebet **RNN med flere lag** som består af to eller flere rekurrente netværk, hvor outputtet fra det foregående lag sendes videre til det næste lag som input.

![Billede, der viser en RNN med flere long short term memory-lag](../../../../../translated_images/da/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Billede fra [dette fantastiske indlæg](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) af Fernando López*

## ✍️ Øvelser: indlejringer

Fortsæt med at lære i følgende notesbøger:

* [RNN'er med PyTorch](RNNPyTorch.ipynb)
* [RNN'er med TensorFlow](RNNTF.ipynb)

## Konklusion

I dette afsnit har vi set, at RNN'er kan bruges til sekvensklassifikation, men de kan faktisk håndtere mange flere opgaver, såsom tekstgenerering, maskinoversættelse og meget mere. Vi ser nærmere på disse opgaver i næste afsnit.

## 🚀 Udfordring

Læs noget faglitteratur om LSTM'er, og overvej deres anvendelser:

- [Grid Long Short-Term Memory](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Show, Attend and Tell: Neural Image Caption
Generation with Visual Attention](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Quiz efter undervisningen](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Gennemgang og selvstudium

- [Forstå LSTM-netværk](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) af Christopher Olah.

## [Opgave: notesbøger](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->