# Velké jazykové modely předtrénované na velkém množství dat

Ve všech našich předchozích úlohách jsme trénovali neuronovou síť k provádění určité úlohy pomocí označené datové sady. U velkých modelů Transformer, jako je BERT, používáme jazykové modelování se samořízeným učením k vytvoření jazykového modelu, který se následně specializuje na konkrétní navazující úlohu dalším trénováním na datech z dané domény. Bylo však prokázáno, že velké jazykové modely dokážou řešit i mnoho úloh bez JAKÉHOKOLI trénování na datech z konkrétní domény. Rodina modelů, které to dokážou, se nazývá **GPT**: Generative Pre-Trained Transformer.

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Generování textu a perplexita

Myšlenka, že neuronová síť dokáže plnit obecné úlohy bez dalšího trénování, je představena v článku [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . Hlavní myšlenkou je, že mnoho dalších úloh lze modelovat pomocí **generování textu**, , protože rozumět textu v podstatě znamená umět ho vytvářet. Jelikož je model trénován na obrovském množství textu, které zahrnuje lidské vědění, získává také znalosti o široké škále témat.

> Rozumět textu a umět ho vytvářet zároveň znamená vědět něco o světě kolem nás. I lidé se do značné míry učí čtením a síť GPT je v tomto ohledu podobná.

Sítě pro generování textu fungují tak, že předpovídají pravděpodobnost následujícího slova $$P(w_N)$$ Nepodmíněná pravděpodobnost následujícího slova se však rovná četnosti tohoto slova v textovém korpusu. GPT nám dokáže poskytnout **podmíněnou pravděpodobnost** následujícího slova na základě předchozích slov: $$P(w_N | w_{n-1}, ..., w_0)$$

> Více informací o pravděpodobnostech najdete v našem [kurikulu datové vědy pro začátečníky](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Kvalitu modelu generujícího jazyk lze vyjádřit pomocí **perplexity**. Jde o vnitřní metriku, která nám umožňuje měřit kvalitu modelu bez datové sady určené pro konkrétní úlohu. Vychází z pojmu *pravděpodobnosti věty* – model přiřazuje vysokou pravděpodobnost větě, která pravděpodobně odpovídá skutečnosti ((tj. model z ní není **zmatený** ))a nízkou pravděpodobnost větám, které dávají menší smysl (např. *Může to dělat co?*). Když modelu předložíme věty ze skutečného textového korpusu, očekáváme, že jim přiřadí vysokou pravděpodobnost a nízkou hodnotu **perplexity**. Matematicky je definována jako normalizovaná převrácená hodnota pravděpodobnosti testovací množiny:
$$
\mathrm{Perplexita}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**S generováním textu můžete experimentovat pomocí nástroje [Write With Transformer, ukázky od Hugging Face, která spouští starší modely GPT-2](https://transformer.huggingface.co/doc/gpt2-large)**. Jde o starší ukázku, takže někdy může být pomalá nebo nedostupná. V tomto editoru začnete psát text a stisknutím **[TAB]** se vám nabídne několik možností pokračování. Pokud jsou příliš krátké nebo s nimi nejste spokojeni, stiskněte [TAB] znovu a zobrazí se další možnosti, včetně delších úseků textu.

## GPT je rodina modelů

GPT není jediný model, ale spíše soubor modelů vyvinutých a trénovaných společností [OpenAI](https://openai.com). 

Zde jsou tři historické příklady. Ukazují, jak se tato rodina rozrůstala; nejde o doporučení, který model používat dnes:

| [GPT-2](https://openai.com/index/better-language-models/) (představený v roce 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (popsaný v roce 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (představený v roce 2023) |
| -- | -- | -- |
| Velký jazykový model založený na architektuře Transformer s 1,5 miliardy parametrů, trénovaný na datové sadě obsahující 8 milionů webových stránek. | Autoregresivní jazykový model (který předpovídá každé další slovo na základě slov, která mu předcházejí) se 175 miliardami parametrů. | Multimodální model, který přijímá obrazové a textové vstupy a vytváří textové výstupy. Technická zpráva neuvádí velikost modelu. |

Údaje pocházejí z odkazovaného oznámení, článku a zprávy. Protože zpráva o GPT-4 neuvádí jeho velikost, považujte jakýkoli uváděný počet parametrů GPT-4 za neověřený.

## Spuštění modelu lokálně nebo volání hostované instance

S jazykovým modelem lze pracovat dvěma způsoby:

* **Lokální model**: Model běží na vašem počítači. Tento [ukázkový notebook](GPT-PyTorch.ipynb) v této lekci používá tento způsob: stáhne [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), malý otevřený model (s 362 miliony parametrů a licencí Apache-2.0,) který je trénovaný k předpovídání dalšího slova v textu, a spustí ho pomocí knihovny Hugging Face `transformers` . Původní GPT od OpenAI („GPT-1“, 2018) je historickým výchozím bodem, ale je příliš malý na to, aby si poradil s pokyny v notebooku. Nepotřebujete účet Azure, předplatné ani klíč API.
* **Hostovaný model**: Cloudová služba spouští model za vás. V Microsoft Foundry vytvoříte *nasazení* (pojmenovaný koncový bod modelu) ve vlastním předplatném Azure a zavoláte ho podle názvu. Tento způsob je volitelný, vyžaduje předplatné Azure a může být zpoplatněn. Služba modely vyřazuje podle [zveřejněného harmonogramu vyřazování](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), takže model, o kterém jste četli v článku nebo starším výukovém materiálu, už nemusí být k dispozici. Ověřte, který model a verzi vaše nasazení používá a kdy bude vyřazen.

Volitelné možnosti: spusťte malý model na svém počítači pomocí [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)nebo vyzkoušejte hostované nasazení pomocí [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Tvorba promptů

GPT byl trénován na obrovském množství dat, aby rozuměl jazyku a kódu, a proto vytváří výstupy v reakci na vstupy (prompty). Prompty jsou vstupy neboli dotazy pro GPT, v nichž se modelům zadávají pokyny k úlohám, které mají následně splnit. Chcete-li dosáhnout požadovaného výsledku, potřebujete co nejúčinnější prompt, který zahrnuje výběr správných slov, formátů, frází nebo dokonce symbolů. Tento přístup se nazývá [tvorba promptů](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Tato dokumentace](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) obsahuje další informace o tvorbě promptů.

## ✍️ Ukázkový notebook: [Experimentování s modelem ve stylu GPT](GPT-PyTorch.ipynb)

Pokračujte ve studiu v následujících noteboocích:

* [Generování textu pomocí malého modelu ve stylu GPT a knihovny Hugging Face Transformers](GPT-PyTorch.ipynb)

## Závěr

Nové obecné jazykové modely předtrénované na velkém množství dat nejen modelují jazykovou strukturu, ale obsahují také obrovské množství přirozeného jazyka. Lze je proto efektivně využívat k řešení některých úloh NLP v režimu zero-shot nebo few-shot.

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->