# Uundaji wa Modeli ya Lugha

Vipachiko vya kisemantiki, kama Word2Vec na GloVe, kwa hakika ni hatua ya kwanza kuelekea **uundaji wa modeli ya lugha** - kuunda modeli ambazo kwa namna fulani *zinaelewa* (au *kuwakilisha*) asili ya lugha.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Wazo kuu la uundaji wa modeli za lugha ni kuzifunza kwa kutumia seti za data zisizo na lebo kwa njia isiyosimamiwa. Hili ni muhimu kwa sababu tuna kiasi kikubwa cha maandishi yasiyo na lebo, huku kiasi cha maandishi yenye lebo kikiwa na kikomo kutokana na juhudi tunazoweza kutumia kuweka lebo. Mara nyingi, tunaweza kuunda modeli za lugha zinazoweza **kutabiri maneno yanayokosekana** katika maandishi, kwa sababu ni rahisi kuficha neno lolote la nasibu katika maandishi na kulitumia kama sampuli ya mafunzo.

## Kufunza Vipachiko

Katika mifano yetu ya awali, tulitumia vipachiko vya kisemantiki vilivyofunzwa awali, lakini inafurahisha kuona jinsi vipachiko hivyo vinavyoweza kufunzwa. Kuna mawazo kadhaa yanayoweza kutumiwa:

* **N-Gram** uundaji wa modeli ya lugha, ambapo tunatabiri tokeni kwa kuangalia tokeni N zilizotangulia (N-gramu)
* **Mfuko Endelevu wa Maneno** (CBoW), ambapo tunatabiri tokeni ya katikati $W_0$ katika mfuatano wa tokeni $W_{-N}$, ..., $W_N$.
* **Skip-gram**, ambapo tunatabiri seti ya tokeni jirani {$W_{-N},\nukta, W_{-1}, W_1,\nukta, W_N$} kutoka kwa tokeni ya katikati $W_0$.

![picha kutoka kwenye makala kuhusu kubadilisha maneno kuwa vekta](../../../../../translated_images/sw/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Picha kutoka [makala haya](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Daftari za Mifano: Kufunza modeli ya CBoW

Endelea kujifunza kwa kutumia daftari zifuatazo:

* [Kufunza CBoW Word2Vec kwa TensorFlow](CBoW-TF.ipynb)
* [Kufunza CBoW Word2Vec kwa PyTorch](CBoW-PyTorch.ipynb)

## Kufunza Word2Vec na FastText kwa Gensim

Baada ya kuandika mwenyewe msimbo wa mzunguko wa mafunzo, jaribu maktaba inayokushughulikia mzunguko huo. [Kufunza Word2Vec na FastText kwa Gensim](Embeddings-Gensim.ipynb), iliyochangiwa awali na @pravin-python, hufunza vipachiko vya CBoW, skip-gram na FastText kwa kutumia AG News. Inachunguza maneno yanayofanana, huonyesha vekta kwa taswira, huzihifadhi na kuzipakia tena, na kulinganisha vipachiko vilivyogandishwa na vilivyoboreshwa kwa mafunzo zaidi katika kiainishaji cha habari.

Tumia Python 3.11 au 3.12 pamoja na Gensim 4.4.0. Sakinisha faili ya [vitegemezi](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) ya daftari hili katika mazingira tofauti; faili hiyo hutumia NumPy 1.26.4 na SciPy 1.17.1 pamoja. Uendeshaji kamili kwa CPU katika Linux Docker mnamo 2026-12-12 ulichukua sekunde 143 kwa Python 3.11.18 na sekunde 151 kwa Python 3.12.16, kwa kikomo cha CPU nne na mipangilio chaguomsingi ya data na mafunzo. Haya ni matokeo ya vipimo, si vikomo vya muda; kompyuta nyingine zinaweza kuchukua muda zaidi. Daftari linaeleza jinsi linavyoshughulikia makala yasiyo na maneno yanayotambulika.

## Hitimisho

Katika somo lililopita tuliona kuwa vipachiko vya maneno hufanya kazi kama uchawi! Sasa tunajua kuwa kufunza vipachiko vya maneno si kazi ngumu sana, na tunapaswa kuweza kufunza vipachiko vyetu vya maneno kwa maandishi maalum ya kikoa inapohitajika. 

## [Jaribio baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Mapitio na Kujisomea

* [Mafunzo rasmi ya PyTorch kuhusu uundaji wa modeli za lugha](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Mafunzo rasmi ya TensorFlow kuhusu kufunza modeli ya Word2Vec](https://www.TensorFlow.org/tutorials/text/word2vec).
* Tazama [nyaraka za Gensim Word2Vec](https://radimrehurek.com/gensim/models/word2vec.html) kwa vigezo vya mafunzo vya maktaba hiyo.

## 🚀 [Jukumu: Kufunza Modeli ya Skip-Gram](lab/README.md)

Katika maabara, tunakupa changamoto ya kurekebisha msimbo wa somo hili ili kufunza modeli ya skip-gram badala ya CBoW. [Soma maelezo](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->