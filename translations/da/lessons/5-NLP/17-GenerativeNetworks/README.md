# Generative netværk

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Rekurrente neurale netværk (RNN'er) og deres gated cell-varianter, såsom Long Short-Term Memory-celler (LSTM'er) og Gated Recurrent Units (GRU'er) udgør en mekanisme til sprogmodellering, fordi de kan lære rækkefølgen af ord og forudsige det næste ord i en sekvens. Det gør det muligt at bruge RNN'er til **generative opgaver**, såsom almindelig tekstgenerering, maskinoversættelse og endda billedtekstning.

> ✅ Tænk på alle de gange, du har haft glæde af generative opgaver, såsom tekstfuldførelse, mens du skriver. Undersøg dine foretrukne programmer for at finde ud af, om de benytter RNN'er.

I den RNN-arkitektur, vi gennemgik i den foregående enhed, producerede hver RNN-enhed den næste skjulte tilstand som output. Vi kan dog også føje endnu et output til hver rekurrent enhed, så vi kan producere en **sekvens** (som har samme længde som den oprindelige sekvens). Desuden kan vi bruge RNN-enheder, der ikke modtager et input ved hvert trin, men blot tager en indledende tilstandsvektor og derefter producerer en sekvens af output.

Dette giver mulighed for forskellige neurale arkitekturer, som vises på billedet nedenfor:

![Billede, der viser almindelige mønstre for rekurrente neurale netværk.](../../../../../translated_images/da/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Billede fra blogindlægget [Den urimelige effektivitet af rekurrente neurale netværk](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) af [Andrej Karpaty](http://karpathy.github.io/)

* **En-til-en** er et traditionelt neuralt netværk med ét input og ét output
* **En-til-mange** er en generativ arkitektur, der modtager én inputværdi og genererer en sekvens af outputværdier. Hvis vi f.eks. vil træne et netværk til **billedtekstning** der genererer en tekstbeskrivelse af et billede, kan vi bruge et billede som input, sende det gennem et CNN for at få dets skjulte tilstand og derefter lade en rekurrent kæde generere billedteksten ord for ord
* **Mange-til-en** svarer til de RNN-arkitekturer, vi beskrev i den foregående enhed, såsom tekstklassifikation
* **Mange-til-mange**, eller **sekvens-til-sekvens** svarer til opgaver såsom **maskinoversættelse**, hvor den første RNN indsamler al information fra inputsekvensen i den skjulte tilstand, og en anden RNN-kæde udfolder denne tilstand til outputsekvensen.

I denne enhed fokuserer vi på enkle generative modeller, der hjælper os med at generere tekst. For nemheds skyld bruger vi tokenisering på tegnniveau.

Vi træner denne RNN til at generere tekst trin for trin. Ved hvert trin tager vi en sekvens af tegn med længden `nchars`og beder netværket om at generere det næste outputtegn for hvert inputtegn:

![Billede, der viser et eksempel på RNN-generering af ordet 'HELLO'.](../../../../../translated_images/da/rnn-generate.56c54afb52f9781d.webp)

Når vi genererer tekst (under inferens), starter vi med en **prompt**, som sendes gennem RNN-celler for at generere dens mellemliggende tilstand, hvorefter genereringen begynder ud fra denne tilstand. Vi genererer ét tegn ad gangen og sender tilstanden og det genererede tegn videre til en anden RNN-celle for at generere det næste, indtil vi har genereret nok tegn.

<img src="../../../../../translated_images/da/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Billede af forfatteren

## ✍️ Øvelser: Generative netværk

Fortsæt din læring i følgende notesbøger:

* [Generative netværk med PyTorch](GenerativePyTorch.ipynb)
* [Generative netværk med TensorFlow](GenerativeTF.ipynb)

## Blød tekstgenerering og temperatur

Outputtet fra hver RNN-celle er en sandsynlighedsfordeling over tegn. Hvis vi altid vælger tegnet med den højeste sandsynlighed som det næste tegn i den genererede tekst, kan teksten ofte komme til at gentage de samme tegnsekvenser igen og igen, som i dette eksempel:

```
today of the second the company and a second the company ...
```

Hvis vi imidlertid ser på sandsynlighedsfordelingen for det næste tegn, er forskellen mellem nogle af de højeste sandsynligheder måske ikke særlig stor. Ét tegn kan f.eks. have en sandsynlighed på 0,2, et andet 0,19 osv. Når vi f.eks. ser på det næste tegn i sekvensen '*play*', kan det næste tegn lige så godt være et mellemrum som **e** (som i ordet *player*).

Det fører os til den konklusion, at det ikke altid er "retfærdigt" at vælge tegnet med den højeste sandsynlighed, fordi valget af det næsthøjeste tegn stadig kan føre til meningsfuld tekst. Det er bedre at **udtrække stikprøver af** tegn fra den sandsynlighedsfordeling, som netværkets output angiver. Vi kan også bruge en parameter, **temperatur**, som flader sandsynlighedsfordelingen ud, hvis vi vil tilføje mere tilfældighed, eller gør den stejlere, hvis vi vil holde os tættere til tegnene med den højeste sandsynlighed.

Undersøg, hvordan denne bløde tekstgenerering er implementeret i notesbøgerne, der er linket til ovenfor.

## Konklusion

Selvom tekstgenerering kan være nyttig i sig selv, ligger de største fordele i muligheden for at generere tekst med RNN'er ud fra en indledende egenskabsvektor. Tekstgenerering bruges f.eks. som en del af maskinoversættelse (sekvens-til-sekvens, hvor tilstandsvektoren fra *koderen* bruges til at generere eller *afkode* den oversatte besked), eller til at generere en tekstlig beskrivelse af et billede (hvor egenskabsvektoren i så fald kommer fra en CNN-ekstraktor).

## 🚀 Udfordring

Tag nogle lektioner om dette emne på Microsoft Learn

* Tekstgenerering med [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Gennemgang og selvstudium

Her er nogle artikler, der kan udvide din viden

* Forskellige metoder til tekstgenerering med Markov-kæder, LSTM og GPT-2: [blogindlæg](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Eksempel på tekstgenerering i [Keras-dokumentationen](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Opgave](lab/README.md)

Vi har set, hvordan man genererer tekst tegn for tegn. I øvelsen undersøger du tekstgenerering på ordniveau.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->