# Predtrénované veľké jazykové modely

Vo všetkých našich predchádzajúcich úlohách sme trénovali neurónovú sieť, aby pomocou označeného súboru údajov vykonávala určitú úlohu. Pri veľkých transformačných modeloch, ako je BERT, používame jazykové modelovanie sebadozorovaným spôsobom na vytvorenie jazykového modelu, ktorý sa potom ďalším doménovo špecifickým trénovaním prispôsobí konkrétnej následnej úlohe. Ukázalo sa však, že veľké jazykové modely dokážu riešiť aj mnohé úlohy bez AKÉHOKOĽVEK doménovo špecifického trénovania. Rodina modelov, ktoré to dokážu, sa nazýva **GPT**: Generatívny predtrénovaný transformátor.

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Generovanie textu a perplexita

Myšlienka, že neurónová sieť dokáže vykonávať všeobecné úlohy bez následného trénovania, je predstavená v článku [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . Hlavnou myšlienkou je, že mnohé ďalšie úlohy možno modelovať pomocou **generovania textu**, , pretože rozumieť textu v podstate znamená vedieť ho vytvárať. Keďže sa model trénuje na obrovskom množstve textu, ktoré zahŕňa ľudské poznanie, získa aj znalosti o širokej škále tém.

> Rozumieť textu a vedieť ho vytvárať znamená aj niečo vedieť o svete okolo nás. Ľudia sa tiež do veľkej miery učia čítaním a sieť GPT je v tomto ohľade podobná.

Siete na generovanie textu fungujú tak, že predpovedajú pravdepodobnosť nasledujúceho slova $$P(w_N)$$ Bezpodmienečná pravdepodobnosť nasledujúceho slova sa však rovná frekvencii tohto slova v textovom korpuse. GPT nám dokáže poskytnúť **podmienenú pravdepodobnosť** nasledujúceho slova vzhľadom na predchádzajúce slová: $$P(w_N | w_{n-1}, ..., w_0)$$

> Viac o pravdepodobnostiach sa môžete dočítať v našom učebnom programe [Data Science for Beginners Curriculum](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Kvalitu modelu na generovanie jazyka možno vyjadriť pomocou metriky **perplexita**. Ide o vnútornú metriku, ktorá nám umožňuje merať kvalitu modelu bez použitia súboru údajov špecifického pre konkrétnu úlohu. Vychádza z pojmu *pravdepodobnosť vety* – model priradí vysokú pravdepodobnosť vete, ktorá je pravdepodobne skutočná ((t. j. model nie je **zmätený** touto vetou)) a nízku pravdepodobnosť vetám, ktoré dávajú menší zmysel (napr. *Dokáže to, čo??*). Keď modelu predložíme vety zo skutočného textového korpusu, očakávame, že im priradí vysokú pravdepodobnosť a nízku **perplexitu**. Matematicky je definovaná ako normalizovaná prevrátená hodnota pravdepodobnosti testovacej množiny:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**S generovaním textu môžete experimentovať pomocou nástroja [Write With Transformer, ukážky od Hugging Face, ktorá spúšťa staršie modely GPT-2](https://transformer.huggingface.co/doc/gpt2-large)**. Ide o staršiu ukážku, preto môže byť občas pomalá alebo nedostupná. V tomto editore začnete písať text a stlačením klávesu **[TAB]** sa vám zobrazí niekoľko možností pokračovania. Ak sú príliš krátke alebo s nimi nie ste spokojní, stlačte kláves [TAB] znova a zobrazia sa ďalšie možnosti vrátane dlhších úsekov textu.

## GPT je rodina modelov

GPT nie je jeden model, ale rodina modelov, ktoré vyvinula a natrénovala spoločnosť [OpenAI](https://openai.com). 

Tu sú tri historické príklady. Ukazujú, ako sa táto rodina rozrástla, a nepredstavujú odporúčanie, ktorý model dnes používať:

| [GPT-2](https://openai.com/index/better-language-models/) (predstavený v roku 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (opísaný v roku 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (predstavený v roku 2023) |
| -- | -- | -- |
| Veľký jazykový model založený na transformátore s 1,5 miliardy parametrov, natrénovaný na súbore údajov obsahujúcom 8 miliónov webových stránok. | Autoregresívny jazykový model (predpovedá každé nasledujúce slovo na základe slov, ktoré mu predchádzajú) so 175 miliardami parametrov. | Multimodálny model, ktorý prijíma obrazové a textové vstupy a vytvára textové výstupy. Jeho technická správa neuvádza veľkosť modelu. |

Údaje pochádzajú z odkazovaného oznámenia, článku a správy. Keďže správa o GPT-4 neuvádza jeho veľkosť, všetky počty parametrov GPT-4, s ktorými sa stretnete, považujte za neoverené.

## Spustenie modelu lokálne alebo použitie hostovanej služby

S jazykovým modelom možno pracovať dvoma spôsobmi:

* **Lokálny model**: Model beží na vašom počítači. Vzorový [notebook](GPT-PyTorch.ipynb) v tejto lekcii využíva tento spôsob: stiahne [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), malý otvorený model (s 362 miliónmi parametrov a licenciou Apache-2.0) natrénovaný na predpovedanie nasledujúceho slova v texte, a spustí ho pomocou knižnice Hugging Face `transformers` Knižnica. Pôvodný model GPT od OpenAI („GPT-1“, 2018) je historickým východiskovým bodom, no je príliš malý na to, aby zvládol zadania v notebooku. Nepotrebujete konto Azure, predplatné ani kľúč API.
* **Hostovaný model**: Cloudová služba spúšťa model za vás. V Microsoft Foundry vytvoríte *nasadenie* (pomenovaný koncový bod modelu) vo vlastnom predplatnom Azure a zavoláte ho podľa názvu. Tento spôsob je voliteľný, vyžaduje predplatné Azure a môže byť spoplatnený. Služba vyraďuje modely podľa [zverejneného harmonogramu vyraďovania](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), takže model, o ktorom ste čítali v článku alebo staršom návode, už nemusí byť k dispozícii. Overte si, ktorý model a verziu používa vaše nasadenie a kedy bude vyradené.

Voliteľne môžete spustiť malý model vo svojom počítači pomocou [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)alebo vyskúšať hostované nasadenie prostredníctvom [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Tvorba promptov

Keďže GPT bol natrénovaný na obrovskom množstve údajov, aby rozumel jazyku a kódu, vytvára výstupy na základe vstupov (promptov). Prompty sú vstupy alebo dotazy pre GPT, ktorými sa modelom zadávajú pokyny k úlohám, ktoré majú následne vykonať. Na dosiahnutie želaného výsledku potrebujete čo najúčinnejší prompt, pri ktorého tvorbe treba zvoliť správne slová, formáty, frázy alebo dokonca symboly. Tento postup sa nazýva [tvorba promptov](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Táto dokumentácia](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) obsahuje ďalšie informácie o tvorbe promptov.

## ✍️ Ukážkový notebook: [Experimentovanie s modelom v štýle GPT](GPT-PyTorch.ipynb)

Pokračujte v štúdiu v nasledujúcich notebookoch:

* [Generovanie textu pomocou malého modelu v štýle GPT a knižnice Hugging Face Transformers](GPT-PyTorch.ipynb)

## Záver

Nové všeobecné predtrénované jazykové modely nielen modelujú štruktúru jazyka, ale obsahujú aj obrovské množstvo prirodzeného jazyka. Preto ich možno efektívne používať na riešenie niektorých úloh NLP v režime zero-shot alebo few-shot.

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->