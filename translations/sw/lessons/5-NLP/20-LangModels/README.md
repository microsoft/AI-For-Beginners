# Miundo Mikubwa ya Lugha Iliyofunzwa Awali

Katika kazi zetu zote zilizotangulia, tulikuwa tukifunza mtandao wa neva kutekeleza kazi fulani kwa kutumia seti ya data yenye lebo. Kwa miundo mikubwa ya transformer, kama vile BERT, tunatumia uundaji wa modeli ya lugha kwa njia ya kujisimamia ili kujenga modeli ya lugha, ambayo kisha hubadilishwa kwa kazi mahususi za baadaye kupitia mafunzo zaidi ya kikoa husika. Hata hivyo, imeonyeshwa kuwa modeli kubwa za lugha zinaweza pia kutatua kazi nyingi bila mafunzo yoyote mahususi ya kikoa. Familia moja ya modeli zinazoweza kufanya hivyo huitwa **GPT**: Generative Pre-Trained Transformer.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Uzalishaji wa Maandishi na Perplexity

Wazo la mtandao wa neva kuweza kutekeleza kazi za jumla bila mafunzo ya baadaye limewasilishwa katika [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . Wazo kuu ni kwamba kazi nyingine nyingi zinaweza kuigwa kwa kutumia **uzalishaji wa maandishi**, kwa sababu kuelewa maandishi kimsingi kunamaanisha kuwa na uwezo wa kuyaandika. Kwa kuwa modeli imefunzwa kwa kiasi kikubwa cha maandishi kinachojumuisha maarifa ya binadamu, pia hupata maarifa kuhusu mada mbalimbali.

> Kuelewa na kuweza kutoa maandishi kunamaanisha pia kujua jambo fulani kuhusu ulimwengu unaotuzunguka. Watu pia hujifunza kwa kusoma kwa kiwango kikubwa, na mtandao wa GPT unafanana na hilo.

Mitandao ya uzalishaji wa maandishi hufanya kazi kwa kutabiri uwezekano wa neno linalofuata $$P(w_N)$$ Hata hivyo, uwezekano usio na masharti wa neno linalofuata ni sawa na marudio ya neno hilo katika mkusanyiko wa maandishi. GPT inaweza kutupa **uwezekano wenye masharti** wa neno linalofuata, kutokana na maneno yaliyotangulia: $$P(w_N | w_{n-1}, ..., w_0)$$

> Unaweza kusoma zaidi kuhusu uwezekano katika [Mtaala wa Sayansi ya Data kwa Wanaoanza](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Ubora wa modeli ya kuzalisha lugha unaweza kufafanuliwa kwa kutumia **perplexity**. Hiki ni kipimo cha ndani kinachotuwezesha kupima ubora wa modeli bila kutumia seti ya data mahususi ya kazi. Kinategemea dhana ya *uwezekano wa sentensi* - modeli huipa sentensi inayowezekana kuwa halisi uwezekano mkubwa (yaani, modeli haishangazwi **perplexed** nayo), na huipa sentensi zisizo na maana sana uwezekano mdogo (kwa mfano, *Je, inaweza kufanya nini?*). Tunapoipa modeli yetu sentensi kutoka kwenye mkusanyiko halisi wa maandishi, tungetarajia ziwe na uwezekano mkubwa na **perplexity**. Kihisabati, hufafanuliwa kama uwezekano wa kinyume wa seti ya majaribio uliosanifishwa:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Unaweza kujaribu uzalishaji wa maandishi kwa kutumia [Write With Transformer, onyesho la Hugging Face linaloendesha modeli za zamani za GPT-2](https://transformer.huggingface.co/doc/gpt2-large)**. Hili ni onyesho la zamani, kwa hivyo linaweza kuwa polepole au lisipatikane wakati mwingine. Katika kihariri hiki, unaanza kuandika maandishi yako, kisha kubonyeza **[TAB]** kutakupa chaguo kadhaa za kukamilisha maandishi. Ikiwa ni mafupi mno, au hukuridhika nayo, bonyeza [TAB] tena, nawe utapata chaguo zaidi, zikiwemo sehemu ndefu zaidi za maandishi.

## GPT ni Familia

GPT si modeli moja tu, bali ni mkusanyiko wa modeli zilizotengenezwa na kufunzwa na [OpenAI](https://openai.com). 

Hii hapa mifano mitatu ya kihistoria. Inaonyesha jinsi familia hii ilivyokua, na si mapendekezo ya modeli ya kutumia leo:

| [GPT-2](https://openai.com/index/better-language-models/) (ilitangazwa mwaka 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (ilielezwa mwaka 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (iliripotiwa mwaka 2023) |
| -- | -- | -- |
| Modeli kubwa ya lugha inayotegemea transformer yenye vigezo bilioni 1.5, iliyofunzwa kwa seti ya data ya kurasa milioni 8 za wavuti. | Modeli ya lugha ya autoregressive (hutabiri kila neno linalofuata kutokana na maneno yaliyotangulia) yenye vigezo bilioni 175. | Modeli ya multimodal inayopokea picha na maandishi kama ingizo na kutoa maandishi. Ripoti yake ya kiufundi haifichui ukubwa wa modeli. |

Takwimu hizi zimetokana na tangazo, makala na ripoti zilizounganishwa. Kwa kuwa ripoti ya GPT-4 haitaji ukubwa, chukulia idadi yoyote ya vigezo utakayoiona ikitajwa kwa GPT-4 kuwa haijathibitishwa.

## Endesha modeli ndani ya kifaa chako au tumia huduma iliyopangishwa

Kuna njia mbili za kutumia modeli ya lugha:

* **Modeli ya ndani**: Modeli huendeshwa kwenye kompyuta yako mwenyewe. Daftari la [mfano](GPT-PyTorch.ipynb) katika somo hili linatumia njia hii: linapakua [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), modeli ndogo huria (vigezo milioni 362, leseni ya Apache-2.0) iliyofunzwa kutabiri neno linalofuata katika maandishi, na kuiendesha kwa kutumia `transformers` maktaba ya Hugging Face. GPT ya awali ya OpenAI ("GPT-1", 2018) ndiyo mwanzo wa kihistoria, lakini ni ndogo mno kuweza kufuata maelekezo ya daftari hili. Huhitaji akaunti ya Azure, usajili wala ufunguo wa API.
* **Modeli iliyopangishwa**: Huduma ya wingu hukuendeshea modeli. Katika Microsoft Foundry, unatengeneza *deployment* (mwisho wa modeli wenye jina) katika usajili wako mwenyewe wa Azure na kuiita kwa jina hilo. Njia hii ni ya hiari, inahitaji usajili wa Azure na inaweza kugharimu pesa. Huduma huondoa modeli kulingana na [ratiba ya uondoaji iliyochapishwa](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), kwa hivyo modeli uliyoisoma kwenye makala au mafunzo ya zamani huenda isipatikane tena. Angalia modeli na toleo linalotumiwa na deployment yako, na tarehe itakapoondolewa.

Mambo ya ziada ya hiari: endesha modeli ndogo kwenye kompyuta yako ukitumia [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md), au jaribu deployment iliyopangishwa kwa kutumia [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Uhandisi wa Maelekezo

Kwa kuwa GPT imefunzwa kwa kiasi kikubwa sana cha data ili kuelewa lugha na msimbo, hutoa matokeo kulingana na maingizo (maelekezo). Maelekezo ni maingizo au maswali yanayotumwa kwa GPT, ambapo mtu huipa modeli maagizo kuhusu kazi zitakazotekelezwa. Ili kupata matokeo unayotaka, unahitaji maelekezo bora zaidi, yanayohusisha kuchagua maneno, miundo, vifungu au hata alama zinazofaa. Mbinu hii huitwa [Uhandisi wa Maelekezo](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Hati hizi](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) zinakupa maelezo zaidi kuhusu uhandisi wa maelekezo.

## ✍️ Daftari la Mfano: [Kujaribu modeli ya mtindo wa GPT](GPT-PyTorch.ipynb)

Endelea kujifunza katika madaftari yafuatayo:

* [Kuzalisha maandishi kwa kutumia modeli ndogo ya mtindo wa GPT na Hugging Face Transformers](GPT-PyTorch.ipynb)

## Hitimisho

Modeli mpya za lugha za jumla zilizofunzwa awali haziigi tu muundo wa lugha, bali pia zina kiasi kikubwa cha lugha asilia. Kwa hiyo, zinaweza kutumika kwa ufanisi kutatua baadhi ya kazi za NLP katika mipangilio ya zero-shot au few-shot.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->