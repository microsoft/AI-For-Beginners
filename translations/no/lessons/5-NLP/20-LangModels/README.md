# Store forhåndstrente språkmodeller

I alle de foregående oppgavene våre trente vi et nevralt nettverk til å utføre en bestemt oppgave ved hjelp av et merket datasett. Med store transformermodeller, som BERT, bruker vi språkmodellering på en selvveiledet måte for å bygge en språkmodell, som deretter tilpasses en spesifikk nedstrømsoppgave med ytterligere domenespesifikk trening. Det er imidlertid vist at store språkmodeller også kan løse mange oppgaver uten NOEN domenespesifikk trening. En familie av modeller som kan gjøre dette, kalles **GPT**: Generativ forhåndstrent transformator.

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Tekstgenerering og perplexitet

Ideen om at et nevralt nettverk kan utføre generelle oppgaver uten nedstrømstrening, presenteres i artikkelen [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . Hovedideen er at mange andre oppgaver kan modelleres ved hjelp av **tekstgenerering**, fordi det å forstå tekst i bunn og grunn innebærer å kunne produsere den. Fordi modellen er trent på enorme mengder tekst som omfatter menneskelig kunnskap, blir den også kunnskapsrik om et bredt spekter av emner.

> Å forstå og kunne produsere tekst innebærer også å vite noe om verden rundt oss. Folk lærer også i stor grad ved å lese, og GPT-nettverket ligner på dette området.

Nettverk for tekstgenerering fungerer ved å forutsi sannsynligheten for det neste ordet $$P(w_N)$$ Den ubetingede sannsynligheten for det neste ordet er imidlertid lik hyppigheten av dette ordet i tekstkorpuset. GPT kan gi oss **betinget sannsynlighet** for det neste ordet, gitt de foregående ordene: $$P(w_N | w_{n-1}, ..., w_0)$$

> Du kan lese mer om sannsynligheter i pensumet vårt [Data Science for Beginners Curriculum](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Kvaliteten til en språkmodell kan defineres ved hjelp av **perplexitet**. Dette er et iboende mål som lar oss måle modellens kvalitet uten et oppgavespesifikt datasett. Det bygger på begrepet *sannsynligheten til en setning* – modellen tilordner en setning høy sannsynlighet når det er sannsynlig at den er ekte ((dvs. modellen blir ikke **forvirret** av den), og tilordner lav sannsynlighet til setninger som gir mindre mening (f.eks. *Kan den gjøre hva?*). Når vi gir modellen vår setninger fra et ekte tekstkorpus, forventer vi at de har høy sannsynlighet og lav **perplexitet**. Matematisk defineres dette som den normaliserte inverse sannsynligheten for testsettet:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Du kan eksperimentere med tekstgenerering ved hjelp av [Write With Transformer, en Hugging Face-demo som kjører de eldre GPT-2-modellene](https://transformer.huggingface.co/doc/gpt2-large)**. Dette er en eldre demo, så den kan være treg eller utilgjengelig innimellom. I dette redigeringsverktøyet begynner du å skrive teksten din, og når du trykker på **[TAB]** får du flere forslag til fortsettelse. Hvis de er for korte, eller du ikke er fornøyd med dem, trykker du på [TAB] igjen, så får du flere alternativer, inkludert lengre tekstbiter.

## GPT er en modellfamilie

GPT er ikke én enkelt modell, men snarere en samling modeller utviklet og trent av [OpenAI](https://openai.com). 

Her er tre historiske eksempler. De viser hvordan familien har vokst, og er ikke anbefalinger om hvilken modell du bør bruke i dag:

| [GPT-2](https://openai.com/index/better-language-models/) (kunngjort i 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (beskrevet i 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (rapportert i 2023) |
| -- | -- | -- |
| En stor, transformatorbasert språkmodell med 1,5 milliarder parametere, trent på et datasett med 8 millioner nettsider. | En autoregressiv språkmodell (den forutsier hvert neste ord ut fra ordene som kommer før det) med 175 milliarder parametere. | En multimodal modell som tar imot bilde- og tekstinndata og produserer tekstutdata. Den tekniske rapporten oppgir ikke modellstørrelsen. |

Tallene er hentet fra den tilknyttede kunngjøringen, artikkelen og rapporten. Siden GPT-4-rapporten ikke oppgir størrelsen, bør du betrakte alle oppgitte parameterantall for GPT-4 som ubekreftede.

## Kjør en modell lokalt eller bruk en driftet utrulling

Det finnes to måter å arbeide med en språkmodell på:

* **Lokal modell**: Modellen kjører på din egen datamaskin. Den [eksempelnotatboken](GPT-PyTorch.ipynb) i denne leksjonen bruker denne tilnærmingen: den laster ned [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), en liten åpen modell (med 362 millioner parametere og Apache-2.0-lisens) som er trent til å forutsi det neste ordet i en tekst, og kjører den med Hugging Face `transformers` biblioteket. Den opprinnelige OpenAI GPT-modellen («GPT-1», 2018) er det historiske utgangspunktet, men den er for liten til å følge instruksjonene i notatboken. Du trenger ingen Azure-konto, noe abonnement eller API-nøkkel.
* **Driftet modell**: En skytjeneste kjører modellen for deg. I Microsoft Foundry oppretter du en *utrulling* (et modellendepunkt med et navn) i ditt eget Azure-abonnement og kaller den ved navn. Denne tilnærmingen er valgfri, krever et Azure-abonnement og kan koste penger. Tjenesten avvikler modeller i henhold til en [offentliggjort avviklingsplan](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), så en modell du har lest om i en artikkel eller en eldre veiledning, er kanskje ikke lenger tilgjengelig. Sjekk hvilken modell og versjon utrullingen bruker, og når den avvikles.

Valgfrie tillegg: Kjør en liten modell på datamaskinen din med [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md), eller prøv en driftet utrulling med [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Promptutvikling

Fordi GPT er trent på enorme datamengder for å forstå språk og kode, genererer den utdata som svar på inndata (ledetekster). Ledetekster er inndata eller spørringer til GPT der man gir modeller instruksjoner om oppgavene de skal utføre. For å oppnå ønsket resultat trenger du en mest mulig effektiv ledetekst, som innebærer å velge de riktige ordene, formatene, frasene eller til og med symbolene. Denne tilnærmingen kalles [promptutvikling](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Denne dokumentasjonen](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) gir deg mer informasjon om promptutvikling.

## ✍️ Eksempelnotatbok: [Eksperimenter med en GPT-lignende modell](GPT-PyTorch.ipynb)

Fortsett læringen i følgende notatbøker:

* [Generering av tekst med en liten GPT-lignende modell og Hugging Face Transformers](GPT-PyTorch.ipynb)

## Konklusjon

Nye, generelle forhåndstrente språkmodeller modellerer ikke bare språkstruktur, men inneholder også enorme mengder naturlig språk. Derfor kan de brukes effektivt til å løse enkelte NLP-oppgaver i zero-shot- eller few-shot-oppsett.

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->