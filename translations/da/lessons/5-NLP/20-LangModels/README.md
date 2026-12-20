# Forudtrænede store sprogmodeller

I alle vores tidligere opgaver trænede vi et neuralt netværk til at udføre en bestemt opgave ved hjælp af et datasæt med mærkede data. Med store transformermodeller som BERT bruger vi sprogmodellering på selvsuperviseret vis til at opbygge en sprogmodel, som derefter tilpasses en specifik downstream-opgave med yderligere domænespecifik træning. Det er dog blevet påvist, at store sprogmodeller også kan løse mange opgaver uden NOGEN domænespecifik træning. En familie af modeller, der kan gøre dette, kaldes **GPT**: Generativ prætrænet transformer.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Tekstgenerering og perplexitet

Idéen om, at et neuralt netværk kan udføre generelle opgaver uden downstream-træning, præsenteres i [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) -artiklen. Hovedidéen er, at mange andre opgaver kan modelleres ved hjælp af **tekstgenerering**, fordi det at forstå tekst grundlæggende betyder, at man er i stand til at producere den. Fordi modellen er trænet på enorme mængder tekst, der omfatter menneskelig viden, får den også viden om en lang række emner.

> At forstå og være i stand til at producere tekst indebærer også, at man ved noget om verden omkring os. Mennesker lærer også i høj grad ved at læse, og GPT-netværket ligner mennesker på dette punkt.

Tekstgenereringsnetværk fungerer ved at forudsige sandsynligheden for det næste ord $$P(w_N)$$ Den ubetingede sandsynlighed for det næste ord svarer dog til dette ords hyppighed i tekstkorpuset. GPT kan give os **betinget sandsynlighed** for det næste ord givet de foregående ord: $$P(w_N | w_{n-1}, ..., w_0)$$

> Du kan læse mere om sandsynligheder i vores [Data Science for Beginners Curriculum](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Kvaliteten af en sproggenreringsmodel kan defineres ved hjælp af **perplexitet**. Det er et iboende mål, der gør det muligt at måle modellens kvalitet uden et opgavespecifikt datasæt. Det bygger på begrebet *sandsynligheden for en sætning* – modellen tildeler en sætning høj sandsynlighed, hvis den sandsynligvis er ægte ((dvs. modellen er ikke **forvirret** over den)), og tildeler sætninger, der giver mindre mening, lav sandsynlighed (f.eks. *Kan den gøre hvad?*). Når vi giver modellen sætninger fra et ægte tekstkorpus, forventer vi, at de har høj sandsynlighed og lav **perplexitet**. Matematisk defineres det som den normaliserede inverse sandsynlighed for testsættet:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Du kan eksperimentere med tekstgenerering ved hjælp af [Write With Transformer, en Hugging Face-demo, der kører de ældre GPT-2-modeller](https://transformer.huggingface.co/doc/gpt2-large)**. Det er en ældre demo, så den kan være langsom eller utilgængelig indimellem. I denne editor begynder du at skrive din tekst, og når du trykker på **[TAB]** får du flere forslag til fortsættelse. Hvis de er for korte, eller du ikke er tilfreds med dem, skal du trykke på [TAB] igen, så får du flere muligheder, herunder længere tekststykker.

## GPT er en familie

GPT er ikke én enkelt model, men snarere en samling modeller, der er udviklet og trænet af [OpenAI](https://openai.com). 

Her er tre historiske eksempler. De viser, hvordan familien voksede, og er ikke anbefalinger af en model, du bør bruge i dag:

| [GPT-2](https://openai.com/index/better-language-models/) (annonceret i 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (beskrevet i 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (rapporteret i 2023) |
| -- | -- | -- |
| En stor transformerbaseret sprogmodel med 1,5 milliarder parametre, trænet på et datasæt bestående af 8 millioner websider. | En autoregressiv sprogmodel (den forudsiger hvert næste ord ud fra de foregående ord) med 175 milliarder parametre. | En multimodal model, der tager imod billeder og tekst som input og producerer tekst som output. Den tekniske rapport oplyser ikke modellens størrelse. |

Tallene stammer fra den tilknyttede annoncering, artikel og rapport. Da GPT-4-rapporten ikke oplyser modellens størrelse, skal du betragte alle angivelser af antal parametre for GPT-4 som ubekræftede.

## Kør en model lokalt, eller kald en hostet installation

Der er to måder at arbejde med en sprogmodel på:

* **Lokal model**: Modellen kører på din egen computer. Den [eksempelnotesbog](GPT-PyTorch.ipynb) i denne lektion benytter denne fremgangsmåde: Den downloader [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), en lille åben model (med 362 millioner parametre og Apache-2.0-licens,) som er trænet til at forudsige det næste ord i en tekst, og kører den med Hugging Face `transformers` biblioteket. Den oprindelige OpenAI GPT ("GPT-1", 2018) er det historiske udgangspunkt, men den er for lille til at følge notesbogens prompts. Du behøver ikke en Azure-konto, et abonnement eller en API-nøgle.
* **Hostet model**: En cloudtjeneste kører modellen for dig. I Microsoft Foundry opretter du en *udrulning* (et navngivet modelslutpunkt) i dit eget Azure-abonnement og kalder det ved navn. Denne mulighed er frivillig, kræver et Azure-abonnement og kan koste penge. Tjenesten udfaser modeller i henhold til en [offentliggjort udfasningsplan](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), så en model, du læser om i en artikel eller en ældre vejledning, tilbydes muligvis ikke længere. Kontrollér, hvilken model og version din udrulning bruger, og hvornår den udfases.

Valgfrie ekstra muligheder: Kør en lille model på din computer med [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md), eller prøv en hostet udrulning med [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Prompt engineering

GPT er blevet trænet på enorme mængder data for at forstå sprog og kode, og genererer derfor output som svar på input (prompts). Prompts er input eller forespørgsler til GPT, hvor man giver modeller instruktioner om de opgaver, de skal udføre. For at opnå det ønskede resultat skal du udforme den mest effektive prompt ved at vælge de rigtige ord, formater, formuleringer eller endda symboler. Denne tilgang kaldes [prompt engineering](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Denne dokumentation](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) indeholder flere oplysninger om prompt engineering.

## ✍️ Eksempel på notesbog: [Eksperimentér med en GPT-lignende model](GPT-PyTorch.ipynb)

Fortsæt din læring i følgende notesbøger:

* [Generering af tekst med en lille GPT-lignende model og Hugging Face Transformers](GPT-PyTorch.ipynb)

## Konklusion

Nye generelle, forudtrænede sprogmodeller modellerer ikke kun sprogets struktur, men indeholder også enorme mængder naturligt sprog. Derfor kan de bruges effektivt til at løse visse NLP-opgaver i zero-shot- eller few-shot-indstillinger.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->