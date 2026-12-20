# Rekurentne nevronske mreže

## [Kv iz predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/31)

V prejšnjih razdelkih smo uporabljali bogate semantične predstavitve besedila in preprost linearni klasifikator nad vdelavami. Ta arhitektura zajame združeni pomen besed v stavku, vendar ne upošteva **vrstnega reda** besed, saj operacija združevanja nad vdelavami odstrani te informacije iz izvirnega besedila. Ker ti modeli ne znajo modelirati vrstnega reda besed, ne morejo reševati zahtevnejših ali dvoumnih nalog, kot sta generiranje besedila in odgovarjanje na vprašanja.

Za zajem pomena zaporedja besedila moramo uporabiti drugo arhitekturo nevronske mreže, imenovano **rekurentna nevronska mreža**, ali RNN. Pri RNN stavek podajamo skozi mrežo po en simbol naenkrat, mreža pa ustvari neko **stanje**, ki ga nato skupaj z naslednjim simbolom znova podamo v mrežo.

![RNN](../../../../../translated_images/sl/rnn.27f5c29c53d727b5.webp)

> Slika avtorja

Glede na vhodno zaporedje žetonov X<sub>0</sub>,...,X<sub>n</sub>, RNN ustvari zaporedje blokov nevronske mreže in to zaporedje uči od začetka do konca z uporabo povratnega razširjanja napake. Vsak blok mreže kot par vhodov prejme (X<sub>i</sub>,S<sub>i</sub>) in kot rezultat ustvari S<sub>i+1</sub> . Končno stanje S<sub>n</sub> ali (izhod Y<sub>n</sub>) se poda v linearni klasifikator, ki ustvari rezultat. Vsi bloki mreže imajo iste uteži in se učijo od začetka do konca z enim prehodom povratnega razširjanja napake.

Ker se vektorji stanja S<sub>0</sub>,...,S<sub>n</sub> podajajo skozi mrežo, se ta lahko nauči zaporednih odvisnosti med besedami. Če se na primer beseda *ne* pojavi nekje v zaporedju, se lahko nauči zanikati določene elemente v vektorju stanja, kar povzroči zanikanje.

> ✅ Ker si vsi bloki RNN na zgornji sliki delijo uteži, lahko isto sliko predstavimo kot en blok (na desni) s povratno zanko, ki izhodno stanje mreže posreduje nazaj na vhod.

## Zgradba celice RNN

Poglejmo, kako je zgrajena preprosta celica RNN. Sprejme prejšnje stanje S<sub>i-1</sub> in trenutni simbol X<sub>i</sub> kot vhoda ter mora ustvariti izhodno stanje S<sub>i</sub> (včasih pa nas zanima tudi kak drug izhod Y<sub>i</sub>, kot pri generativnih mrežah).

Preprosta celica RNN vsebuje dve matriki uteži: ena pretvori vhodni simbol (poimenujmo jo W), druga pa pretvori vhodno stanje (H). V tem primeru se izhod mreže izračuna kot &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), kjer je &sigma; aktivacijska funkcija, b pa dodatni odmik.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/sl/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Slika avtorja

V mnogih primerih vhodne žetone pred vstopom v RNN podamo skozi plast vdelav, da zmanjšamo dimenzionalnost. V tem primeru, če je dimenzija vhodnih vektorjev *emb_size*, in je dimenzija vektorja stanja *hid_size* – velikost matrike W je *emb_size*&times;*hid_size*, in velikost matrike H je *hid_size*&times;*hid_size*.

## Dolg kratkoročni spomin (LSTM)

Ena glavnih težav klasičnih RNN-jev je tako imenovana težava **izginjajočih gradientov** . Ker se RNN-ji učijo od začetka do konca z enim prehodom povratnega razširjanja napake, težko prenesejo napako do prvih plasti mreže, zato se mreža ne more naučiti povezav med oddaljenimi žetoni. Tej težavi se lahko izognemo tako, da uvedemo **izrecno upravljanje stanja** z uporabo tako imenovanih **vrat**. . Poznani sta dve tovrstni arhitekturi: **dolg kratkoročni spomin** (LSTM) in **enota z vrati** (GRU).

![Slika prikazuje primer celice dolgoročnega kratkoročnega spomina](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Vir slike še ni določen

Mreža LSTM je zgrajena podobno kot RNN, vendar se iz plasti v plast prenašata dve stanji: dejansko stanje C in skriti vektor H. V vsaki enoti se skriti vektor H<sub>i</sub> združi z vhodom X<sub>i</sub>, skupaj pa določata, kaj se zgodi s stanjem C, prek **vrat**. Vsaka vrata so nevronska mreža s sigmoidno aktivacijsko funkcijo (z izhodom v območju [0,1]), kar si lahko predstavljamo kot bitno masko, ko jo pomnožimo z vektorjem stanja. Na zgornji sliki so od leve proti desni prikazana naslednja vrata (od leve proti desni na zgornji sliki):

* Vrata **za pozabljanje** sprejmejo skriti vektor in določijo, katere komponente vektorja C moramo pozabiti ter katere ohraniti.
* Vhodna **vrata** sprejmejo nekaj informacij iz vhodnih in skritih vektorjev ter jih dodajo v stanje.
* Izhodna **vrata** pretvorijo stanje skozi linearno plast z aktivacijsko funkcijo *tanh* , nato pa z uporabo skritega vektorja H izberejo nekatere njegove komponente<sub>i</sub> , da ustvarijo novo stanje C<sub>i+1</sub>.

Komponente stanja C si lahko predstavljamo kot zastavice, ki jih lahko vklopimo in izklopimo. Ko na primer v zaporedju naletimo na ime *Alice* , lahko predpostavimo, da se nanaša na ženski lik, in v stanju dvignemo zastavico, ki označuje, da je v stavku samostalnik ženskega spola. Ko pozneje naletimo na zvezo *in Tom*, , dvignemo zastavico, ki označuje množinski samostalnik. Z upravljanjem stanja lahko torej domnevno sledimo slovničnim lastnostim delov stavka.

> ✅ Odličen vir za razumevanje notranjega delovanja LSTM je ta izvrsten članek [Razumevanje mrež LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) avtorja Christopherja Olaha.

## Dvosmerne in večplastne RNN-mreže

Obravnavali smo rekurentne mreže, ki delujejo v eni smeri, od začetka zaporedja do konca. To se zdi naravno, saj spominja na način, kako beremo in poslušamo govor. Ker pa imamo v številnih praktičnih primerih naključni dostop do vhodnega zaporedja, je smiselno rekurentne izračune izvajati v obe smeri. Takšne mreže imenujemo **dvosmerne** RNN-mreže. Pri delu z dvosmerno mrežo potrebujemo dva vektorja skritega stanja, po enega za vsako smer.

Rekurentna mreža, enosmerna ali dvosmerna, zajame določene vzorce v zaporedju ter jih lahko shrani v vektor stanja ali posreduje v izhod. Tako kot pri konvolucijskih mrežah lahko nad prvo rekurentno plastjo zgradimo še eno, da zajamemo vzorce višje ravni in jih zgradimo na vzorcih nižje ravni, ki jih je izluščila prva plast. Tako pridemo do pojma **večplastne RNN-mreže** , ki jo sestavljata dve ali več rekurentnih mrež, pri čemer se izhod prejšnje plasti poda kot vhod naslednji plasti.

![Slika prikazuje večplastno RNN-mrežo z dolgim kratkoročnim spominom](../../../../../translated_images/sl/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Slika iz [tega odličnega prispevka](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) Fernanda Lópeza*

## ✍️ Vaje: vdelave

Nadaljujte z učenjem v naslednjih beležnicah:

* [RNN-ji s PyTorch](RNNPyTorch.ipynb)
* [RNN-ji s TensorFlow](RNNTF.ipynb)

## Zaključek

V tej enoti smo videli, da je mogoče RNN-je uporabiti za klasifikacijo zaporedij, v resnici pa lahko obravnavajo še številne druge naloge, kot so generiranje besedila, strojno prevajanje in druge. Te naloge bomo obravnavali v naslednji enoti.

## 🚀 Izziv

Preberite nekaj literature o LSTM-jih in razmislite o njihovi uporabi:

- [Mreža dolgoročnega kratkoročnega spomina z rešetko](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Poglej, poslušaj in povej: nevronsko opisovanje slik
z vizualno pozornostjo](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Kv iz predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Ponovitev in samostojni študij

- [Razumevanje mrež LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) avtorja Christopherja Olaha.

## [Naloga: beležnice](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->