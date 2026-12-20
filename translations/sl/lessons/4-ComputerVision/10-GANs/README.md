# Generativne adversarialne mreže

V prejšnjem razdelku smo spoznali **generativne modele**: modele, ki lahko ustvarijo nove slike, podobne tistim v učni množici podatkov. VAE je bil dober primer generativnega modela.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Če pa poskusimo z VAE ustvariti nekaj resnično smiselnega, na primer sliko v razmeroma visoki ločljivosti, bomo videli, da se učenje ne konvergira dobro. Za ta primer uporabe bi morali spoznati drugo arhitekturo, zasnovano posebej za generativne modele — **generativne adversarialne mreže**, oziroma GAN-e.

Glavna zamisel GAN-a je, da imamo dve nevronski mreži, ki se učita druga proti drugi:

<img src="../../../../../translated_images/sl/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Slika avtorja [Dmitryja Soshnikova](http://soshnikov.com)

> ✅ Nekaj izrazov:
> * **Generator** je mreža, ki sprejme naključni vektor in kot rezultat ustvari sliko
> * **Diskriminator** je mreža, ki sprejme sliko in mora ugotoviti, ali je slika resnična (iz učne množice podatkov)ali pa jo je ustvaril generator. V bistvu gre za klasifikator slik.

### Diskriminator

Arhitektura diskriminatorja se ne razlikuje od običajne mreže za klasifikacijo slik. V najpreprostejšem primeru je to lahko popolnoma povezani klasifikator, vendar bo najverjetneje šlo za [konvolucijsko mrežo](../07-ConvNets/README.md).

> ✅ GAN, ki temelji na konvolucijskih mrežah, se imenuje [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Diskriminator CNN je sestavljen iz naslednjih plasti: več konvolucij in združevanj (pri čemer se prostorska velikost zmanjšuje) ter ene ali več popolnoma povezanih plasti za pridobitev »vektorske predstavitve značilk« in končnega binarnega klasifikatorja.

> ✅ »Združevanje« je v tem kontekstu tehnika, ki zmanjša velikost slike. »Plasti združevanja zmanjšajo dimenzije podatkov tako, da združijo izhode skupin nevronov v eni plasti v en sam nevron v naslednji plasti.« — [vir](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generator

Generator je nekoliko bolj zapleten. Lahko si ga predstavljate kot obrnjen diskriminator. Začne se z latentnim vektorjem (namesto z vektorsko predstavitvijo značilk), nato pa ima popolnoma povezano plast, ki ga pretvori v zahtevano velikost/obliko, temu pa sledita dekonvolucija in povečanje ločljivosti. To je podobno *dekoderskemu* delu [samodejnega kodirnika](../09-Autoencoders/README.md).

> ✅ Ker je konvolucijska plast izvedena kot linearni filter, ki drsi po sliki, je dekonvolucija v bistvu podobna konvoluciji in jo je mogoče izvesti z enako logiko plasti.

<img src="../../../../../translated_images/sl/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Slika avtorja [Dmitryja Soshnikova](http://soshnikov.com)

### Učenje GAN-a

GAN-i se imenujejo **adversarialni** ker med generatorjem in diskriminatorjem poteka nenehno tekmovanje. Med tem tekmovanjem se izboljšata tako generator kot diskriminator, zato se mreža nauči ustvarjati vse boljše slike.

Učenje poteka v dveh fazah:

* **Učenje diskriminatorja**. Ta naloga je precej preprosta: generator ustvari skupino slik, ki jih označimo z 0, kar pomeni lažno sliko, nato pa vzamemo skupino slik iz vhodne množice podatkov (z oznako 1, ki pomeni resnično sliko). Tako dobimo *izgubo diskriminatorja*, in izvedemo povratno širjenje napake.
* **Učenje generatorja**. To je nekoliko bolj zapleteno, saj ne poznamo neposredno pričakovanega izhoda generatorja. Vzamemo celotno mrežo GAN, ki jo sestavljata generator, za katerim sledi diskriminator, vanjo podamo nekaj naključnih vektorjev in pričakujemo rezultat 1 (kar ustreza resničnim slikam). Nato zamrznemo parametre diskriminatorja (saj ga v tem koraku ne želimo učiti)in izvedemo povratno širjenje napake.

Med tem postopkom se niti izguba generatorja niti izguba diskriminatorja ne zmanjšujeta bistveno. V idealnem primeru bi morali nihati, saj bi to pomenilo, da obe mreži izboljšujeta svojo zmogljivost.

## ✍️ Vaje: GAN-i

* [Zvezek za GAN v TensorFlow/Keras](GANTF.ipynb)
* [Zvezek za GAN v PyTorch](GANPyTorch.ipynb)

### Težave pri učenju GAN-ov

Znano je, da je učenje GAN-ov še posebej zahtevno. Tu je nekaj težav:

* **Kolaps načinov**. Generator ustvari zelo omejen nabor slik, ki lahko preslepijo diskriminator, namesto da bi zajel raznolikost učnih podatkov.
* **Občutljivost na hiperparametre**. Pogosto se zgodi, da GAN sploh ne konvergira, nato pa nenadno znižanje stopnje učenja privede do konvergence.
* Ohranjanje **ravnovesja** med generatorjem in diskriminatorjem. V mnogih primerih se lahko izguba diskriminatorja razmeroma hitro zmanjša na nič, zaradi česar se generator ne more več učiti. To lahko poskusimo preprečiti tako, da za generator in diskriminator nastavimo različni stopnji učenja ali preskočimo učenje diskriminatorja, če je njegova izguba že prenizka.
* Učenje slik **visoke ločljivosti**. Tako kot pri samodejnih kodirnikih je tudi ta težava posledica tega, da rekonstrukcija skozi preveč plasti konvolucijske mreže povzroči artefakte. To težavo običajno rešujemo s tako imenovanim **postopnim povečevanjem**, pri katerem najprej nekaj plasti učimo na slikah nizke ločljivosti, nato pa plasti »odblokiramo« oziroma dodamo. Druga rešitev je dodajanje dodatnih povezav med plastmi in sočasno učenje pri več ločljivostih – podrobnosti najdete v članku [Multi-Scale Gradient GANs](https://arxiv.org/abs/1903.06048) .

## Prenos sloga

GAN-i so odličen način za ustvarjanje umetniških slik. Druga zanimiva tehnika se imenuje **prenos sloga**, in vzame eno **vsebinsko sliko**, ter jo ponovno nariše v drugačnem slogu z uporabo filtrov iz **slike sloga**. 

Deluje takole:
* Začnemo s sliko naključnega šuma (ali z vsebinsko sliko, vendar je za lažje razumevanje bolje začeti z naključnim šumom)
* Naš cilj je ustvariti sliko, ki bi bila podobna tako vsebinski sliki kot sliki sloga. To določata dve funkciji izgube:
   - **Izguba vsebine** se izračuna na podlagi značilk, ki jih CNN na nekaterih plasteh izlušči iz trenutne slike in vsebinske slike
   - **Izguba sloga** se na domiseln način izračuna med trenutno sliko in sliko sloga z uporabo Gramovih matrik (več podrobnosti je v [vzorčnem zvezku](StyleTransfer.ipynb))
* Da bi bila slika bolj gladka in da bi odstranili šum, uvedemo tudi **izgubo variacije**, ki izračuna povprečno razdaljo med sosednjimi slikovnimi pikami
* Glavna optimizacijska zanka prilagaja trenutno sliko z uporabo gradientnega spusta (ali katerega drugega optimizacijskega algoritma) da minimizira skupno izgubo, ki je utežena vsota vseh treh izgub. 

## ✍️ Primer: [Prenos sloga](StyleTransfer.ipynb)

## Sodobna možnost: gostovani modeli za ustvarjanje slik

Danes številni generatorji in urejevalniki slik temeljijo na difuzijskih modelih namesto na GAN-ih. Difuzijski model začne z naključnim šumom in ga korak za korakom odstranjuje, pri čemer ga usmerja besedilni poziv. Če želite preizkusiti gostovani model te vrste, neobvezna praktična vaja [Laboratorij za slikovne modele MAI](../X1-MAIVision/README.md) pokaže, kako ustvarjati in urejati slike. Potrebujete račun Azure, vsaka slika je plačljiva, vaja pa je bila 2026-12-11 preizkušena v živo z enim modelom. Ne nadomešča te lekcije: tukaj se naučite, kako se generator in diskriminator učita drug proti drugemu.

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Zaključek

V tej lekciji ste spoznali GAN-e in njihovo učenje. Spoznali ste tudi posebne izzive, s katerimi se lahko sreča ta vrsta nevronske mreže, ter nekaj strategij za njihovo premagovanje.

## 🚀 Izziv

Oglejte si [zvezek za prenos sloga](StyleTransfer.ipynb) in uporabite svoje slike.

## Pregled in samostojno učenje

Za več informacij o GAN-ih si oglejte naslednje vire:

* Marco Pasini, [10 lekcij, ki sem se jih naučil v enem letu učenja GAN-ov](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), *de facto* arhitektura GAN-a, ki jo velja upoštevati
* [Ustvarjanje generativne umetnosti z GAN-i v Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Naloga

Ponovno odprite enega od dveh zvezkov, povezanih s to lekcijo, in znova učite GAN z lastnimi slikami. Kaj lahko ustvarite?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->