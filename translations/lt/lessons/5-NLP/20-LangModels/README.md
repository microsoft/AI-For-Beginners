# Iš anksto apmokyti didieji kalbos modeliai

Atlikdami visas ankstesnes užduotis, mokėme neuroninį tinklą atlikti tam tikrą užduotį naudodami pažymėtą duomenų rinkinį. Naudodami didelius transformerių modelius, tokius kaip BERT, savarankiškai prižiūrimu būdu taikome kalbos modeliavimą ir kuriame kalbos modelį, kuris vėliau pritaikomas konkrečiai tolesnei užduočiai, papildomai mokant jį su konkrečios srities duomenimis. Tačiau įrodyta, kad didieji kalbos modeliai gali atlikti ir daugelį užduočių be JOKIO mokymo konkrečioje srityje. Modelių šeima, galinti tai daryti, vadinama **GPT**: generatyviniu iš anksto apmokytu transformerių modeliu.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Teksto generavimas ir sumišimas

Idėja, kad neuroninis tinklas gali atlikti bendro pobūdžio užduotis be papildomo mokymo, pristatoma straipsnyje [Kalbos modeliai yra neprižiūrimi daugiaprogramiai besimokantieji](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . Pagrindinė mintis – daugelį kitų užduočių galima modeliuoti naudojant **teksto generavimą**, , nes teksto supratimas iš esmės reiškia gebėjimą jį kurti. Kadangi modelis mokomas naudojant didžiulį kiekį tekstų, aprėpiančių žmonijos žinias, jis taip pat sukaupia žinių apie įvairiausias temas.

> Suprasti tekstą ir gebėti jį kurti taip pat reiškia žinoti kai ką apie mus supantį pasaulį. Žmonės taip pat daugiausia mokosi skaitydami, o GPT tinklas šiuo požiūriu panašus.

Teksto generavimo tinklai veikia numatydami kito žodžio tikimybę $$P(w_N)$$ Tačiau besąlyginė kito žodžio tikimybė lygi to žodžio dažniui tekstų korpuse. GPT gali pateikti **sąlyginę tikimybę** kitam žodžiui, atsižvelgiant į ankstesnius žodžius: $$P(w_N | w_{n-1}, ..., w_0)$$

> Daugiau apie tikimybes galite sužinoti mūsų [„Duomenų mokslas pradedantiesiems“ mokymo programoje](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Kalbos generavimo modelio kokybę galima apibrėžti naudojant **sumišimo rodiklį**. Tai vidinė metrika, leidžianti įvertinti modelio kokybę nenaudojant konkrečiai užduočiai skirto duomenų rinkinio. Ji grindžiama *sakinio tikimybės* sąvoka – modelis priskiria didelę tikimybę sakiniui, kuris greičiausiai yra tikras (t. y. modelis dėl jo **nesutrikęs** – ir mažą tikimybę mažiau prasmingiems sakiniams), o mažą tikimybę – mažiau prasmingiems sakiniams (pvz. *Ar jis gali daryti tai?*). Kai modeliui pateikiame sakinius iš tikro tekstų korpuso, tikimės, kad jų tikimybė bus didelė, o **sumišimo rodiklis**. Matematiškai jis apibrėžiamas kaip normalizuota atvirkštinė testavimo aibės tikimybė:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Eksperimentuoti su teksto generavimu galite naudodami [„Write With Transformer“ – „Hugging Face“ demonstracinę programą, kurioje veikia senesni GPT-2 modeliai](https://transformer.huggingface.co/doc/gpt2-large)**. Tai senesnė demonstracinė versija, todėl ji gali veikti lėtai arba kartais būti nepasiekiama. Šiame redaktoriuje pradėkite rašyti tekstą, o paspaudus **[TAB]** bus pasiūlyti keli teksto tęsiniai. Jei jie per trumpi arba jūsų netenkina, paspauskite [TAB] dar kartą – gausite daugiau variantų, įskaitant ir ilgesnius teksto fragmentus.

## GPT modelių šeima

GPT nėra vienas modelis, o „OpenAI“ sukurta ir apmokyta modelių šeima [„OpenAI“](https://openai.com). 

Štai trys istoriniai pavyzdžiai. Jie parodo, kaip plėtėsi ši modelių šeima, tačiau nėra rekomendacijos, kurį modelį naudoti šiandien:

| [GPT-2](https://openai.com/index/better-language-models/) (pristatytas 2019 m.) | [GPT-3](https://arxiv.org/abs/2005.14165) (aprašytas 2020 m.) | [GPT-4](https://arxiv.org/abs/2303.08774) (paskelbtas 2023 m.) |
| -- | -- | -- |
| Didelis transformeriais pagrįstas kalbos modelis, turintis 1,5 mlrd. parametrų ir apmokytas naudojant 8 mln. tinklalapių duomenų rinkinį. | Autoregresinis kalbos modelis (jis numato kiekvieną kitą žodį pagal ankstesnius žodžius) turintis 175 mlrd. parametrų. | Multimodalinis modelis, priimantis vaizdus ir tekstą bei pateikiantis tekstą. Jo techninėje ataskaitoje modelio dydis nenurodytas. |

Šie skaičiai paimti iš susietų pranešimų, straipsnio ir ataskaitos. Kadangi GPT-4 ataskaitoje dydis nenurodytas, bet kokį matomą GPT-4 parametrų skaičių laikykite nepatvirtintu.

## Paleiskite modelį savo kompiuteryje arba naudokitės debesyje įdiegtu modeliu

Su kalbos modeliu galima dirbti dviem būdais:

* **Vietinis modelis**: Modelis veikia jūsų kompiuteryje. Šioje pamokoje pateiktas [pavyzdinis bloknotas](GPT-PyTorch.ipynb) naudoja šį būdą: jis atsisiunčia [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), nedidelį atvirąjį modelį (362 mln. parametrų, „Apache-2.0“ licencija) kuris apmokytas numatyti kitą teksto žodį, ir paleidžia jį naudodamas „Hugging Face“ `transformers` biblioteką. Pradinis „OpenAI“ GPT („GPT-1“, 2018 m.) yra istorinis atskaitos taškas, tačiau jis per mažas, kad galėtų vykdyti bloknoto komandas. Jums nereikia „Azure“ paskyros, prenumeratos ar API rakto.
* **Debesyje veikiantis modelis**: Debesijos paslauga paleidžia modelį už jus. „Microsoft Foundry“ galite sukurti *diegimo egzempliorių* (pavadintą modelio galinį tašką) savo „Azure“ prenumeratoje ir iškviesti jį pagal pavadinimą. Šis būdas pasirenkamas, jam reikia „Azure“ prenumeratos ir jis gali kainuoti. Paslauga nutraukia modelių naudojimą pagal [paskelbtą naudojimo nutraukimo grafiką](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), todėl straipsnyje ar senesnėje mokomojoje medžiagoje aprašytas modelis gali būti nebesiūlomas. Patikrinkite, kurį modelį ir versiją naudoja jūsų diegimo egzempliorius ir kada jo naudojimas bus nutrauktas.

Pasirenkami papildomi variantai: paleiskite nedidelį modelį savo kompiuteryje naudodami [„Foundry Local“](../../X-Extras/X2-FoundryLocal/README.md)arba išbandykite debesyje įdiegtą modelį naudodami [„Microsoft Foundry“.](../../X-Extras/X3-Foundry/README.md).

## Raginimų kūrimas

Kadangi GPT buvo apmokytas naudojant milžiniškus duomenų kiekius, kad suprastų kalbą ir kodą, jis pateikia atsakymus į įvestis (raginius). Raginimai yra GPT įvestys arba užklausos, kuriose pateikiamos instrukcijos, kokias užduotis modelis turi atlikti. Norint gauti pageidaujamą rezultatą, reikia kuo veiksmingesnio raginimo, kuriam parinkti tinkami žodžiai, formatai, frazės ar net simboliai. Šis metodas vadinamas [raginių kūrimu](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Šioje dokumentacijoje](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) rasite daugiau informacijos apie raginimų kūrimą.

## ✍️ Pavyzdinis bloknotas: [Eksperimentai su GPT tipo modeliu](GPT-PyTorch.ipynb)

Toliau mokykitės naudodami šiuos bloknotus:

* [Teksto generavimas naudojant nedidelį GPT tipo modelį ir „Hugging Face Transformers“](GPT-PyTorch.ipynb)

## Išvados

Nauji bendrosios paskirties iš anksto apmokyti kalbos modeliai ne tik modeliuoja kalbos struktūrą, bet ir apima didžiulį natūraliosios kalbos kiekį. Todėl juos galima veiksmingai naudoti kai kurioms NLP užduotims atlikti, kai pateikiama nulis arba vos keli pavyzdžiai.

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->