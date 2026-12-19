# Voorgetrainde grote taalmodellen

Bij al onze eerdere taken trainden we een neuraal netwerk om een bepaalde taak uit te voeren met behulp van een gelabelde dataset. Bij grote transformermodellen, zoals BERT, gebruiken we taalmodellering op een zelfgecontroleerde manier om een taalmodel te bouwen, dat vervolgens met aanvullende domeinspecifieke training wordt gespecialiseerd voor een specifieke downstreamtaak. Er is echter aangetoond dat grote taalmodellen ook veel taken kunnen oplossen zonder ENIGE domeinspecifieke training. Een familie modellen die dat kan, heet **GPT**: Generatieve vooraf getrainde transformer.

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Tekstgeneratie en perplexiteit

Het idee dat een neuraal netwerk algemene taken kan uitvoeren zonder downstreamtraining, wordt gepresenteerd in de [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) -paper. Het belangrijkste idee is dat veel andere taken kunnen worden gemodelleerd met behulp van **tekstgeneratie**, omdat tekst begrijpen in wezen betekent dat je die tekst kunt produceren. Omdat het model is getraind op een enorme hoeveelheid tekst die menselijke kennis omvat, krijgt het ook kennis over een grote verscheidenheid aan onderwerpen.

> Tekst begrijpen en kunnen produceren houdt ook in dat je iets weet over de wereld om ons heen. Mensen leren ook grotendeels door te lezen, en het GPT-netwerk is in dat opzicht vergelijkbaar.

Tekstgeneratienetwerken werken door de kans op het volgende woord te voorspellen $$P(w_N)$$ De onvoorwaardelijke kans op het volgende woord is echter gelijk aan de frequentie van dit woord in het tekstcorpus. GPT kan ons de **conditionele kans** van het volgende woord geven, gegeven de voorgaande woorden: $$P(w_N | w_{n-1}, ..., w_0)$$

> Je kunt meer lezen over kansen in ons [Data Science-curriculum voor beginners](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

De kwaliteit van een tekstgeneratiemodel kan worden bepaald aan de hand van de **perplexiteit**. Dit is een intrinsieke maatstaf waarmee we de kwaliteit van het model kunnen meten zonder een taakspecifieke dataset. De maatstaf is gebaseerd op het begrip *waarschijnlijkheid van een zin* - het model kent een hoge waarschijnlijkheid toe aan een zin die waarschijnlijk echt is ((oftewel het model is er niet **door in verwarring gebracht** ), en kent een lage waarschijnlijkheid toe aan zinnen die minder logisch zijn), en een lage waarschijnlijkheid aan zinnen die minder logisch zijn (bijv. *Kan het doen wat?*). Wanneer we ons model zinnen uit een echt tekstcorpus geven, verwachten we dat ze een hoge waarschijnlijkheid hebben en een lage **perplexiteit**. Wiskundig wordt dit gedefinieerd als de genormaliseerde inverse waarschijnlijkheid van de testset:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Je kunt experimenteren met tekstgeneratie met behulp van [Write With Transformer, een Hugging Face-demo die de oudere GPT-2-modellen uitvoert](https://transformer.huggingface.co/doc/gpt2-large)**. Dit is een oudere demo, dus die kan soms traag of niet beschikbaar zijn. In deze editor begin je met het schrijven van je tekst en druk je op **[TAB]** om verschillende opties voor tekstaanvulling te zien. Zijn ze te kort of ben je er niet tevreden mee? Druk dan opnieuw op [TAB] en je krijgt meer opties, waaronder langere tekstfragmenten.

## GPT is een familie

GPT is niet één model, maar een verzameling modellen die zijn ontwikkeld en getraind door [OpenAI](https://openai.com). 

Hier volgen drie historische voorbeelden. Ze laten zien hoe de familie is gegroeid en zijn geen aanbevelingen voor een model dat je vandaag kunt gebruiken:

| [GPT-2](https://openai.com/index/better-language-models/) (aangekondigd in 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (beschreven in 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (gerapporteerd in 2023) |
| -- | -- | -- |
| Een groot taalmodel op basis van een transformer met 1,5 miljard parameters, getraind op een dataset van 8 miljoen webpagina's. | Een autoregressief taalmodel (het voorspelt elk volgend woord op basis van de voorgaande woorden) met 175 miljard parameters. | Een multimodaal model dat afbeeldingen en tekst als invoer accepteert en tekst als uitvoer produceert. In het technische rapport wordt de modelgrootte niet vermeld. |

De cijfers zijn afkomstig uit de gekoppelde aankondiging, paper en het rapport. Omdat het GPT-4-rapport geen grootte vermeldt, moet je elk aantal parameters dat je voor GPT-4 tegenkomt als onbevestigd beschouwen.

## Een model lokaal uitvoeren of een gehoste implementatie aanroepen

Er zijn twee manieren om met een taalmodel te werken:

* **Lokaal model**: Het model draait op je eigen computer. Het [voorbeeldnotitieblok](GPT-PyTorch.ipynb) in deze les volgt deze aanpak: het downloadt [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), een klein open model (362 miljoen parameters, Apache-2.0-licentie) dat is getraind om het volgende woord van een tekst te voorspellen, en voert het uit met de Hugging Face- `transformers` bibliotheek. De oorspronkelijke GPT van OpenAI ("GPT-1", 2018) is het historische beginpunt, maar het model is te klein om de prompts in het notitieblok te volgen. Je hebt geen Azure-account, abonnement of API-sleutel nodig.
* **Gehost model**: Een cloudservice voert het model voor je uit. In Microsoft Foundry maak je een *implementatie* (een benoemd modeleindpunt) in je eigen Azure-abonnement en roep je die aan met de naam. Deze optie is niet verplicht, vereist een Azure-abonnement en kan geld kosten. De service trekt modellen terug volgens een [gepubliceerd uitfaseringsschema](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), dus een model waarover je in een paper of een oudere tutorial hebt gelezen, wordt mogelijk niet meer aangeboden. Controleer welk model en welke versie je implementatie gebruikt en wanneer die wordt uitgefaseerd.

Optionele extra's: voer een klein model uit op je computer met [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md), of probeer een gehoste implementatie met [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Prompt engineering

Omdat GPT is getraind op enorme hoeveelheden gegevens om taal en code te begrijpen, produceert het uitvoer als reactie op invoer (prompts). Prompts zijn invoer of zoekopdrachten voor GPT waarmee je het model instructies geeft over taken die het vervolgens moet uitvoeren. Om het gewenste resultaat te krijgen, heb je de meest effectieve prompt nodig, waarbij je de juiste woorden, indelingen, zinsdelen of zelfs symbolen kiest. Deze aanpak heet [prompt engineering](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Deze documentatie](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) biedt meer informatie over prompt engineering.

## ✍️ Voorbeeldnotitieblok: [Experimenteren met een GPT-achtig model](GPT-PyTorch.ipynb)

Ga verder met leren in de volgende notitieblokken:

* [Tekst genereren met een klein GPT-achtig model en Hugging Face Transformers](GPT-PyTorch.ipynb)

## Conclusie

Nieuwe algemeen voorgetrainde taalmodellen modelleren niet alleen de taalstructuur, maar bevatten ook enorme hoeveelheden natuurlijke taal. Daardoor kunnen ze effectief worden gebruikt om sommige NLP-taken op te lossen in zero-shot- of few-shotinstellingen.

## [Quiz na afloop van de les](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->