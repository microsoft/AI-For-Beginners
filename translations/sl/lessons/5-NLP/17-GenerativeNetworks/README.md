# Generativna omrežja

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Rekurentna nevronska omrežja (RNN) in njihove različice z vrati, kot so celice dolgoročnega kratkoročnega spomina (LSTM) in Gated Recurrent Units (GRU) so omogočila jezikovno modeliranje, saj se lahko naučijo vrstnega reda besed in napovedujejo naslednjo besedo v zaporedju. Zato lahko RNN uporabljamo za **generativna opravila**, kot so običajno ustvarjanje besedila, strojno prevajanje in celo opisovanje slik.

> ✅ Pomislite na vse primere, ko vam je koristilo generativno opravilo, kot je dopolnjevanje besedila med tipkanjem. Raziščite svoje priljubljene aplikacije in preverite, ali uporabljajo RNN.

V arhitekturi RNN, o kateri smo razpravljali v prejšnji enoti, je vsaka enota RNN ustvarila naslednje skrito stanje kot izhod. Vsaki rekurentni enoti pa lahko dodamo še en izhod, ki nam omogoči izhodno **zaporedje** (ki je po dolžini enako izvirnemu zaporedju). Poleg tega lahko uporabimo enote RNN, ki pri vsakem koraku ne sprejmejo vhoda, temveč prejmejo le začetni vektor stanja in nato ustvarijo zaporedje izhodov.

To omogoča različne nevronske arhitekture, prikazane na spodnji sliki:

![Slika prikazuje pogoste vzorce rekurentnih nevronskih omrežij.](../../../../../translated_images/sl/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Slika iz objave na blogu [Neverjetna učinkovitost rekurentnih nevronskih omrežij](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) avtorja [Andrej Karpaty](http://karpathy.github.io/)

* **Ena proti ena** je običajno nevronsko omrežje z enim vhodom in enim izhodom
* **Ena proti več** je generativna arhitektura, ki sprejme eno vhodno vrednost in ustvari zaporedje izhodnih vrednosti. Če želimo na primer naučiti omrežje za **opisovanje slik** ki bi ustvarilo besedilni opis slike, lahko sliko uporabimo kot vhod, jo podamo skozi CNN, da pridobimo njegovo skrito stanje, nato pa rekurentna veriga postopoma ustvari opis, besedo za besedo
* **Več proti ena** ustreza arhitekturam RNN, ki smo jih opisali v prejšnji enoti, kot je klasifikacija besedila
* **Več proti več**, ali **zaporedje proti zaporedju** ustreza opravilom, kot je **strojno prevajanje**, pri katerem prva RNN zbere vse informacije iz vhodnega zaporedja v skrito stanje, druga rekurentna veriga pa to stanje razvije v izhodno zaporedje.

V tej enoti se bomo osredotočili na preproste generativne modele, ki nam pomagajo ustvarjati besedilo. Zaradi preprostosti bomo uporabili tokenizacijo na ravni znakov.

To RNN bomo naučili ustvarjati besedilo korak za korakom. V vsakem koraku bomo vzeli zaporedje znakov dolžine `nchars`, omrežje pa prosili, naj za vsak vhodni znak ustvari naslednji izhodni znak:

![Slika prikazuje primer ustvarjanja besede »HELLO« z RNN.](../../../../../translated_images/sl/rnn-generate.56c54afb52f9781d.webp)

Pri ustvarjanju besedila (med sklepanjem), začnemo z nekim **pozivom**, ki se poda skozi celice RNN, da ustvarijo vmesno stanje; nato se iz tega stanja začne ustvarjanje. Ustvarjamo po en znak naenkrat ter stanje in ustvarjeni znak podamo drugi celici RNN, da ustvari naslednjega, in tako nadaljujemo, dokler ne ustvarimo dovolj znakov.

<img src="../../../../../translated_images/sl/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Slika avtorja

## ✍️ Vaje: Generativna omrežja

Nadaljujte učenje v naslednjih zvezkih:

* [Generativna omrežja s PyTorch](GenerativePyTorch.ipynb)
* [Generativna omrežja s TensorFlow](GenerativeTF.ipynb)

## Mehko ustvarjanje besedila in temperatura

Izhod vsake celice RNN je verjetnostna porazdelitev znakov. Če za naslednji znak v ustvarjenem besedilu vedno izberemo znak z največjo verjetnostjo, se lahko besedilo pogosto znova in znova »vrti« med istimi zaporedji znakov, kot v tem primeru:

```
today of the second the company and a second the company ...
```

Če pa pogledamo verjetnostno porazdelitev za naslednji znak, se lahko izkaže, da razlika med nekaj najverjetnejšimi znaki ni velika; na primer, verjetnost enega znaka je lahko 0,2, drugega pa 0,19 itd. Ko na primer iščemo naslednji znak v zaporedju '*play*', je lahko naslednji znak enako dobro presledek ali **e** (kot v besedi *player*).

Iz tega lahko sklepamo, da ni vedno »pravično« izbrati znaka z večjo verjetnostjo, saj nas lahko tudi izbira drugega najverjetnejšega znaka pripelje do smiselnega besedila. Bolje je **vzorčiti** znake iz verjetnostne porazdelitve, ki jo poda izhod omrežja. Uporabimo lahko tudi parameter, imenovan **temperatura**, ki izravna verjetnostno porazdelitev, če želimo dodati več naključnosti, ali jo naredi bolj strmo, če se želimo bolj držati znakov z največjo verjetnostjo.

Raziščite, kako je to mehko ustvarjanje besedila implementirano v zgoraj povezanih zvezkih.

## Zaključek

Čeprav je ustvarjanje besedila lahko koristno že samo po sebi, so glavne prednosti v možnosti ustvarjanja besedila z RNN na podlagi začetnega vektorja značilk. Ustvarjanje besedila se na primer uporablja pri strojnem prevajanju (zaporedje proti zaporedju; v tem primeru se vektor stanja iz *kodirnika* uporabi za ustvarjanje oziroma *dekodiranje* prevedenega sporočila), ali pa pri ustvarjanju besedilnega opisa slike (pri čemer vektor značilk pridobimo z ekstraktorjem CNN).

## 🚀 Izziv

O tej temi opravite nekaj učnih modulov v Microsoft Learn

* Ustvarjanje besedila s [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Ponovitev in samostojno učenje

Tukaj je nekaj člankov za razširitev znanja

* Različni pristopi k ustvarjanju besedila z Markovovo verigo, LSTM in GPT-2: [objava na blogu](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Primer ustvarjanja besedila v [dokumentaciji Keras](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Naloga](lab/README.md)

Spoznali smo ustvarjanje besedila znak za znakom. V laboratorijski vaji boste raziskali ustvarjanje besedila na ravni besed.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->