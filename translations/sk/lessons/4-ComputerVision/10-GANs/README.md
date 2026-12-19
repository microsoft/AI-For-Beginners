# Generatívne adversariálne siete

V predchádzajúcej časti sme sa učili o **generatívnych modeloch**: modeloch, ktoré dokážu vytvárať nové obrázky podobné tým v trénovacej množine. VAE bol dobrým príkladom generatívneho modelu.

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Ak sa však pomocou VAE pokúsime vytvoriť niečo skutočne zmysluplné, napríklad maľbu v rozumnom rozlíšení, zistíme, že tréning nekonverguje dobre. Pre tento prípad použitia by sme sa mali oboznámiť s inou architektúrou, ktorá je špeciálne navrhnutá pre generatívne modely – **generatívne adversariálne siete**, alebo GAN.

Hlavnou myšlienkou GAN je trénovať proti sebe dve neurónové siete:

<img src="../../../../../translated_images/sk/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Obrázok od [Dmitrija Soshnikova](http://soshnikov.com)

> ✅ Trochu slovníka:
> * **Generátor** je sieť, ktorá prijíma náhodný vektor a na jeho základe vytvorí obrázok
> * **Diskriminátor** je sieť, ktorá prijíma obrázok a má určiť, či ide o skutočný obrázok (z trénovacej množiny)alebo ho vytvoril generátor. V podstate ide o klasifikátor obrázkov.

### Diskriminátor

Architektúra diskriminátora sa nelíši od bežnej siete na klasifikáciu obrázkov. V najjednoduchšom prípade môže ísť o plne prepojený klasifikátor, ale pravdepodobnejšie to bude [konvolučná sieť](../07-ConvNets/README.md).

> ✅ GAN založená na konvolučných sieťach sa nazýva [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Diskriminátor CNN pozostáva z týchto vrstiev: niekoľkých konvolučných vrstiev a vrstiev združovania (so zmenšujúcou sa priestorovou veľkosťou) a jednej alebo viacerých plne prepojených vrstiev na získanie „vektora príznakov“ a záverečného binárneho klasifikátora.

> ✅ „Združovanie“ (pooling) je v tomto kontexte technika, ktorá zmenšuje veľkosť obrázka. „Vrstvy združovania zmenšujú rozmery údajov tak, že kombinujú výstupy skupín neurónov v jednej vrstve do jediného neurónu v nasledujúcej vrstve.“ – [zdroj](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generátor

Generátor je o niečo zložitejší. Môžete si ho predstaviť ako obrátený diskriminátor. Začína latentným vektorom (namiesto vektora príznakov), má plne prepojenú vrstvu, ktorá ho prevedie na požadovanú veľkosť/a tvar, po ktorých nasledujú dekonvolúcie a zväčšovanie. Je to podobné ako *dekódovacia* časť [autokodéra](../09-Autoencoders/README.md).

> ✅ Keďže konvolučná vrstva je implementovaná ako lineárny filter prechádzajúci obrázkom, dekonvolúcia je v podstate podobná konvolúcii a možno ju implementovať pomocou rovnakej logiky vrstiev.

<img src="../../../../../translated_images/sk/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Obrázok od [Dmitrija Soshnikova](http://soshnikov.com)

### Tréning GAN

GAN sa nazývajú **adversariálne** pretože medzi generátorom a diskriminátorom neustále prebieha súťaž. Počas nej sa zlepšujú generátor aj diskriminátor, takže sa sieť učí vytvárať čoraz kvalitnejšie obrázky.

Tréning prebieha v dvoch fázach:

* **Tréning diskriminátora**. Táto úloha je pomerne jednoduchá: pomocou generátora vytvoríme dávku obrázkov, označíme ich nulou, ktorá znamená falošný obrázok, a z vstupnej množiny vezmeme dávku obrázkov (s označením 1, teda skutočných obrázkov). Získame tak *stratu diskriminátora*, a vykonáme spätnú propagáciu.
* **Tréning generátora**. Je to o niečo zložitejšie, pretože priamo nepoznáme očakávaný výstup generátora. Vezmeme celú sieť GAN, ktorá pozostáva z generátora nasledovaného diskriminátorom, zadáme jej náhodné vektory a očakávame výsledok 1 (zodpovedajúci skutočným obrázkom). Potom zmrazíme parametre diskriminátora (nechceme, aby sa v tejto fáze trénoval), a vykonáme spätnú propagáciu.

Počas tohto procesu sa strata generátora ani diskriminátora výrazne neznižuje. V ideálnom prípade by mala oscilovať, čo by zodpovedalo zlepšovaniu výkonu oboch sietí.

## ✍️ Cvičenia: GAN

* [Zápisník GAN v TensorFlow/Keras](GANTF.ipynb)
* [Zápisník GAN v PyTorch](GANPyTorch.ipynb)

### Problémy pri tréningu GAN

Je známe, že tréning GAN je obzvlášť náročný. Tu je niekoľko problémov:

* **Kolaps módov**. Generátor vytvára úzky výber obrázkov, ktorými dokáže oklamať diskriminátor, namiesto toho, aby zachytil rozmanitosť trénovacích údajov.
* **Citlivosť na hyperparametre**. Často sa stáva, že GAN vôbec nekonverguje a potom náhle zníženie rýchlosti učenia vedie ku konvergencii.
* Udržiavanie **rovnováhy** medzi generátorom a diskriminátorom. V mnohých prípadoch môže strata diskriminátora pomerne rýchlo klesnúť na nulu, čo znemožní ďalší tréning generátora. Aby sme tomu predišli, môžeme nastaviť rôzne rýchlosti učenia pre generátor a diskriminátor alebo vynechať tréning diskriminátora, ak je jeho strata už príliš nízka.
* Tréning vo **vysokom rozlíšení**. Tento problém, podobne ako pri autokodéroch, vzniká preto, že rekonštrukcia príliš veľkého počtu vrstiev konvolučnej siete vedie k artefaktom. Zvyčajne sa rieši takzvaným **postupným rozširovaním**, pri ktorom sa najprv trénuje niekoľko vrstiev na obrázkoch s nízkym rozlíšením a potom sa ďalšie vrstvy „odomknú“ alebo pridajú. Ďalším riešením je pridať medzi vrstvy ďalšie prepojenia a trénovať naraz pri viacerých rozlíšeniach – podrobnosti nájdete v tomto článku: [článok o GAN s viacškálovým gradientom](https://arxiv.org/abs/1903.06048) .

## Prenos štýlu

GAN sú skvelým spôsobom tvorby umeleckých obrázkov. Ďalšou zaujímavou technikou je takzvaný **prenos štýlu**, , ktorý vezme jeden **obsahový obrázok**, a prekreslí ho v inom štýle pomocou filtrov z **štýlového obrázka**. 

Funguje to takto:
* Začneme obrázkom s náhodným šumom (alebo obsahovým obrázkom, ale na lepšie pochopenie je jednoduchšie začať s náhodným šumom)
* Naším cieľom je vytvoriť obrázok, ktorý sa bude podobať obsahovému aj štýlovému obrázku. Určujú to dve stratové funkcie:
   - **Strata obsahu** sa počíta na základe príznakov, ktoré CNN extrahuje z aktuálneho obrázka a obsahového obrázka v určitých vrstvách
   - **Strata štýlu** sa vypočíta medzi aktuálnym obrázkom a štýlovým obrázkom šikovným spôsobom pomocou Gramových matíc (viac podrobností nájdete v [ukážkovom zápisníku](StyleTransfer.ipynb))
* Aby bol obrázok hladší a odstránil sa šum, pridáme aj **stratu variácie**, ktorá počíta priemernú vzdialenosť medzi susednými pixelmi
* Hlavná optimalizačná slučka upravuje aktuálny obrázok pomocou gradientného zostupu (alebo iného optimalizačného algoritmu) s cieľom minimalizovať celkovú stratu, ktorá je váženým súčtom všetkých troch strát. 

## ✍️ Príklad: [Prenos štýlu](StyleTransfer.ipynb)

## Moderný prístup: modely na generovanie obrázkov dostupné ako hostovaná služba

Dnes je mnoho generátorov a editorov obrázkov založených na difúznych modeloch namiesto GAN. Difúzny model začína náhodným šumom a postupne ho odstraňuje, pričom sa riadi textovým pokynom. Ak si chcete vyskúšať takýto hostovaný model, voliteľné cvičenie [laboratórium modelov obrázkov MAI](../X1-MAIVision/README.md) ukazuje, ako generovať a upravovať obrázky. Vyžaduje účet Azure, používanie sa účtuje za každý obrázok a jeho funkčnosť bola overená naživo na jednom modeli 2026-12-11. Nenahrádza túto lekciu: tu sa naučíte, ako proti sebe trénujú generátor a diskriminátor.

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Záver

V tejto lekcii ste sa dozvedeli o GAN a o tom, ako ich trénovať. Spoznali ste aj osobitné výzvy, ktorým môže tento typ neurónovej siete čeliť, a niekoľko stratégií, ako ich prekonať.

## 🚀 Výzva

Prejdite si [zápisník o prenose štýlu](StyleTransfer.ipynb) a použite vlastné obrázky.

## Opakovanie a samoštúdium

Viac informácií o GAN nájdete v týchto zdrojoch:

* Marco Pasini, [10 ponaučení, ktoré som získal počas roka tréningu GAN](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), *de facto* architektúra GAN, ktorú stojí za to zvážiť
* [Tvorba generatívneho umenia pomocou GAN v Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Zadanie

Znovu si prejdite jeden z dvoch zápisníkov k tejto lekcii a natrénujte GAN na vlastných obrázkoch. Čo dokážete vytvoriť?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->