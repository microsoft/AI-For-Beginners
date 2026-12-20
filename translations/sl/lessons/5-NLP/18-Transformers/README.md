# Mehanizmi pozornosti in transformerji

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Eden najpomembnejših problemov na področju obdelave naravnega jezika je **strojno prevajanje**, bistvena naloga, ki je podlaga za orodja, kot je Google Translate. V tem razdelku se bomo osredotočili na strojno prevajanje oziroma, splošneje, na katero koli *pristop zaporedje-v-zaporedje* nalogo (ki se imenuje tudi **pretvorba povedi**).

Pri RNN-jih se pristop zaporedje-v-zaporedje izvaja z dvema rekurentnima omrežjema, pri čemer eno omrežje, **kodirnik**, strne vhodno zaporedje v skrito stanje, medtem ko drugo omrežje, **dekodirnik**, to skrito stanje razgrne v prevedeni rezultat. Ta pristop ima nekaj težav:

* Končno stanje kodirnega omrežja si težko zapomni začetek povedi, zato je kakovost modela pri dolgih povedih slaba
* Vse besede v zaporedju enako vplivajo na rezultat. V resnici pa določene besede v vhodnem zaporedju pogosto bolj vplivajo na izhode zaporedja kot druge.

**Mehanizmi pozornosti** omogočajo uteževanje kontekstualnega vpliva vsakega vhodnega vektorja na vsako napoved izhoda RNN-ja. Izvedeni so tako, da se ustvarijo bližnjice med vmesnimi stanji vhodnega in izhodnega RNN-ja. Tako pri tvorjenju izhodnega simbola y<sub>t</sub>upoštevamo vsa skrita stanja vhoda h<sub>i</sub>, z različnimi utežnimi koeficienti &alpha;<sub>t,i</sub>.

![Slika prikazuje kodirnik/dekodirni model z dodatno plastjo pozornosti](../../../../../translated_images/sl/encoder-decoder-attention.7a726296894fb567.webp)

> Model kodirnika in dekodirnika z mehanizmom dodatne pozornosti iz dela [Bahdanau idr., 2015](https://arxiv.org/pdf/1409.0473.pdf), citirano iz [te objave v spletnem dnevniku](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Matrika pozornosti {&alpha;<sub>i,j</sub>} bi predstavljala stopnjo, do katere določene vhodne besede vplivajo na tvorjenje dane besede v izhodnem zaporedju. Spodaj je primer take matrike:

![Slika prikazuje primer poravnave, ki jo je našel RNNsearch-50; povzeto po Bahdanau – arviz.org](../../../../../translated_images/sl/bahdanau-fig3.09ba2d37f202a6af.webp)

> Slika iz [Bahdanau idr., 2015](https://arxiv.org/pdf/1409.0473.pdf) (slika 3)

Mehanizmi pozornosti so v veliki meri zaslužni za današnje oziroma skoraj najsodobnejše dosežke na področju obdelave naravnega jezika. Dodajanje pozornosti pa močno poveča število parametrov modela, kar je pri RNN-jih povzročilo težave pri povečevanju obsega. Ključna omejitev pri povečevanju obsega RNN-jev je, da je zaradi rekurzivne narave teh modelov učenje težko razdeliti v pakete in vzporediti. V RNN-ju je treba vsak element zaporedja obdelati po vrsti, zato obdelave ni mogoče preprosto vzporediti.

![Kodirnik bere kitajske znake, dekodirnik pa tvori angleško besedno zvezo »Knowledge is power« (Znanje je moč).](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Slika iz [Googlova spletnega dnevnika](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Sprejetje mehanizmov pozornosti skupaj s to omejitvijo je privedlo do nastanka danes poznanih in uporabljanih modelov Transformer, od modela BERT (2018) do družine velikih jezikovnih modelov GPT.

## Modeli Transformer

Ena glavnih zamisli modelov Transformer je, da se izognejo zaporedni naravi RNN-jev in ustvarijo model, ki omogoča vzporedno učenje. To dosežemo z uresničitvijo dveh zamisli:

* pozicijskim kodiranjem
* uporabo mehanizma samopozornosti za zajemanje vzorcev namesto RNN-jev (ali CNN-jev) (zato se članek, ki predstavlja modele Transformer, imenuje *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Pozicijsko kodiranje/vdelava

Zamisel pozicijskega kodiranja je naslednja. 
1. Pri uporabi RNN-jev je relativni položaj žetonov predstavljen s številom korakov, zato ga ni treba izrecno predstaviti. 
2. Ko pa preidemo na pozornost, moramo poznati relativne položaje žetonov v zaporedju. 
3. Pozicijsko kodiranje dobimo tako, da zaporedju žetonov dodamo zaporedje njihovih položajev v zaporedju (tj. zaporedje števil 0, 1, 2, ...; na spodnji sliki štetje začne pri 1, kar deluje enako).
4. Nato položaj žetona združimo z vdelanim vektorjem žetona. Za pretvorbo položaja (celega števila) v vektor lahko uporabimo različne pristope:

* Učljiva vdelava, podobna vdelavi žetonov. To je pristop, ki ga obravnavamo tukaj. Nad žetoni in njihovimi položaji uporabimo plasti za vdelavo, tako da dobimo vdelane vektorje enakih dimenzij, ki jih nato seštejemo.
* Funkcija fiksnega pozicijskega kodiranja, kot je predlagana v izvirnem članku.

<img src="../../../../../translated_images/sl/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Slika avtorja

Rezultat pozicijske vdelave je predstavitev tako izvirnega žetona kot njegovega položaja v zaporedju.

### Večglavna samopozornost

Nato moramo v zaporedju zajeti nekatere vzorce. Za to transformerji uporabljajo mehanizem **samopozornosti** , ki je v bistvu pozornost, uporabljena za isto zaporedje kot vhod in izhod. Samopozornost nam omogoča upoštevanje **konteksta** v povedi in ugotavljanje, katere besede so med seboj povezane. Omogoča nam na primer ugotoviti, na katere besede se nanašajo koreferenčni zaimki, kot je *it*, , in upoštevati tudi kontekst:

![V povedi »The animal didn't cross the street because it was too tired« (Žival ni prečkala ulice, ker je bila preutrujena) je pozornost za besedo »it« najmočnejša pri besedi »animal«. Ko besedo »tired« zamenjamo z »wide«, je najmočnejša pri besedi »street«.](../../../../../translated_images/sl/CoreferenceResolution.861924d6d384a7d6.webp)

> Slika iz [Googlova spletnega dnevnika](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

V modelih Transformer uporabljamo **večglavno pozornost** da omrežju omogočimo zajemanje več različnih vrst odvisnosti, npr. dolgoročnih in kratkoročnih odnosov med besedami, koreferenc in drugih povezav itd.

[Zvezek TensorFlow](TransformersTF.ipynb) vsebuje več podrobnosti o izvedbi plasti Transformer.

### Pozornost kodirnika in dekodirnika

V modelih Transformer se pozornost uporablja na dveh mestih:

* Za zajemanje vzorcev v vhodnem besedilu s samopozornostjo
* Za prevajanje zaporedij – gre za plast pozornosti med kodirnikom in dekodirnikom.

Pozornost kodirnika in dekodirnika je zelo podobna mehanizmu pozornosti, ki se uporablja v RNN-jih, kot je opisano na začetku tega razdelka. Ta animirani diagram pojasnjuje vlogo pozornosti kodirnika in dekodirnika.

![Animirani GIF prikazuje, kako potekajo vrednotenja v modelih Transformer.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Ker je vsak vhodni položaj neodvisno preslikan v vsak izhodni položaj, lahko modeli Transformer vzporedno obdelujejo bolje kot RNN-ji, kar omogoča veliko večje in zmogljivejše jezikovne modele. Vsaka glava pozornosti se lahko nauči različnih odnosov med besedami, kar izboljša nadaljnje naloge obdelave naravnega jezika.

## BERT

**BERT** (Dvosmerne predstavitve kodirnika iz transformerjev) je zelo veliko večplastno omrežje Transformer, ki ima za *BERT-base*, 12 plasti, za *BERT-large*. pa 24. Model najprej predhodno naučimo na velikem korpusu besedilnih podatkov (Wikipedija + knjige) z uporabo nenadzorovanega učenja (in napovedovanjem zakritih besed v povedi). Med predhodnim učenjem model usvoji precejšnje znanje jezika, ki ga lahko nato uporabimo pri drugih zbirkah podatkov z natančnim prilagajanjem. Ta postopek se imenuje **prenosno učenje**.

![BERT prejme poved z zakrito besedo in na podlagi izhoda na mestu zakrite besede napove, katera beseda manjka.](../../../../../translated_images/sl/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Slika [vir](http://jalammar.github.io/illustrated-bert/)

## ✍️ Vaje: Transformerji

Nadaljujte učenje v naslednjih zvezkih:

* [Transformerji v PyTorchu](TransformersPyTorch.ipynb)
* [Transformerji v TensorFlowu](TransformersTF.ipynb)

## Zaključek

V tej lekciji ste spoznali transformerje in mehanizme pozornosti, ki so nepogrešljiva orodja v zbirki orodij za obdelavo naravnega jezika. Obstaja veliko različic arhitektur Transformer, med njimi BERT, DistilBERT, BigBird, GPT in druge, ki jih je mogoče natančno prilagoditi. Paket [HuggingFace](https://github.com/huggingface/) omogoča dostop do repozitorija za učenje številnih teh arhitektur s PyTorchom. Transformers v5 ne podpira več TensorFlow, zato [zvezek TensorFlow](TransformersTF.ipynb) izvede blok Transformer s Kerasom in ne uporablja modelov Hugging Face.

## 🚀 Izziv

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Ponovitev in samostojni študij

* [Objava v spletnem dnevniku](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), ki pojasnjuje klasični članek [Attention is all you need](https://arxiv.org/abs/1706.03762) o modelih Transformer.
* [Serija objav v spletnem dnevniku](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) o modelih Transformer, ki podrobno pojasnjuje njihovo arhitekturo.

## [Naloga](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->