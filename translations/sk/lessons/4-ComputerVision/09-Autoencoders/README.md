# Autoenkodéry

Pri trénovaní CNN je jedným z problémov to, že potrebujeme veľa označených údajov. Pri klasifikácii obrázkov ich musíme ručne rozdeliť do rôznych tried, čo si vyžaduje veľa práce.

## [Kvíz pred lekciou](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Môžeme však chcieť na trénovanie extraktorov príznakov CNN použiť nespracované (neoznačené) údaje, čo sa nazýva **samo-supervidované učenie**. Namiesto označení použijeme tréningové obrázky ako vstup aj výstup siete. Hlavnou myšlienkou **autoenkodéra** je, že budeme mať **sieť enkodéra** ktorá prevedie vstupný obrázok do nejakého **latentného priestoru** (zvyčajne ide len o vektor s menším počtom prvkov), a potom **sieť dekodéra**, ktorej cieľom je zrekonštruovať pôvodný obrázok.

> ✅ [autoenkodér](https://wikipedia.org/wiki/Autoencoder) je „typ umelej neurónovej siete, ktorá sa používa na učenie efektívnych reprezentácií neoznačených údajov“.

Keďže autoenkodér trénujeme tak, aby zachytil čo najviac informácií z pôvodného obrázka a umožnil jeho presnú rekonštrukciu, sieť sa snaží nájsť najlepšie **vkladanie** vstupných obrázkov, ktoré zachytí ich význam.

![Schéma autoenkodéra](../../../../../translated_images/sk/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Obrázok z [blogu Keras](https://blog.keras.io/building-autoencoders-in-keras.html)

## Scenáre použitia autoenkodérov

Hoci sa rekonštrukcia pôvodných obrázkov sama osebe nemusí zdať užitočná, existuje niekoľko scenárov, v ktorých sú autoenkodéry obzvlášť užitočné:

* **Zmenšenie rozmerov obrázkov na účely vizualizácie** alebo **trénovanie reprezentácií obrázkov**. Autoenkodéry zvyčajne dosahujú lepšie výsledky než PCA, pretože zohľadňujú priestorovú povahu obrázkov a hierarchické príznaky.
* **Odstraňovanie šumu**, t. j. odstránenie šumu z obrázka. Keďže šum obsahuje veľa zbytočných informácií, autoenkodér ho nedokáže celý vtlačiť do pomerne malého latentného priestoru, a preto zachytí iba dôležitú časť obrázka. Pri trénovaní modelov na odstraňovanie šumu začíname pôvodnými obrázkami a ako vstup autoenkodéra používame obrázky s umelo pridaným šumom.
* **Zvýšenie rozlíšenia**, zvýšenie rozlíšenia obrázka. Začíname obrázkami s vysokým rozlíšením a ako vstup autoenkodéra používame obrázok s nižším rozlíšením.
* **Generatívne modely**. Po natrénovaní autoenkodéra možno časť dekodéra použiť na vytváranie nových objektov z náhodných latentných vektorov.

## Variational Autoencoders (VAE)

Tradičné autoenkodéry určitým spôsobom znižujú rozmer vstupných údajov a zisťujú dôležité príznaky vstupných obrázkov. Latentné vektory však často nedávajú veľký zmysel. Inými slovami, ak si vezmeme ako príklad súbor údajov MNIST, nie je jednoduché zistiť, ktoré číslice zodpovedajú rôznym latentným vektorom, pretože blízke latentné vektory nemusia nevyhnutne zodpovedať rovnakým čísliciam.

Na druhej strane, pri trénovaní *generatívnych* modelov je lepšie mať určitú predstavu o latentnom priestore. Táto myšlienka nás privádza k **variačnému autoenkodéru** (VAE).

VAE je autoenkodér, ktorý sa učí predpovedať *štatistické rozdelenie* latentných parametrov, takzvané **latentné rozdelenie**. Napríklad môžeme chcieť, aby boli latentné vektory normálne rozdelené so strednou hodnotou z<sub>stredná hodnota</sub> a štandardnou odchýlkou z<sub>sigma</sub> (stredná hodnota aj štandardná odchýlka sú vektory s určitým počtom rozmerov d). Enkodér vo VAE sa učí predpovedať tieto parametre a dekodér potom vezme náhodný vektor z tohto rozdelenia a zrekonštruuje objekt.

Zhrnutie:

 * Zo vstupného vektora predpovedáme `z_mean` a `z_log_sigma` (namiesto samotnej štandardnej odchýlky predpovedáme jej logaritmus)
 * Vzorkujeme vektor `sample` z rozdelenia N(z<sub>stredná hodnota</sub>,exp(z<sub>log\_sigma</sub>))
 * Dekodér sa pokúša dekódovať pôvodný obrázok pomocou `sample` ako vstupného vektora

 <img src="../../../../../translated_images/sk/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Obrázok z [tohto blogového príspevku](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) od Isaaka Dykemana

Variačné autoenkodéry používajú zložitú stratovú funkciu pozostávajúcu z dvoch častí:

* **Strata rekonštrukcie** je stratová funkcia, ktorá vyjadruje, nakoľko sa zrekonštruovaný obrázok podobá cieľovému obrázku (môže ísť o strednú kvadratickú chybu (MSE)). Ide o rovnakú stratovú funkciu ako pri bežných autoenkodéroch.
* **Strata KL**, ktorá zabezpečuje, aby rozdelenia latentných premenných zostali blízke normálnemu rozdeleniu. Vychádza z pojmu [Kullbackova-Leiblerova divergencia](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) — metrika na odhad podobnosti dvoch štatistických rozdelení.

Jednou z dôležitých výhod VAE je, že nám umožňujú pomerne jednoducho generovať nové obrázky, pretože vieme, z akého rozdelenia vzorkovať latentné vektory. Ak napríklad natrénujeme VAE s 2D latentným vektorom na MNIST, môžeme potom meniť zložky latentného vektora a získavať rôzne číslice:

<img alt="vaemnist" src="../../../../../translated_images/sk/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Obrázok od [Dmitrija Soshnikova](http://soshnikov.com)

Všimnite si, ako sa obrázky prelínajú, keď začneme získavať latentné vektory z rôznych častí priestoru latentných parametrov. Tento priestor môžeme vizualizovať aj v 2D:

<img alt="vaemnist cluster" src="../../../../../translated_images/sk/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Obrázok od [Dmitrija Soshnikova](http://soshnikov.com)

## ✍️ Cvičenia: autoenkodéry

Viac sa o autoenkodéroch dozviete v týchto súvisiacich notebookoch:

* [Autoenkodéry v TensorFlow](AutoencodersTF.ipynb)
* [Autoenkodéry v PyTorch](AutoEncodersPyTorch.ipynb)

Časť notebooku TensorFlow venovaná VAE používa zastarané rozhrania režimu grafov a nie je kompatibilná s Keras 3. Aktuálnu implementáciu nájdete v príklade [VAE v Keras](https://keras.io/examples/generative/vae/).

## Vlastnosti autoenkodérov

* **Špecifické pre údaje** – dobre fungujú iba s typom obrázkov, na ktorých boli natrénované. Ak napríklad natrénujeme sieť na zvýšenie rozlíšenia obrázkov kvetov, nebude dobre fungovať pri portrétoch. Dôvodom je, že sieť dokáže zvýšiť rozlíšenie obrázka tak, že využije jemné detaily príznakov naučených z tréningovej množiny.
* **Stratové** – zrekonštruovaný obrázok nie je rovnaký ako pôvodný. Povahu straty určuje *stratová funkcia* použitá počas trénovania
* Pracujú s **neoznačenými údajmi**

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Záver

V tejto lekcii ste sa oboznámili s rôznymi typmi autoenkodérov, ktoré sú k dispozícii odborníkom na umelú inteligenciu. Naučili ste sa ich vytvárať a používať na rekonštrukciu obrázkov. Oboznámili ste sa aj s VAE a jeho použitím na generovanie nových obrázkov.

## 🚀 Výzva

V tejto lekcii ste sa naučili používať autoenkodéry na prácu s obrázkami. Možno ich však použiť aj na hudbu! Pozrite si projekt Magenta [MusicVAE](https://magenta.tensorflow.org/music-vae) projekt, ktorý pomocou autoenkodérov učí rekonštruovať hudbu. Vyskúšajte niekoľko [experimentov](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) s touto knižnicou a zistite, čo dokážete vytvoriť.

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Opakovanie a samostatné štúdium

Ďalšie informácie o autoenkodéroch nájdete v týchto zdrojoch:

* [Tvorba autoenkodérov v Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Blogový príspevok na NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Vysvetlenie variačných autoenkodérov](https://kvfrans.com/variational-autoencoders-explained/)
* [Podmienené variačné autoenkodéry](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Zadanie

Na konci [tohto notebooku s použitím TensorFlow](AutoencodersTF.ipynb)nájdete „úlohu“ – použite ju ako zadanie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->