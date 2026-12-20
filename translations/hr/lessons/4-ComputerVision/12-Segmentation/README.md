# Segmentacija

Prethodno smo učili o detekciji objekata, koja nam omogućuje da pronađemo objekte na slici predviđanjem njihovih *graničnih okvira*. Međutim, za neke zadatke nisu nam potrebni samo granični okviri, već i preciznija lokalizacija objekata. Taj se zadatak naziva  **segmentacija**.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Segmentaciju možemo promatrati kao **klasifikaciju piksela**, dok za **svaki** piksel slike moramo predvidjeti njegovu klasu (*pozadina* jedna od klasa). Postoje dva glavna algoritma za segmentaciju:

* **Semantička segmentacija** određuje samo klasu piksela i ne razlikuje različite objekte iste klase
* **Segmentacija instanci** dijeli klase na različite instance.

Primjerice, ove su ovce različiti objekti u segmentaciji instanci, ali u semantičkoj segmentaciji sve su ovce prikazane jednom klasom.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/hr/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Slika iz [ovog bloga](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Postoje različite neuronske arhitekture za segmentaciju, ali sve imaju istu strukturu. Na neki je način slična autoenkoderu o kojem ste prije učili, no umjesto da rastavimo izvornu sliku, cilj nam je rastaviti **masku**. Dakle, mreža za segmentaciju sastoji se od sljedećih dijelova:

* **Enkoder** izdvaja značajke iz ulazne slike
* **Dekoder** pretvara te značajke u **sliku maske**, iste veličine, s brojem kanala koji odgovara broju klasa.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/hr/segm.92442f2cb42ff4fa.webp" width="80%">

> Slika iz [ove publikacije](https://arxiv.org/pdf/2001.05566.pdf)

Posebno valja spomenuti funkciju gubitka koja se upotrebljava za segmentaciju. Pri uporabi klasičnih autoenkodera potrebno je mjeriti sličnost između dviju slika, a za to možemo upotrijebiti srednju kvadratnu pogrešku (MSE) U tu svrhu. U segmentaciji svaki piksel ciljne slike maske predstavlja broj klase (kodiran one-hot kodiranjem duž treće dimenzije), pa trebamo upotrijebiti funkcije gubitka namijenjene klasifikaciji — gubitak unakrsne entropije, izračunan kao prosjek za sve piksele. Ako je maska binarna, upotrebljava se **gubitak binarne unakrsne entropije** (BCE) .

> ✅ One-hot kodiranje način je kodiranja oznake klase u vektor čija je duljina jednaka broju klasa. Pogledajte [ovaj članak](https://datagy.io/sklearn-one-hot-encode/) o toj tehnici.

## Segmentacija medicinskih snimki

U ovoj ćemo lekciji vidjeti segmentaciju na djelu tako što ćemo istrenirati mrežu da prepoznaje ljudske nevuse (poznate i kao madeži) na medicinskim snimkama. Izvor slika je baza dermoskopskih snimaka PH², opisana u radu [Mendonçe i suradnika iz 2013.](https://doi.org/10.1109/EMBC.2013.6610779). Prethodna poveznica na arhivu više nije dostupna, a trenutačna ovlaštena mogućnost preuzimanja i njezini uvjeti nisu provjereni. Prije nastavka pogledajte napomenu o postavljanju skupa podataka u jednoj od bilježnica. Ovaj skup podataka sadrži 200 slika triju klasa: tipični nevus, atipični nevus i melanom. Sve slike sadrže i pripadajuću **masku** koja ocrtava nevus.

> ✅ Ova je tehnika osobito prikladna za ovu vrstu medicinskog snimanja, ali koje biste druge primjene u stvarnom svijetu mogli zamisliti?

<img alt="navi" src="../../../../../translated_images/hr/navi.2f20b727910110ea.webp"/>

> Slika iz baze podataka PH<sup>2</sup> Database

Istrenirat ćemo model za segmentaciju bilo kojeg nevusa od pozadine.

## ✍️ Vježbe: semantička segmentacija

Otvorite bilježnice u nastavku kako biste saznali više o različitim arhitekturama za semantičku segmentaciju, uvježbali njihov rad i vidjeli ih na djelu.

* [Semantička segmentacija u Pytorchu](SemanticSegmentationPytorch.ipynb)
* [Semantička segmentacija u TensorFlowu](SemanticSegmentationTF.ipynb)

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Zaključak

Segmentacija je vrlo moćna tehnika za klasifikaciju slika koja nadilazi granične okvire i omogućuje klasifikaciju na razini piksela. Upotrebljava se u medicinskom snimanju, među ostalim područjima.

## 🚀 Izazov

Segmentacija tijela samo je jedan od uobičajenih zadataka koje možemo obavljati na slikama ljudi. Među ostalim važnim zadacima su **detekcija kostura** i **detekcija poze**. Isprobajte [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) biblioteku da biste vidjeli kako se detekcija poze može upotrebljavati.

## Ponavljanje i samostalno učenje

Ovaj [članak na Wikipediji](https://wikipedia.org/wiki/Image_segmentation) pruža dobar pregled različitih primjena ove tehnike. Samostalno saznajte više o podpodručjima segmentacije instanci i panoptičke segmentacije u ovom području istraživanja.

## [Zadatak](lab/README.md)

U ovoj laboratorijskoj vježbi isprobajte **segmentaciju ljudskog tijela** pomoću skupa podataka [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) s Kagglea.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->