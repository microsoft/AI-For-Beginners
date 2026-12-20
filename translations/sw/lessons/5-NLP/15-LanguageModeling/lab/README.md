# Kufunza Modeli ya Skip-Gram

Kazi ya Maabara kutoka [Mtaala wa AI kwa Wanaoanza](https://github.com/microsoft/ai-for-beginners).

## Kazi

Katika maabara hii, tunakupa changamoto ya kufunza modeli ya Word2Vec kwa kutumia mbinu ya Skip-Gram. Funza mtandao wenye embedding ili kutabiri maneno jirani katika dirisha la Skip-Gram lenye upana wa $N$-tokeni. Unaweza kutumia [msimbo kutoka somo hili](../CBoW-TF.ipynb), na kuurekebisha kidogo.

## Seti ya Data

Unaweza kutumia kitabu chochote. Unaweza kupata maandishi mengi yasiyolipishwa kwenye [Project Gutenberg](https://www.gutenberg.org/), kwa mfano, hapa kuna kiungo cha moja kwa moja cha [Matukio ya Alice huko Wonderland](https://www.gutenberg.org/files/11/11-0.txt)) cha Lewis Carroll. Au unaweza kutumia tamthilia za Shakespeare, ambazo unaweza kupata kwa kutumia msimbo ufuatao:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Chunguza!

Ikiwa una muda na ungependa kuzama zaidi katika mada hii, jaribu kuchunguza mambo kadhaa:

* Ukubwa wa embedding huathirije matokeo?
* Mitindo tofauti ya maandishi huathirije matokeo?
* Chagua aina kadhaa za maneno tofauti sana pamoja na visawe vyake, pata vielelezo vyake vya vekta, tumia PCA kupunguza vipimo hadi 2, na uyachore katika nafasi ya 2D. Je, unaona mifumo yoyote?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->