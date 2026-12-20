# Mga Henetikong Algorithm

## [Pagsusulit bago ang lektyur](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Mga Henetikong Algorithm** (GA) ay nakabatay sa isang **ebolusyonaryong pamamaraan** sa AI, kung saan umuunlad ang isang populasyon ng mga posibleng solusyon upang maghanap ng mahusay na solusyon. Hindi ginagarantiyahan ng mga henetikong algorithm ang pinakamainam na resulta. Iminungkahi ang paraang ito noong 1975 ni [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Nakabatay ang mga henetikong algorithm sa mga sumusunod na ideya:

* Maaaring katawanin ang mga wastong solusyon sa problema bilang **mga gene**
* **Pinahihintulutan ng crossover** na pagsamahin natin ang dalawang solusyon upang makabuo ng bagong wastong solusyon
* **Ginagamit ang seleksiyon** upang pumili ng mas mahusay na mga solusyon gamit ang isang **punsiyon ng fitness**
* **Ipinapasok ang mga mutasyon** upang guluhin ang proseso ng optimisasyon at mailabas tayo sa lokal na minimum

Kung nais mong magpatupad ng Henetikong Algorithm, kailangan mo ang sumusunod:

 * Maghanap ng paraan para i-encode ang mga solusyon sa problema gamit ang **mga gene** g&in;&Gamma;
 * Sa hanay ng mga gene &Gamma; kailangan nating tukuyin ang **punsiyon ng fitness** fit: &Gamma;&rightarrow;**R**. Tumutugma ang mas maliliit na halaga ng punsiyon sa mas mahuhusay na solusyon.
 * Tukuyin ang **crossover** mekanismo para pagsamahin ang dalawang gene upang makakuha ng bagong wastong solusyon, crossover: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Tukuyin ang **mutasyon** mekanismo, mutate: &Gamma;&rightarrow;&Gamma;.

Sa maraming pagkakataon, medyo payak na mga algorithm ang crossover at mutasyon na nagbabago sa mga gene bilang mga numerikong pagkakasunod-sunod o bit vector.

Maaaring mag-iba-iba ang partikular na implementasyon ng henetikong algorithm sa bawat kaso, ngunit ganito ang pangkalahatang estruktura:

1. Pumili ng paunang populasyon G&subset;&Gamma;
2. Pumili nang random ng isa sa mga operasyong isasagawa sa hakbang na ito: crossover o mutasyon
3. **Crossover**:
  * Pumili nang random ng dalawang gene g<sub>1</sub>, g<sub>2</sub> &in; G
  * Kuwentahin ang crossover g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Kung fit(g)<fit(g<sub>1</sub>) o kung fit(g)<fit(g<sub>2</sub>) - palitan ang katumbas na gene sa populasyon ng g.
4. **Mutasyon** - pumili ng random na gene g&in;G at palitan ito ng mutate(g)
5. Ulitin mula sa hakbang 2 hanggang makakuha tayo ng sapat na maliit na halaga ng fit, o hanggang maabot ang limitasyon sa bilang ng mga hakbang.

## Mga Karaniwang Gawain

Kabilang sa mga gawaing karaniwang nilulutas ng mga Henetikong Algorithm ang:

1. Pag-optimize ng iskedyul
1. Pinakamainam na pag-iimpake
1. Pinakamainam na pagputol
1. Pagpapabilis sa lubusang paghahanap

## ✍️ Mga Pagsasanay: Mga Henetikong Algorithm

Ipagpatuloy ang pag-aaral mo sa mga sumusunod na notebook:

Pumunta sa [notebook na ito](Genetic.ipynb) upang makita ang dalawang halimbawa ng paggamit ng mga Henetikong Algorithm:

1. Patas na paghahati ng kayamanan
1. Problema ng 8 Reyna

## Konklusyon

Ginagamit ang mga Henetikong Algorithm upang lutasin ang maraming problema, kabilang ang mga problema sa lohistika at paghahanap. Hinango ang larangang ito sa pananaliksik na nag-ugnay sa mga paksa sa Sikolohiya at Agham Pangkompyuter. 

## 🚀 Hamon

“Madaling ipatupad ang mga henetikong algorithm, ngunit mahirap unawain ang asal ng mga ito.” [pinagmulan](https://wikipedia.org/wiki/Genetic_algorithm) Magsaliksik upang makahanap ng implementasyon ng henetikong algorithm, gaya ng paglutas ng Sudoku, at ipaliwanag kung paano ito gumagana sa pamamagitan ng balangkas o flowchart.

## [Pagsusulit pagkatapos ng lektyur](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Pagbabalik-aral at Sariling Pag-aaral

Panoorin [ang napakagandang bidyong ito](https://www.youtube.com/watch?v=qv6UVOQ0F44) na tumatalakay kung paano matututong maglaro ng Super Mario ang computer gamit ang mga neural network na sinanay sa pamamagitan ng mga henetikong algorithm. Mas marami pa tayong matututuhan tungkol sa pagtuturo sa computer na maglaro ng mga larong tulad nito [sa susunod na seksiyon](../22-DeepRL/README.md).

## [Takdang-Aralin: Diophantine Equation](Diophantine.ipynb)

Layunin mong lutasin ang tinatawag na **Diophantine equation** - isang ekwasyong may mga ugat na integer. Halimbawa, isaalang-alang ang ekwasyong a+2b+3c+4d=30. Kailangan mong hanapin ang mga ugat na integer na tumutupad sa ekwasyong ito.

*Hango ang takdang-araling ito sa [post na ito](https://habr.com/post/128704/).*

Mga pahiwatig:

1. Maaari mong ituring na nasa pagitan ang mga ugat [0;30]
1. Bilang gene, isaalang-alang ang paggamit ng listahan ng mga halaga ng ugat

Gamitin ang [Diophantine.ipynb](Diophantine.ipynb) bilang panimulang punto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->