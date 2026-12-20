# Förtränade stora språkmodeller

I alla våra tidigare uppgifter tränade vi ett neuralt nätverk att utföra en viss uppgift med hjälp av ett märkt dataset. Med stora transformermodeller, till exempel BERT, använder vi språkmodellering på ett självövervakat sätt för att skapa en språkmodell, som sedan anpassas till en specifik nedströmsuppgift genom ytterligare domänspecifik träning. Det har dock visats att stora språkmodeller också kan lösa många uppgifter utan NÅGON domänspecifik träning. En familj av modeller som kan göra detta kallas **GPT**: Generative Pre-Trained Transformer.

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Textgenerering och perplexitet

Idén att ett neuralt nätverk kan utföra generella uppgifter utan nedströmsträning presenteras i artikeln [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . Huvudtanken är att många andra uppgifter kan modelleras med hjälp av **textgenerering**, eftersom förståelse av text i grund och botten innebär att kunna producera den. Eftersom modellen tränas på en enorm mängd text som omfattar mänsklig kunskap blir den också kunnig inom en mängd olika ämnen.

> Att förstå och kunna producera text innebär också att känna till något om världen omkring oss. Människor lär sig också till stor del genom att läsa, och GPT-nätverket liknar oss i det avseendet.

Textgenereringsnätverk fungerar genom att förutsäga sannolikheten för nästa ord $$P(w_N)$$ Den obetingade sannolikheten för nästa ord är dock lika med hur ofta ordet förekommer i textkorpusen. GPT kan ge oss **den betingade sannolikheten** för nästa ord, givet de föregående orden: $$P(w_N | w_{n-1}, ..., w_0)$$

> Du kan läsa mer om sannolikheter i vår kursplan [Data Science for Beginners Curriculum](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Kvaliteten hos en textgenererande modell kan definieras med hjälp av **perplexitet**. Det är ett internt mått som gör att vi kan mäta modellens kvalitet utan ett uppgiftsspecifikt dataset. Det bygger på begreppet *en menings sannolikhet* – modellen tilldelar en mening som sannolikt är verklig en hög sannolikhet ((dvs. modellen är inte **förbryllad** av den), och tilldelar meningar som verkar mindre rimliga en låg sannolikhet (t.ex. *Kan det gör vad?*). När vi ger modellen meningar från en verklig textkorpus förväntar vi oss att de har hög sannolikhet och låg **perplexitet**. Matematiskt definieras den som den normaliserade inversa sannolikheten för testmängden:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\över P(W_1,...,W_N)}
$$ 

**Du kan experimentera med textgenerering med hjälp av [Write With Transformer, en Hugging Face-demo som kör de äldre GPT-2-modellerna](https://transformer.huggingface.co/doc/gpt2-large)**. Det är en äldre demo, så den kan vara långsam eller otillgänglig ibland. I den här redigeraren börjar du skriva text och trycker på **[TAB]** för att få flera förslag på fortsättningar. Om de är för korta eller inte passar dig trycker du på [TAB] igen, så får du fler alternativ, inklusive längre textstycken.

## GPT är en modellfamilj

GPT är inte en enskild modell, utan snarare en samling modeller som utvecklats och tränats av [OpenAI](https://openai.com). 

Här är tre historiska exempel. De visar hur modellfamiljen växte, och är inte rekommendationer om vilken modell du bör använda i dag:

| [GPT-2](https://openai.com/index/better-language-models/) (presenterad 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (beskriven 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (rapporterad 2023) |
| -- | -- | -- |
| En stor transformerbaserad språkmodell med 1,5 miljarder parametrar, tränad på ett dataset med 8 miljoner webbsidor. | En autoregressiv språkmodell (den förutsäger varje nästa ord utifrån orden som kommer före det) med 175 miljarder parametrar. | En multimodal modell som tar emot bilder och text som indata och ger text som utdata. Den tekniska rapporten anger inte modellens storlek. |

Uppgifterna kommer från det länkade tillkännagivandet, den länkade artikeln och rapporten. Eftersom GPT-4-rapporten inte anger någon storlek bör du betrakta alla angivna antal parametrar för GPT-4 som obekräftade.

## Kör en modell lokalt eller anropa en driftsatt modell som värdtjänst

Det finns två sätt att arbeta med en språkmodell:

* **Lokal modell**: Modellen körs på din egen dator. Den [exempeldatorbok](GPT-PyTorch.ipynb) i den här lektionen använder detta alternativ: den hämtar [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), en liten öppen modell (med 362 miljoner parametrar och Apache-2.0-licens) som tränats för att förutsäga nästa ord i en text och kör den med Hugging Face `transformers` biblioteket. Den ursprungliga OpenAI GPT-modellen (”GPT-1”, 2018) är den historiska utgångspunkten, men den är för liten för att fungera med anvisningarna i datorboken. Du behöver inget Azure-konto, ingen prenumeration och ingen API-nyckel.
* **Värdtjänstmodell**: En molntjänst kör modellen åt dig. I Microsoft Foundry skapar du en *distribution* (en namngiven modellslutpunkt) i din egen Azure-prenumeration och anropar den med namn. Det här alternativet är frivilligt, kräver en Azure-prenumeration och kan kosta pengar. Tjänsten avvecklar modeller enligt ett [publicerat avvecklingsschema](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), så en modell som du läst om i en artikel eller en äldre handledning kanske inte längre erbjuds. Kontrollera vilken modell och version distributionen använder och när den avvecklas.

Valfria tillägg: kör en liten modell på datorn med [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md), eller prova en driftsatt modell som värdtjänst med [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Promptutformning

Eftersom GPT har tränats på enorma datamängder för att förstå språk och kod ger den resultat som svar på indata (promptar). Promptar är indata eller frågor till GPT, där man ger modellen anvisningar om uppgifter som den sedan ska utföra. För att få önskat resultat behöver du formulera en så effektiv prompt som möjligt, vilket innebär att välja rätt ord, format, fraser eller till och med symboler. Den här metoden kallas [promptutformning](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Den här dokumentationen](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) ger dig mer information om promptutformning.

## ✍️ Exempeldatorbok: [Experimentera med en GPT-liknande modell](GPT-PyTorch.ipynb)

Fortsätt lärandet med följande datorböcker:

* [Generera text med en liten GPT-liknande modell och Hugging Face Transformers](GPT-PyTorch.ipynb)

## Sammanfattning

Nya generella förtränade språkmodeller modellerar inte bara språkets struktur, utan innehåller också enorma mängder naturligt språk. Därför kan de användas effektivt för att lösa vissa NLP-uppgifter med noll- eller fåexempelsinlärning.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->