# Uvod v nevronske mreže

![Povzetek vsebine o nevronskih mrežah v obliki čačke](../../../../translated_images/sl/ai-neuralnetworks.1c687ae40bc86e83.webp)

Kot smo omenili v uvodu, je eden od načinov za doseganje inteligence ta, da usposobimo **računalniški model** ali **umetne možgane**. Raziskovalci so od sredine 20. stoletja preizkušali različne matematične modele, dokler se ta pristop v zadnjih letih ni izkazal za izjemno uspešnega. Takšni matematični modeli možganov se imenujejo **nevronske mreže**.

> Včasih nevronske mreže imenujemo tudi *umetne nevronske mreže*, (ANN), da poudarimo, da govorimo o modelih, ne o resničnih mrežah nevronov.

## Strojno učenje

Nevronske mreže so del širše discipline, imenovane **strojno učenje**, katere cilj je z uporabo podatkov usposobiti računalniške modele, ki lahko rešujejo probleme. Strojno učenje predstavlja velik del umetne inteligence, vendar klasičnega strojnega učenja v tem učnem načrtu ne obravnavamo.

> Obiščite naš ločeni učni načrt **[Strojno učenje za začetnike](http://github.com/microsoft/ml-for-beginners)** in izvedite več o klasičnem strojnem učenju.

Pri strojnem učenju predpostavljamo, da imamo nabor podatkov z nekaterimi primeri **X**, in pripadajočimi izhodnimi vrednostmi **Y**. Primeri so pogosto N-dimenzionalni vektorji, sestavljeni iz **značilk**, izhodi pa se imenujejo **oznake**.

Obravnavali bomo dva najpogostejša problema strojnega učenja:

* **Klasifikacija**, pri kateri moramo vhodni objekt razvrstiti v enega od dveh ali več razredov.
* **Regresija**, pri kateri moramo za vsak vhodni vzorec napovedati številsko vrednost.

> Ko vhode in izhode predstavimo kot tenzorje, je vhodni nabor podatkov matrika velikosti M&times;N, kjer je M število vzorcev, N pa število značilk. Izhodne oznake Y tvorijo vektor velikosti M.

V tem učnem načrtu se bomo osredotočili le na modele nevronskih mrež.

## Model nevrona

Iz biologije vemo, da so naši možgani sestavljeni iz živčnih celic (nevronov), od katerih ima vsak več »vhodov« (dendritov) in en sam »izhod« (akson). Tako dendriti kot aksoni prevajajo električne signale, povezave med njimi, imenovane sinapse, pa imajo lahko različno prevodnost, ki jo uravnavajo nevrotransmiterji.

![Model nevrona](../../../../translated_images/sl/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Model nevrona](../../../../translated_images/sl/artneuron.1a5daa88d20ebe6f.webp)
----|----
Pravi nevron *([Slika](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) z Wikipedije)* | Umetni nevron *(Slika avtorja)*

Najpreprostejši matematični model nevrona torej vsebuje več vhodov X<sub>1</sub>, ..., X<sub>N</sub> in izhod Y ter zaporedje uteži W<sub>1</sub>, ..., W<sub>N</sub>. Izhod se izračuna takole:

<img src="../../../../translated_images/sl/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

pri čemer je f neka nelinearna **aktivacijska funkcija**.

> Zgodnji modeli nevrona so bili opisani v klasičnem članku [A logical calculus of the ideas immanent in nervous activity](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) avtorjev Warrena McCullocka in Walterja Pittsa iz leta 1943. Donald Hebb je v svoji knjigi »[The Organization of Behavior: A Neuropsychological Theory](https://books.google.com/books?id=VNetYrB8EBoC)« predlagal način za učenje teh mrež.

## V tem razdelku

V tem razdelku bomo spoznali:
* [Perceptron](03-Perceptron/README.md), enega prvih modelov nevronskih mrež za klasifikacijo v dva razreda
* [Večplastne mreže](04-OwnFramework/README.md) s pripadajočim zvezkom [kako zgraditi lastno ogrodje](04-OwnFramework/OwnFramework.ipynb)
* [Ogrodja za nevronske mreže](05-Frameworks/README.md), s temi zvezki: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) in [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Prekomerno prileganje](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->