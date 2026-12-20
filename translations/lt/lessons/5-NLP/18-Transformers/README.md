# Dėmesio mechanizmai ir transformatoriai

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Viena svarbiausių NLP srities problemų yra **mašininis vertimas**, esminė užduotis, kuria grindžiami tokie įrankiai kaip „Google Translate“. Šiame skyriuje daugiausia dėmesio skirsime mašininiam vertimui arba, plačiau, bet kuriai *sekos į seką* užduočiai (dar vadinamai **sakinių transdukcija**).

Naudojant RNN, sekos į seką modelis įgyvendinamas dviem pasikartojančiaisiais tinklais: vienas tinklas – **koduotuvas**, sutraukia įvesties seką į paslėptąją būseną, o kitas tinklas – **dekoderis**, išskleidžia šią paslėptąją būseną į išverstą rezultatą. Šis metodas turi keletą problemų:

* Koduotuvo tinklo galutinė būsena sunkiai išlaiko sakinio pradžią, todėl modelio kokybė ilguose sakiniuose būna prasta
* Visi sekos žodžiai rezultatui daro vienodą poveikį. Tačiau iš tikrųjų tam tikri įvesties sekos žodžiai dažnai turi didesnę įtaką nuosekliems išvesties elementams nei kiti.

**Dėmesio mechanizmai** suteikia galimybę įvertinti kiekvieno įvesties vektoriaus kontekstinę įtaką kiekvienai RNN išvesties prognozei. Jie įgyvendinami sukuriant trumpuosius ryšius tarp įvesties RNN tarpinių būsenų ir išvesties RNN. Taip generuodami išvesties simbolį y<sub>t</sub>atsižvelgsime į visas įvesties paslėptąsias būsenas h<sub>i</sub>su skirtingais svorio koeficientais &alpha;<sub>t,i</sub>.

![Vaizdas, kuriame pavaizduotas koduotuvo//dekoderio modelis su adityviojo dėmesio sluoksniu](../../../../../translated_images/lt/encoder-decoder-attention.7a726296894fb567.webp)

> Koduotuvo ir dekoderio modelis su adityviojo dėmesio mechanizmu, pateiktas [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), cituojamas iš [šio tinklaraščio įrašo](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Dėmesio matrica {&alpha;<sub>i,j</sub>} parodo, kiek tam tikri įvesties žodžiai prisideda generuojant konkretų išvesties sekos žodį. Toliau pateikiamas tokios matricos pavyzdys:

![Pavyzdinis lygiavimas, rastas naudojant RNNsearch-50, iš Bahdanau darbo – arviz.org](../../../../../translated_images/lt/bahdanau-fig3.09ba2d37f202a6af.webp)

> Paveikslas iš darbo [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (3 pav.)

Dėmesio mechanizmai yra vienas svarbiausių veiksnių, lemiančių dabartinį arba beveik dabartinį pažangiausių NLP metodų lygį. Tačiau pridėjus dėmesio mechanizmą modelio parametrų skaičius gerokai išauga, todėl RNN sunku plėsti. Vienas pagrindinių RNN plėtimo apribojimų yra tas, kad dėl pasikartojančios modelių prigimties sudėtinga apdorojimą grupuoti ir mokymą lygiagretinti. RNN kiekvienas sekos elementas turi būti apdorojamas eilės tvarka, todėl jo apdorojimo negalima lengvai lygiagretinti.

![Koduotuvas skaito kinų rašmenis, o dekoderis išveda anglišką frazę „Knowledge is power“.](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Paveikslas iš [„Google“ tinklaraščio](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Dėmesio mechanizmų pritaikymas kartu su šiuo apribojimu paskatino sukurti šiandien žinomus ir naudojamus transformerių modelius – nuo BERT (2018) iki GPT šeimos didžiųjų kalbos modelių.

## Transformerių modeliai

Viena pagrindinių transformerių idėjų – išvengti RNN nuoseklaus veikimo ir sukurti modelį, kurio mokymą būtų galima lygiagretinti. Tai pasiekiama įgyvendinant dvi idėjas:

* pozicinį kodavimą
* vietoj RNN naudojamas savidėmesio mechanizmas šablonams atpažinti (arba CNN) (todėl transformerius pristatančio straipsnio pavadinimas yra *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Pozicinis kodavimas/Įterpinys

Pozicinio kodavimo idėja yra tokia. 
1. Naudojant RNN, santykinę tokenų poziciją nurodo žingsnių skaičius, todėl jos nereikia aiškiai pateikti. 
2. Tačiau perėję prie dėmesio mechanizmo turime žinoti santykines tokenų pozicijas sekoje. 
3. Norėdami gauti pozicinį kodavimą, prie tokenų sekos pridedame tokenų pozicijų sekoje seką (t. y. skaičių seką 0, 1, 2, ...; toliau pateiktame paveiksle skaičiuojama nuo 1, bet rezultatas toks pat).
4. Tuomet tokeno poziciją sujungiame su tokeno įterpinio vektoriumi. Norėdami pozicijos (sveikąjį skaičių) paversti vektoriumi, galime taikyti įvairius metodus:

* Mokomas įterpinys, panašus į tokeno įterpinį. Šį metodą čia ir aptarsime. Taikome įterpinių sluoksnius tiek tokenams, tiek jų pozicijoms, gauname vienodų matmenų įterpinių vektorius, o tuomet juos sudedame.
* Fiksuota pozicinio kodavimo funkcija, pasiūlyta originaliame straipsnyje.

<img src="../../../../../translated_images/lt/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Paveikslėlio autorius

Pozicinis įterpinys leidžia rezultatą pateikti taip, kad būtų užkoduotas ir pradinis tokenas, ir jo pozicija sekoje.

### Daugiagalvis savidėmesys

Toliau turime užfiksuoti tam tikrus sekos šablonus. Tam transformeriai naudoja **savidėmesio** mechanizmą, t. y. dėmesį, taikomą tai pačiai įvesties ir išvesties sekai. Savidėmesio taikymas leidžia atsižvelgti į **kontekstą** sakinyje ir pamatyti, kurie žodžiai susiję. Pavyzdžiui, jis leidžia nustatyti, į kuriuos žodžius nurodo koreferencijos, pavyzdžiui, *jis*, taip pat atsižvelgti į kontekstą:

![Sakinyje „Gyvūnas neperėjo gatvės, nes buvo per daug pavargęs“ dėmesys, nukreiptas nuo žodžio „jis“, stipriausias ties žodžiu „gyvūnas“. Kai „pavargęs“ pakeičiama į „plati“, dėmesys stipriausias ties žodžiu „gatvė“.](../../../../../translated_images/lt/CoreferenceResolution.861924d6d384a7d6.webp)

> Vaizdas iš [„Google“ tinklaraščio](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

Transformerių modeliuose naudojame **daugiagalvį dėmesį** kad tinklas galėtų išmokti įvairių tipų priklausomybes, pavyzdžiui, ilgalaikius ir trumpalaikius žodžių ryšius, koreferencijas ir kitokius ryšius.

[TensorFlow Notebook](TransformersTF.ipynb) pateikiama daugiau informacijos apie transformerių sluoksnių įgyvendinimą.

### Koduotuvo ir dekoderio dėmesys

Transformerių modeliuose dėmesys naudojamas dviejose vietose:

* šablonams įvesties tekste užfiksuoti naudojant savidėmesį
* sekai versti – tai dėmesio sluoksnis tarp koduotuvo ir dekoderio.

Koduotuvo ir dekoderio dėmesys labai panašus į RNN naudojamą dėmesio mechanizmą, aprašytą šio skyriaus pradžioje. Ši animuota diagrama paaiškina koduotuvo ir dekoderio dėmesio paskirtį.

![Animuotas GIF, kuriame parodyta, kaip transformerių modeliuose atliekami vertinimai.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Kadangi kiekviena įvesties pozicija nepriklausomai susiejama su kiekviena išvesties pozicija, transformeriai gali geriau lygiagretinti apdorojimą nei RNN, todėl galima kurti gerokai didesnius ir išraiškingesnius kalbos modelius. Kiekviena dėmesio galvutė gali išmokti skirtingus žodžių ryšius, kurie pagerina tolesnes natūraliosios kalbos apdorojimo užduotis.

## BERT

**BERT** (Dvikrypčiai koduotuvo atvaizdai iš transformerių) yra labai didelis daugiasluoksnis transformerių tinklas, turintis 12 sluoksnių *BERT-base*, ir 24 sluoksnius *BERT-large*. Modelis pirmiausia iš anksto apmokomas naudojant didelį teksto duomenų korpusą (Wikipedia ir knygos) taikant neprižiūrimąjį mokymą (prognozuojant užmaskuotus sakinio žodžius). Išankstinio mokymo metu modelis įgyja daug kalbos supratimo, kurį vėliau galima panaudoti su kitais duomenų rinkiniais atliekant tikslinimą. Šis procesas vadinamas **perkėlimo mokymusi**.

![BERT gauna sakinį su užmaskuotu žodžiu ir pagal išvestį užmaskuotoje pozicijoje prognozuoja tą žodį.](../../../../../translated_images/lt/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Vaizdo [šaltinis](http://jalammar.github.io/illustrated-bert/)

## ✍️ Pratimai: transformeriai

Tęskite mokymąsi naudodami šiuos užrašus:

* [Transformerių modeliai su PyTorch](TransformersPyTorch.ipynb)
* [Transformerių modeliai su TensorFlow](TransformersTF.ipynb)

## Išvados

Šioje pamokoje sužinojote apie transformerius ir dėmesio mechanizmus – esminius NLP įrankius. Yra daug transformerių architektūrų variantų, pavyzdžiui, BERT, DistilBERT, BigBird, GPT ir kiti, kuriuos galima tikslinti. Paketas [HuggingFace](https://github.com/huggingface/) suteikia saugyklą, kurioje galima mokyti daugelį šių architektūrų naudojant PyTorch. Transformers v5 nebepalaiko TensorFlow, todėl [TensorFlow notebook](TransformersTF.ipynb) įgyvendina transformerių bloką su Keras ir nenaudoja Hugging Face modelių.

## 🚀 Iššūkis

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Apžvalga ir savarankiškas mokymasis

* [Tinklaraščio įrašas](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), kuriame paaiškinamas klasikinis straipsnis [Attention is all you need](https://arxiv.org/abs/1706.03762) apie transformerius.
* [Tinklaraščio įrašų serija](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) apie transformerius, kurioje išsamiai aiškinama architektūra.

## [Užduotis](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->