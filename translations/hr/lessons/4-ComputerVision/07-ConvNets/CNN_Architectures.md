# Poznate arhitekture CNN-ova

### VGG-16

VGG-16 je mreža koja je 2014. postigla točnost od 92,7 % u klasifikaciji top-5 na ImageNetu. Ima sljedeću strukturu slojeva:

![Slojevi na ImageNetu](../../../../../translated_images/hr/vgg-16-arch1.d901a5583b3a51ba.webp)

Kao što možete vidjeti, VGG slijedi tradicionalnu piramidalnu arhitekturu, koja je niz konvolucijsko-pooling slojeva.

![Piramida ImageNeta](../../../../../translated_images/hr/vgg-16-arch.64ff2137f50dd49f.webp)

> Slika preuzeta s [Researchgatea](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet je obitelj modela koju je Microsoft Research predložio 2015. godine. Glavna je ideja ResNeta upotreba **rezidualnih blokova**:

<img src="../../../../../translated_images/hr/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Slika preuzeta iz [ovog rada](https://arxiv.org/pdf/1512.03385.pdf)

Razlog upotrebe identičnog prolaza jest da naš sloj predvidi **razliku** između rezultata prethodnog sloja i izlaza rezidualnog bloka – otuda naziv *rezidualni*. Te je blokove mnogo lakše trenirati, a slaganjem mnogih takvih blokova moguće je izgraditi vrlo duboke mreže (najčešće su varijante ResNet-50, ResNet-101 i ResNet-152, pri čemu broj označava broj slojeva).

O ovu mrežu možete razmišljati i kao o mreži koja može prilagoditi svoju složenost skupu podataka. U početku, dok tek počinjete trenirati mrežu, vrijednosti težina su male i većina signala prolazi kroz identične prolazne slojeve. Kako treniranje napreduje i težine postaju veće, važnost parametara mreže raste, a mreža se prilagođava potrebnoj izražajnoj moći kako bi ispravno klasificirala slike za treniranje.

### Google Inception

Arhitektura Google Inception ide korak dalje s tom idejom i gradi svaki sloj mreže kao kombinaciju nekoliko različitih putanja:

<img src="../../../../../translated_images/hr/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Slika preuzeta s [Researchgatea](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Ovdje trebamo istaknuti ulogu konvolucija 1x1 jer se na prvi pogled čine besmislenima. Zašto bismo trebali primijeniti filtar 1x1 na sliku? Međutim, treba imati na umu da konvolucijski filtri rade i s više kanala dubine (izvorno – bojama RGB, a u sljedećim slojevima – kanalima za različite filtre), a konvolucija 1x1 služi za miješanje tih ulaznih kanala pomoću različitih težina koje se mogu trenirati. Može se promatrati i kao smanjivanje uzorkovanja (udruživanjem) duž dimenzije kanala.

Evo [dobrog članka na blogu](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) o toj temi, kao i [izvornog rada](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet je obitelj modela smanjene veličine, prikladnih za mobilne uređaje. Upotrebljavajte ih ako imate ograničene resurse i možete žrtvovati nešto točnosti. Glavna je ideja na kojoj se temelje takozvana **dubinski separabilna konvolucija**, koja omogućuje prikaz konvolucijskih filtara kao kombinacije prostornih konvolucija i konvolucije 1x1 preko kanala dubine. Time se znatno smanjuje broj parametara, pa je mreža manja i lakše ju je trenirati s manje podataka.

Evo [dobrog članka na blogu o MobileNetu](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Zaključak

U ovoj ste cjelini naučili glavni koncept na kojem se temelje neuronske mreže za računalni vid – konvolucijske mreže. Arhitekture koje se upotrebljavaju u stvarnim sustavima za klasifikaciju slika, detekciju objekata, pa čak i generiranje slika, temelje se na CNN-ovima, samo s više slojeva i nekim dodatnim trikovima za treniranje.

## 🚀 Izazov

U priloženim bilježnicama pri dnu se nalaze napomene o tome kako postići veću točnost. Provedite nekoliko eksperimenata i provjerite možete li postići veću točnost.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Ponavljanje i samostalno učenje

Iako se CNN-ovi najčešće upotrebljavaju za zadatke računalnog vida, općenito su dobri za izdvajanje uzoraka fiksne veličine. Primjerice, ako radimo sa zvukovima, možda ćemo htjeti upotrijebiti CNN-ove za traženje određenih uzoraka u audio signalu – u tom bi slučaju filtri bili jednodimenzionalni (a ta bi se CNN mreža nazivala 1D-CNN). Ponekad se upotrebljava i 3D-CNN za izdvajanje značajki u višedimenzionalnom prostoru, primjerice određenih događaja koji se odvijaju u videozapisu – CNN može prepoznati određene obrasce promjene značajki tijekom vremena. Proučite i samostalno istražite druge zadatke za koje se mogu upotrebljavati CNN-ovi.

## [Zadatak](lab/README.md)

U ovom laboratoriju vaš je zadatak klasificirati različite pasmine mačaka i pasa. Te su slike složenije od skupa podataka MNIST i imaju veće dimenzije, a postoji i više od 10 klasa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->