# Tekst repræsenteret som tensorer

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Tekstklassifikation

I den første del af dette afsnit fokuserer vi på opgaven med **tekstklassifikation** . Vi bruger datasættet [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) , som indeholder nyhedsartikler som følgende:

* Kategori: Sci/Tech
* Titel: Firma fra Kentucky vinder bevilling til at studere peptider (AP)
* Brødtekst: AP – Et firma grundlagt af en kemiforsker ved University of Louisville har fået en bevilling til at udvikle...

Vores mål er at klassificere nyhedsartiklen i en af kategorierne ud fra teksten.

## Repræsentation af tekst

Hvis vi vil løse opgaver inden for Natural Language Processing (NLP) med neurale netværk, skal vi finde en måde at repræsentere tekst som tensorer på. Computere repræsenterer allerede teksttegn som tal, der knyttes til skrifttyper på skærmen ved hjælp af kodninger som ASCII eller UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/da/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Billedkilde](https://www.seobility.net/en/wiki/ASCII)

Som mennesker forstår vi, hvad hvert bogstav **repræsenterer**, og hvordan alle tegn tilsammen danner ordene i en sætning. Computere har dog ikke selv denne forståelse, så et neuralt netværk må lære betydningen under træningen.

Derfor kan vi bruge forskellige tilgange til at repræsentere tekst:

* **Tegnniveau-repræsentation**, hvor vi repræsenterer tekst ved at behandle hvert tegn som et tal. Hvis vi har *C* forskellige tegn i vores tekstkorpus, vil ordet *Hello* blive repræsenteret af en tensor på 5 ×*C* . Hvert bogstav svarer til en tensor-kolonne i one-hot-kodning.
* **Ordniveau-repræsentation**, hvor vi opretter et **ordforråd** med alle ordene i vores tekst og derefter repræsenterer ordene ved hjælp af one-hot-kodning. Denne tilgang er på en måde bedre, fordi hvert bogstav i sig selv ikke betyder så meget. Ved at bruge begreber på et højere semantisk niveau – ord – forenkler vi derfor opgaven for det neurale netværk. Men på grund af ordbogens store størrelse skal vi håndtere højdimensionelle, sparsomme tensorer.

Uanset repræsentationen skal vi først omdanne teksten til en sekvens af **tokens**, , hvor hvert token enten er et tegn, et ord eller nogle gange endda en del af et ord. Derefter omdanner vi tokenet til et tal, typisk ved hjælp af et **ordforråd**, , og dette tal kan tilføres et neuralt netværk ved hjælp af one-hot-kodning.

## N-grammer

I naturligt sprog kan ords præcise betydning kun bestemmes ud fra konteksten. For eksempel er betydningen af *neuralt netværk* og *fiskenet* helt forskellig. En måde at tage højde for dette på er at bygge vores model på ordpar og behandle ordpar som separate tokens i ordforrådet. På den måde vil sætningen *Jeg kan godt lide at tage ud at fiske* blive repræsenteret af følgende tokensekvens: *Jeg kan*, *kan godt*, *godt lide*, *lide at*. Problemet med denne tilgang er, at ordbogens størrelse vokser betydeligt, og kombinationer som *tage ud at fiske* og *tage ud at shoppe* repræsenteres af forskellige tokens, som ikke deler nogen semantisk lighed, selvom de har det samme verbum.  

I nogle tilfælde kan vi også overveje at bruge trigrammer – kombinationer af tre ord. Tilgangen kaldes derfor ofte **n-grammer**. Det giver også mening at bruge n-grammer med tegntyperepræsentation; i så fald vil n-grammerne omtrent svare til forskellige stavelser.

## Bag-of-Words og TF/IDF

Når vi løser opgaver som tekstklassifikation, skal vi kunne repræsentere tekst med én vektor af fast størrelse, som vi bruger som input til den afsluttende, fuldt forbundne klassifikator. En af de enkleste måder at gøre det på er at kombinere alle de individuelle ordrepræsentationer, f.eks. ved at lægge dem sammen. Hvis vi lægger one-hot-kodningerne for hvert ord sammen, ender vi med en frekvensvektor, der viser, hvor mange gange hvert ord forekommer i teksten. Denne tekstrepræsentation kaldes **bag-of-words** (BoW).

<img src="../../../../../translated_images/da/bow.3811869cff59368d.webp" width="90%"/>

> Billede af forfatteren

En BoW-repræsentation viser grundlæggende, hvilke ord der forekommer i teksten, og hvor ofte de forekommer, hvilket faktisk kan være en god indikator for, hvad teksten handler om. For eksempel vil en nyhedsartikel om politik sandsynligvis indeholde ord som *præsident* og *land*, , mens en videnskabelig publikation måske indeholder ord som *kollider*, *opdaget*, osv. Ordfrekvenser kan altså i mange tilfælde være en god indikator for tekstens indhold.

Problemet med BoW er, at visse almindelige ord, såsom *og*, *er*, osv., forekommer i de fleste tekster og har de højeste frekvenser, så de ord, der virkelig er vigtige, træder i baggrunden. Vi kan mindske betydningen af disse ord ved at tage højde for, hvor ofte ordene forekommer i hele dokumentsamlingen. Dette er hovedideen bag TF/IDF-tilgangen, som gennemgås mere detaljeret i de notesbøger, der er knyttet til denne lektion.

Ingen af disse tilgange kan dog fuldt ud tage højde for tekstens **semantik** . Vi har brug for mere avancerede neurale netværksmodeller til dette, og dem gennemgår vi senere i dette afsnit.

## ✍️ Øvelser: Tekstrepræsentation

Fortsæt din læring i følgende notesbøger:

* [Tekstrepræsentation med PyTorch](TextRepresentationPyTorch.ipynb)
* [Tekstrepræsentation med TensorFlow](TextRepresentationTF.ipynb)

## Konklusion

Indtil videre har vi gennemgået teknikker, der kan vægte forskellige ord efter deres frekvens. De kan dog ikke repræsentere betydning eller rækkefølge. Som den berømte lingvist J. R. Firth sagde i 1935: »Et ords fulde betydning er altid afhængig af konteksten, og ingen undersøgelse af betydning uden for konteksten kan tages alvorligt.« Senere på kurset lærer vi, hvordan man kan indfange kontekstuelle oplysninger fra tekst ved hjælp af sprogmodellering.

## 🚀 Udfordring

Prøv nogle andre øvelser med bag-of-words og forskellige datamodeller. Du kan måske finde inspiration i denne [Kaggle-konkurrence](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Gennemgang og selvstudium

Øv dine færdigheder med tekstindlejringer og bag-of-words-teknikker på [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Opgave: Notesbøger](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->