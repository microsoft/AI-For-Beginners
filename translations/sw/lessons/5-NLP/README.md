# Uchakataji wa Lugha Asilia

![Muhtasari wa kazi za NLP katika mchoro](../../../../translated_images/sw/ai-nlp.b22dcb8ca4707cea.webp)

Katika sehemu hii, tutazingatia kutumia Mitandao ya Neural kushughulikia kazi zinazohusiana na **Uchakataji wa Lugha Asilia (NLP)**. Kuna matatizo mengi ya NLP ambayo tunataka kompyuta ziweze kuyatatua:

* **Uainishaji wa maandishi** ni tatizo la kawaida la uainishaji linalohusu mfuatano wa maandishi. Mifano ni pamoja na kuainisha ujumbe wa barua pepe kuwa taka au si taka, au kuainisha makala kama michezo, biashara, siasa, n.k. Pia, tunapotengeneza roboti za mazungumzo, mara nyingi tunahitaji kuelewa kile ambacho mtumiaji alitaka kusema -- katika hali hii tunashughulikia **uainishaji wa nia**. Mara nyingi, katika uainishaji wa nia tunahitaji kushughulikia kategoria nyingi.
* **Uchanganuzi wa hisia** hubainisha hisia katika maandishi. Hii inaweza kuwa kazi ya uainishaji (kwa mfano, chanya au hasi) au kazi ya urejeshaji (kutabiri alama endelevu). Katika **uchanganuzi wa hisia unaozingatia vipengele** (ABSA), tunahusisha hisia na vipengele tofauti, kwa mfano: *Katika mkahawa huu, nilipenda vyakula, lakini mandhari haikuwa nzuri*.
* **Utambuzi wa Huluki Zilizotajwa** (NER) unahusu tatizo la kutoa huluki fulani kutoka kwenye maandishi. Kwa mfano, tunaweza kuhitaji kuelewa kwamba katika kifungu *Nahitaji kusafiri kwa ndege kwenda Paris kesho* neno *kesho* linarejelea TAREHE, na *Paris* ni MAHALI.  
* **Utoaji wa maneno muhimu** unafanana na NER, lakini tunahitaji kutoa kiotomatiki maneno muhimu kwa maana ya sentensi, bila mafunzo ya awali ya aina mahususi za huluki.
* **Uwekaji wa maandishi katika makundi** unaweza kuwa muhimu tunapotaka kuweka pamoja sentensi zinazofanana, kwa mfano, maombi yanayofanana katika mazungumzo ya usaidizi wa kiufundi.
* **Kujibu maswali** kunamaanisha uwezo wa modeli kujibu swali mahususi. Modeli hupokea kifungu cha maandishi na swali kama viingizo, kisha inahitaji kuonyesha sehemu katika maandishi ilipojibu swali (au, wakati mwingine, kutunga maandishi ya jibu).
* **Uzalishaji wa Maandishi** ni uwezo wa modeli kutunga maandishi mapya. Unaweza kuchukuliwa kuwa kazi ya uainishaji inayotabiri herufi inayofuata/neno kulingana na *kidokezo cha maandishi*. Modeli za hali ya juu za uzalishaji wa maandishi, zinazojulikana kama modeli kubwa za lugha (familia ya GPT ni mfano mmoja, tazama [somo la 20](./20-LangModels/README.md)), zinaweza kutekeleza kazi nyingine za NLP kama vile uainishaji kwa kutumia mbinu inayoitwa [upangaji wa vidokezo](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) au [uhandisi wa vidokezo](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Muhtasari wa maandishi** ni mbinu ya kutumia tunapotaka kompyuta "isome" maandishi marefu na kuyafupisha katika sentensi chache.
* **Tafsiri ya mashine** inaweza kuonekana kama mchanganyiko wa kuelewa maandishi katika lugha moja na kutengeneza maandishi katika lugha nyingine.

Hapo awali, kazi nyingi za NLP zilitatuliwa kwa kutumia mbinu za jadi kama vile sarufi. Kwa mfano, katika tafsiri ya mashine, vichanganuzi vilitumika kubadilisha sentensi ya awali kuwa mti wa sintaksia, kisha miundo ya kisemantiki ya kiwango cha juu ilitolewa ili kuwakilisha maana ya sentensi, na matokeo yalitengenezwa kwa kutegemea maana hiyo na sarufi ya lugha lengwa. Siku hizi, kazi nyingi za NLP hutatuliwa kwa ufanisi zaidi kwa kutumia mitandao ya neural.

> Mbinu nyingi za kawaida za NLP zimetekelezwa katika [Zana ya Uchakataji wa Lugha Asilia (NLTK)](https://www.nltk.org) maktaba ya Python. Kuna kitabu kizuri sana cha [Kitabu cha NLTK](https://www.nltk.org/book/) kinachopatikana mtandaoni kinachoeleza jinsi kazi mbalimbali za NLP zinavyoweza kutatuliwa kwa kutumia NLTK.

Katika kozi yetu, tutazingatia zaidi kutumia Mitandao ya Neural kwa NLP, na tutatumia NLTK inapohitajika.

Tayari tumejifunza kuhusu kutumia mitandao ya neural kushughulikia data za jedwali na picha. Tofauti kuu kati ya aina hizo za data na maandishi ni kwamba maandishi ni mfuatano wenye urefu unaobadilika, ilhali ukubwa wa ingizo katika picha hujulikana mapema. Mitandao ya konvolusheni inaweza kutoa ruwaza kutoka kwa data ya ingizo, lakini ruwaza katika maandishi ni changamano zaidi. Kwa mfano, ukanushi unaweza kutenganishwa na kiima kwa idadi yoyote ya maneno (kwa mfano, *Sipendi machungwa*, ikilinganishwa na *Sipendi yale machungwa makubwa, yenye rangi nyingi na matamu*), na bado yanapaswa kutafsiriwa kama ruwaza moja. Kwa hiyo, ili kushughulikia lugha tunahitaji kuanzisha aina mpya za mitandao ya neural, kama vile *mitandao rejeshi* na *transfoma*.

## Sakinisha Maktaba

Mahitaji ya PyTorch (`requirements-pytorch.txt`) na mahitaji ya TensorFlow (`requirements-tf.txt`) yalisasishwa kwa ajili ya madaftari ya sasa. Hasa:

* Madaftari ya PyTorch hayatumii tena `torchtext`, ambayo [uendelezaji wake umesitishwa](https://docs.pytorch.org/text/stable/). Yanapakia data na kujenga misamiati kwa kutumia `nlpdata.py` msaidizi katika folda ya kila somo, na vekta za GloVe katika daftari la embeddings zinatoka kwa `gensim.downloader`.
* Madaftari ya TensorFlow yanatumia Keras 3 pamoja na matoleo yaliyobainishwa katika [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Faili hii haijaorodhesha Hugging Face Transformers: [Transformers v5 huondoa mfumo wa nyuma wa TensorFlow](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), kwa hiyo daftari la transfoma la TensorFlow hujenga bloku yake ya transfoma na halifanyi urekebishaji mzuri wa modeli za Hugging Face BERT; tumia daftari la PyTorch kwa hilo.
* `tensorflow_text` haina vifurushi vya wheel vya Windows, kwa hiyo husakinishwa kwenye Linux na macOS pekee. Hakuna daftari la TensorFlow linalohitaji hiyo.
* `tensorflow-datasets` huagiza `importlib_resources` lakini huitaja kwa Python ya matoleo yaliyo chini ya 3.9 pekee, kwa hiyo faili hii na mahitaji ya kozi vyote vinaijumuisha. Pia hubainisha PyArrow 25.0.0 ili kudumisha uoanifu na mazingira ya NumPy 1.26 ya kozi. Sasa mahitaji ya folda kuu yanatumia familia ileile ya TensorFlow 2.21; mazingira ya zamani ya TensorFlow 2.17 yanaweza kuwa na mgongano wa protobuf (tazama [troubleshoot.md](../../troubleshoot.md)).
* Daftari la TensorFlow la utambuzi wa huluki zilizotajwa linahitaji faili ya `ner_dataset.csv` kutoka [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), ambayo ni lazima uipakue kwenye folda ya daftari.

Tumia mazingira yaliyotengwa na uangalie vitegemezi vya daftari unalochagua. Mifumo hii miwili ina mahitaji tofauti.

**UTEKELEZAJI-KAMILI:** Mahitaji ya sasa ya TensorFlow yalisakinishwa pamoja na mahitaji ya kozi na Binder katika Docker ya Linux, kwa Python 3.11.18 na 3.12.16, pamoja na NumPy 1.26.4 na SciPy 1.13.1. Kutoka kwenye mzizi wa hazina, `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` ilifaulu ukaguzi wote nane wa nje ya mtandao, ikiwemo maandalizi ya seti ya data, ugawaji wa tokeni, mafunzo na uhifadhi wa modeli.

**UTEKELEZAJI-MWEPUKO:** Matoleo ya awali ya mahitaji haya yalisakinishwa kwenye Python 3.13, ambapo madaftari sita ya TensorFlow Datasets na madaftari saba ya PyTorch yaliendesha hadi kupitia seli sita za kwanza za msimbo.

**HAIJATEKELEZWA:** Madaftari ya NLP hayakuendeshwa tena kikamilifu kwenye mkusanyiko wa sasa wa programu. Baadhi yake hupakua seti za data au modeli zilizofunzwa awali (daftari la embeddings hupakua takriban GB 1.7), jambo linaloweza kuhitaji nafasi kubwa ya diski na ufikiaji wa mtandao.

> Unaweza kujaribu NLP kwa kutumia TensorFlow kwenye [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Maelezo kuhusu msimbo msaidizi wa PyTorch

Wasaidizi wa PyTorch huhifadhi faharasa 0 kwa ajili ya ujazo na faharasa 1 kwa ajili ya maneno yasiyojulikana katika msamiati wa seti yao ya data. Unapotumia msamiati wa nje bila `<unk>`, toa `unk` faharasa kwa `encode` na uhakikishe modeli ina safu ya embedding inayolingana. Hasara ya kila enzi inayoripotiwa ni wastani wa hasara za kundi moja moja zenye uzani wa idadi ya sampuli; hasara zilizojumlishwa hugawanywa kwa idadi ya mifano.

## Onyo kuhusu GPU

Katika sehemu hii, baadhi ya mifano itahusisha mafunzo ya modeli kubwa kiasi.
* **Tumia Kompyuta Inayoweza Kutumia GPU**: Inashauriwa kuendesha madaftari yako kwenye kompyuta inayoweza kutumia GPU ili kupunguza muda wa kusubiri unapofanya kazi na modeli kubwa.
* **Vikomo vya Kumbukumbu ya GPU**: Kuendesha programu kwenye GPU kunaweza kusababisha kumbukumbu ya GPU kuisha, hasa unapofunza modeli kubwa.
* **Matumizi ya Kumbukumbu ya GPU**: Kiasi cha kumbukumbu ya GPU kinachotumika wakati wa mafunzo hutegemea mambo mbalimbali, yakiwemo ukubwa wa kundi dogo.
* **Punguza Ukubwa wa Kundi Dogo**: Ukikumbana na matatizo ya kumbukumbu ya GPU, fikiria kupunguza ukubwa wa kundi dogo katika msimbo wako kama suluhisho linaloweza kusaidia.
* **Kutoa Kumbukumbu ya GPU ya TensorFlow**: Matoleo ya zamani ya TensorFlow huenda yasitoe kumbukumbu ya GPU ipasavyo wakati wa kufunza modeli nyingi ndani ya kernel moja ya Python. Ili kudhibiti matumizi ya kumbukumbu ya GPU kwa ufanisi, unaweza kusanidi TensorFlow itenge kumbukumbu ya GPU inapohitajika tu.
* **Kujumuisha Msimbo**: Ili kusanidi TensorFlow ikuze mgao wa kumbukumbu ya GPU inapohitajika tu, jumuisha msimbo ufuatao katika madaftari yako:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Ikiwa ungependa kujifunza kuhusu NLP kwa mtazamo wa kawaida wa ML, tembelea [mfululizo huu wa masomo](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## Katika Sehemu Hii
Katika sehemu hii tutajifunza kuhusu:

* [Kuwakilisha maandishi kama tenzori](13-TextRep/README.md)
* [Embeddings za Maneno](14-Embeddings/README.md)
* [Uundaji wa Modeli za Lugha](15-LanguageModeling/README.md)
* [Mitandao ya Neural Rejeshi](16-RNN/README.md)
* [Mitandao Zalishi](17-GenerativeNetworks/README.md)
* [Transfoma](18-Transformers/README.md)
* [Utambuzi wa Huluki Zilizotajwa](19-NER/README.md)
* [Modeli Kubwa za Lugha Zilizofunzwa Awali](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->