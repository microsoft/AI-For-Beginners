# Embeddings

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Tulipofundisha viainishaji kulingana na BoW au TF/IDF, tulitumia vekta za maneno zenye vipimo vingi, zenye urefu wa `vocab_size`, na tulibadilisha waziwazi kutoka kwenye vekta za uwakilishaji wa nafasi zenye vipimo vichache hadi kwenye uwakilishaji wa sparse wa one-hot. Hata hivyo, uwakilishaji huu wa one-hot hautumii kumbukumbu kwa ufanisi. Zaidi ya hayo, kila neno hushughulikiwa kivyake, yaani, vekta zilizosimbwa kwa one-hot hazionyeshi mfanano wowote wa kisemantiki kati ya maneno.

Wazo la **embedding** ni kuwakilisha maneno kwa kutumia vekta zenye vipimo vichache na zilizojaa, ambazo kwa namna fulani huakisi maana ya kisemantiki ya neno. Baadaye tutajadili jinsi ya kuunda embeddings za maneno zenye maana, lakini kwa sasa tufikirie embeddings kama njia ya kupunguza vipimo vya vekta ya neno.

Kwa hiyo, safu ya embedding huchukua neno kama ingizo, na kutoa vekta ya matokeo yenye ukubwa uliobainishwa `embedding_size`. Kwa namna fulani, inafanana sana na safu ya `Linear` , lakini badala ya kuchukua vekta iliyosimbwa kwa one-hot, itaweza kuchukua nambari ya neno kama ingizo, hivyo kutuwezesha kuepuka kuunda vekta kubwa zilizosimbwa kwa one-hot.

Kwa kutumia safu ya embedding kama safu ya kwanza katika mtandao wetu wa kiainishaji, tunaweza kubadili kutoka kwenye bag-of-words hadi kwenye modeli ya **embedding bag** , ambapo kwanza tunabadilisha kila neno katika maandishi yetu kuwa embedding inayolingana, kisha tunakokotoa kitendakazi cha jumla juu ya embeddings hizo zote, kama vile `sum`, `average` au `max`.  

![Picha inayoonyesha kiainishaji cha embedding cha maneno matano ya mfuatano.](../../../../../translated_images/sw/embedding-classifier-example.b77f021a7ee67eee.webp)

> Picha na mwandishi

## ✍️ Mazoezi: Embeddings

Endelea kujifunza kwenye madaftari yafuatayo:
* [Embeddings kwa kutumia PyTorch](EmbeddingsPyTorch.ipynb)
* [Embeddings kwa kutumia TensorFlow](EmbeddingsTF.ipynb)

## Embeddings za Kisemantiki: Word2Vec

Ingawa safu ya embedding ilijifunza kupangia maneno uwakilishaji wa vekta, uwakilishaji huu haukuwa na maana nyingi za kisemantiki. Ingekuwa vyema kujifunza uwakilishaji wa vekta ambao maneno yanayofanana au visawe vyake vinawakilishwa na vekta zilizo karibu katika kipimo fulani cha umbali wa vekta (k.m. umbali wa Euclidean).

Ili kufanya hivyo, tunahitaji kufundisha awali modeli yetu ya embedding kwa kutumia mkusanyiko mkubwa wa maandishi kwa njia maalumu. Njia moja ya kufundisha embeddings za kisemantiki inaitwa [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Inategemea usanifu mkuu miwili inayotumiwa kutoa uwakilishaji uliosambazwa wa maneno:

 - **Bag-of-words endelevu** (CBoW) — katika usanifu huu, tunafundisha modeli kutabiri neno kutokana na muktadha unaolizunguka. Tukipewa ngram $(W_{-2},W_{-1},W_0,W_1,W_2)$, lengo la modeli ni kutabiri $W_0$ kutokana na $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** hubadilisha kazi ya CBoW: hutumia neno la sasa kutabiri maneno katika muktadha unaolizunguka.

CBoW ni ya haraka zaidi, huku skip-gram ikiwa ya polepole zaidi lakini ikiwakilisha vyema zaidi maneno yasiyotokea mara nyingi.

![Picha inayoonyesha algoriti za CBoW na Skip-Gram za kubadilisha maneno kuwa vekta.](../../../../../translated_images/sw/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Picha kutoka [makala haya](https://arxiv.org/pdf/1301.3781.pdf)

Embeddings za Word2Vec zilizofundishwa awali (pamoja na modeli nyingine zinazofanana, kama vile GloVe) pia zinaweza kutumika badala ya safu ya embedding katika mitandao ya neva. Hata hivyo, tunahitaji kushughulikia misamiati, kwa sababu msamiati uliotumika kufundisha awali Word2Vec/na GloVe huenda ukatofautiana na msamiati katika mkusanyiko wetu wa maandishi. Tazama Madaftari yaliyo hapo juu ili kuona jinsi tatizo hili linavyoweza kutatuliwa.

## Embeddings za Kimuktadha

Kizuizi kimoja muhimu cha uwakilishaji wa jadi wa embeddings zilizofundishwa awali, kama vile Word2Vec, ni tatizo la kutofautisha maana za neno. Ingawa embeddings zilizofundishwa awali zinaweza kunasa baadhi ya maana za maneno katika muktadha, kila maana inayowezekana ya neno husimbwa katika embedding ileile. Hili linaweza kusababisha matatizo katika modeli za hatua zinazofuata, kwa kuwa maneno mengi kama neno 'play' huwa na maana tofauti kulingana na muktadha yanapotumika.

Kwa mfano, neno 'play' lina maana tofauti kabisa katika sentensi hizi mbili:

- Nilienda kutazama **tamthilia** ukumbini.
- John anataka **kucheza** na marafiki zake.

Embeddings zilizofundishwa awali hapo juu zinawakilisha maana hizi mbili za neno 'play' katika embedding ileile. Ili kuondokana na kizuizi hiki, tunahitaji kuunda embeddings kulingana na **modeli ya lugha**, ambayo hufundishwa kwa mkusanyiko mkubwa wa maandishi, na *inayojua* jinsi maneno yanavyoweza kuunganishwa katika miktadha tofauti. Kujadili embeddings za kimuktadha hakumo katika upeo wa mafunzo haya, lakini tutazirejelea tutakapozungumzia modeli za lugha baadaye katika kozi.

## Hitimisho

Katika somo hili, umejifunza jinsi ya kuunda na kutumia safu za embedding katika TensorFlow na Pytorch ili kuakisi vyema zaidi maana za kisemantiki za maneno.

## 🚀 Changamoto

Word2Vec imetumika katika matumizi ya kuvutia, yakiwemo kutunga mashairi na maneno ya nyimbo. Tazama [makala haya](https://www.politetype.com/blog/word2vec-color-poems) yanayoeleza jinsi mwandishi alivyotumia Word2Vec kutunga mashairi. Pia tazama [video hii ya Dan Shiffmann](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) ili ujifunze maelezo tofauti ya mbinu hii. Kisha jaribu kutumia mbinu hizi kwenye mkusanyiko wako wa maandishi, labda uliopatikana Kaggle.

## Ziada ya Hiari: Linganisha Embeddings kwenye Kompyuta Yako

Ikiwa ungependa kuona modeli ya kisasa ya embedding ikilinganishwa na bag of words ya kawaida, jaribu maabara ya hiari ya [Linganisha Embeddings kwa kutumia Modeli ya Ndani](../../X-Extras/X4-Embeddings/README.md) . Huendesha modeli ndogo kwa kutumia Foundry Local kwenye kompyuta yako, haihitaji akaunti wala ufunguo, na hupakua takriban MB 495 tu ikiwa utakubali. Hakuna sehemu nyingine ya kozi inayotegemea maabara hii.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Marudio na Kujisomea

Soma makala hii kuhusu Word2Vec: [Ukadiriaji Bora wa Uwakilishaji wa Maneno katika Nafasi ya Vekta](https://arxiv.org/pdf/1301.3781.pdf)

## [Kazi: Madaftari](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->