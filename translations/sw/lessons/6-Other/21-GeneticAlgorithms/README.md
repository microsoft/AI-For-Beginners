# Algoritimu za Kijenetiki

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Algoritimu za Kijenetiki** (AK) zinatokana na **mbinu ya mageuzi** katika akili unde, ambapo kundi la suluhisho yanayowezekana hubadilika ili kutafuta suluhisho zuri. Algoritimu za kijenetiki hazihakikishi matokeo bora kabisa. Mbinu hii ilipendekezwa mwaka 1975 na [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Algoritimu za Kijenetiki zinatokana na mawazo yafuatayo:

* Suluhisho halali za tatizo zinaweza kuwakilishwa kama **jeni**
* **Uvukaji** hutuwezesha kuunganisha suluhisho mbili ili kupata suluhisho jipya halali
* **Uteuzi** hutumika kuchagua suluhisho bora zaidi kwa kutumia **kitendakazi cha ufaafu**
* **Mabadiliko** huanzishwa ili kuvuruga uboreshaji na kutusaidia kutoka kwenye kiwango cha chini cha ndani

Ukitaka kutekeleza Algoritimu ya Kijenetiki, unahitaji yafuatayo:

 * Kutafuta mbinu ya kusimba suluhisho za tatizo letu kwa kutumia **jeni** g&in;&Gamma;
 * Kwenye seti ya jeni &Gamma; tunahitaji kufafanua **kitendakazi cha ufaafu** fit: &Gamma;&rightarrow;**R**. Thamani ndogo za kitendakazi huwakilisha suluhisho bora zaidi.
 * Kufafanua **uvukaji** utaratibu wa kuunganisha jeni mbili ili kupata suluhisho jipya halali, uvukaji: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Kufafanua **mabadiliko** utaratibu wa kubadilisha jeni, mutate: &Gamma;&rightarrow;&Gamma;.

Mara nyingi, uvukaji na mabadiliko ni algoritimuu rahisi kabisa za kudhibiti jeni kama mfuatano wa nambari au vekta za biti.

Utekelezaji mahususi wa algoritimu ya kijenetiki unaweza kutofautiana kulingana na hali, lakini muundo wa jumla ni huu:

1. Chagua kundi la awali G&subset;&Gamma;
2. Chagua kwa nasibu mojawapo ya operesheni zitakazotekelezwa katika hatua hii: uvukaji au mabadiliko
3. **Uvukaji**:
  * Chagua kwa nasibu jeni mbili g<sub>1</sub>, g<sub>2</sub> &in; G
  * Kokotoa uvukaji g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Ikiwa fit(g)<fit(g<sub>1</sub>) au fit(g)<fit(g<sub>2</sub>) - badilisha jeni husika katika kundi kwa kutumia g.
4. **Mabadiliko** - chagua jeni g kwa nasibu&in;G na ubadilishe kwa kutumia mutate(g)
5. Rudia kuanzia hatua ya 2 hadi tupate thamani ndogo ya kutosha ya fit, au hadi kikomo cha idadi ya hatua kifikiwe.

## Kazi za Kawaida

Kazi zinazotatuliwa kwa kawaida kwa kutumia Algoritimu za Kijenetiki ni pamoja na:

1. Uboreshaji wa ratiba
1. Ufungashaji bora zaidi
1. Ukataji bora zaidi
1. Kuharakisha utafutaji kamili

## ✍️ Mazoezi: Algoritimu za Kijenetiki

Endelea kujifunza kwenye madaftari yafuatayo:

Nenda kwenye [daftari hili](Genetic.ipynb) ili kuona mifano miwili ya kutumia Algoritimu za Kijenetiki:

1. Mgawanyo wa haki wa hazina
1. Tatizo la malkia 8

## Hitimisho

Algoritimu za Kijenetiki hutumika kutatua matatizo mengi, yakiwemo matatizo ya usafirishaji na utafutaji. Eneo hili limechochewa na utafiti uliochanganya mada za Saikolojia na Sayansi ya Kompyuta. 

## 🚀 Changamoto

"Algoritimu za kijenetiki ni rahisi kutekeleza, lakini ni vigumu kuelewa tabia yake." [chanzo](https://wikipedia.org/wiki/Genetic_algorithm) Fanya utafiti ili kupata utekelezaji wa algoritimu ya kijenetiki, kwa mfano wa kutatua fumbo la Sudoku, kisha eleza jinsi inavyofanya kazi kwa kutumia mchoro wa jumla au chati ya mtiririko.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Mapitio na Kujisomea

Tazama [video hii nzuri](https://www.youtube.com/watch?v=qv6UVOQ0F44) inayoeleza jinsi kompyuta inavyoweza kujifunza kucheza Super Mario kwa kutumia mitandao ya neva iliyofunzwa kwa algoritimu za kijenetiki. Tutajifunza zaidi kuhusu kompyuta kujifunza kucheza michezo kama hiyo [katika sehemu inayofuata](../22-DeepRL/README.md).

## [Zoezi: Mlinganyo wa Diophantine](Diophantine.ipynb)

Lengo lako ni kutatua kile kinachoitwa **mlinganyo wa Diophantine** - mlinganyo wenye mizizi ya nambari kamili. Kwa mfano, zingatia mlinganyo a+2b+3c+4d=30. Unahitaji kupata mizizi ya nambari kamili inayokidhi mlinganyo huu.

*Zoezi hili limechochewa na [chapisho hili](https://habr.com/post/128704/).*

Vidokezo:

1. Unaweza kuchukulia mizizi kuwa katika kipindi cha [0;30]
1. Kama jeni, fikiria kutumia orodha ya thamani za mizizi

Tumia [Diophantine.ipynb](Diophantine.ipynb) kama sehemu ya kuanzia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->