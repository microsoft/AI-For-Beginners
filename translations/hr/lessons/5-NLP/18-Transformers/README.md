# Mehanizmi pažnje i transformatori

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Jedan od najvažnijih problema u području NLP-a jest **strojno prevođenje**, ključan zadatak na kojem se temelje alati kao što je Google Prevoditelj. U ovom ćemo se odjeljku usredotočiti na strojno prevođenje ili, općenitije, na bilo koji *zadatak prevođenja niz-u-niz* zadatak (koji se naziva i **transdukcija rečenica**).

Uz RNN-ove se prevođenje niz-u-niz ostvaruje pomoću dviju rekurentnih mreža, od kojih jedna, **enkoder**, sažima ulazni niz u skriveno stanje, dok druga mreža, **dekoder**, razvija to skriveno stanje u prevedeni rezultat. Ovaj pristup ima nekoliko problema:

* Završno stanje enkoderske mreže teško pamti početak rečenice, što dovodi do slabije kvalitete modela za duge rečenice
* Sve riječi u nizu imaju jednak utjecaj na rezultat. U stvarnosti, međutim, određene riječi u ulaznom nizu često imaju veći utjecaj na sekvencijske izlaze od drugih.

**Mehanizmi pažnje** omogućuju određivanje težine kontekstualnog utjecaja svakog ulaznog vektora na svako predviđanje izlaza RNN-a. To se ostvaruje stvaranjem prečaca između međustanja ulaznog i izlaznog RNN-a. Tako ćemo pri generiranju izlaznog simbola y<sub>t</sub>uzeti u obzir sva ulazna skrivena stanja h<sub>i</sub>s različitim težinskim koeficijentima &alpha;<sub>t,i</sub>.

![Slika koja prikazuje enkoder/dekoderski model s aditivnim slojem pažnje](../../../../../translated_images/hr/encoder-decoder-attention.7a726296894fb567.webp)

> Model enkodera i dekodera s aditivnim mehanizmom pažnje iz rada [Bahdanau i sur., 2015.](https://arxiv.org/pdf/1409.0473.pdf), naveden u [ovoj objavi na blogu](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Matrica pažnje {&alpha;<sub>i,j</sub>} prikazuje u kojoj mjeri određene ulazne riječi sudjeluju u generiranju zadane riječi u izlaznom nizu. U nastavku je primjer takve matrice:

![Slika koja prikazuje uzorak poravnanja pronađen pomoću RNNsearch-50, preuzeta od Bahdanaua – arviz.org](../../../../../translated_images/hr/bahdanau-fig3.09ba2d37f202a6af.webp)

> Slika iz rada [Bahdanau i sur., 2015.](https://arxiv.org/pdf/1409.0473.pdf) (sl. 3)

Mehanizmi pažnje zaslužni su za velik dio trenutačnog ili gotovo trenutačnog najsuvremenijeg razvoja NLP-a. Dodavanje pažnje, međutim, znatno povećava broj parametara modela, što je dovelo do problema s skaliranjem RNN-ova. Ključno ograničenje skaliranja RNN-ova jest to što rekurzivna priroda modela otežava grupiranje podataka u serije i paralelizaciju treniranja. U RNN-u svaki se element niza mora obrađivati sekvencijalnim redoslijedom, što znači da se obrada ne može jednostavno paralelizirati.

![Enkoder čita kineske znakove, dok dekoder stvara englesku frazu „Znanje je moć”.](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Slika iz [Googleova bloga](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Primjena mehanizama pažnje, zajedno s tim ograničenjem, dovela je do stvaranja danas poznatih i široko korištenih modela Transformer, od BERT-a (2018) do obitelji velikih jezičnih modela GPT.

## Modeli Transformer

Jedna od glavnih ideja transformatora jest izbjeći sekvencijalnu prirodu RNN-ova i stvoriti model koji se može paralelno trenirati. To se postiže primjenom dviju ideja:

* pozicijsko kodiranje
* korištenje mehanizma samopažnje za otkrivanje obrazaca umjesto RNN-ova (ili CNN-ova) (zato se rad u kojem su predstavljeni transformatori zove *[Pažnja je sve što vam treba](https://arxiv.org/abs/1706.03762)*

### Pozicijsko kodiranje/ugradnja

Ideja pozicijskog kodiranja je sljedeća. 
1. Pri korištenju RNN-ova relativni položaj tokena prikazuje se brojem koraka pa ga nije potrebno izričito prikazivati. 
2. Međutim, kad prijeđemo na pažnju, moramo znati relativne položaje tokena unutar niza. 
3. Da bismo dobili pozicijsko kodiranje, nizu tokena pridružujemo niz njihovih položaja u nizu (odnosno niz brojeva 0, 1, 2, ...; na slici u nastavku brojanje počinje od 1, što funkcionira na isti način).
4. Zatim položaj tokena spajamo s vektorom ugradnje tokena. Da bismo položajni (cijeli broj) pretvorili u vektor, možemo primijeniti različite pristupe:

* Ugradnja koja se može trenirati, slična ugradnji tokena. To je pristup koji ovdje razmatramo. Na tokene i njihove položaje primjenjujemo slojeve za ugradnju, čime dobivamo vektore ugradnje jednakih dimenzija, koje zatim zbrajamo.
* Funkcija fiksnog pozicijskog kodiranja, kako je predložena u izvornom radu.

<img src="../../../../../translated_images/hr/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Slika autora

Rezultat pozicijske ugradnje sadrži i izvorni token i njegov položaj unutar niza.

### Višeglava samopažnja

Zatim trebamo otkriti neke obrasce unutar niza. U tu svrhu transformatori koriste mehanizam **samopažnje** , koji je u osnovi pažnja primijenjena na isti niz kao ulaz i izlaz. Primjena samopažnje omogućuje nam da uzmemo u obzir **kontekst** unutar rečenice i uočimo koje su riječi međusobno povezane. Primjerice, možemo utvrditi na koje se riječi odnose zamjenice, kao što je *ono*, i uzeti u obzir kontekst:

![U rečenici „Životinja nije prešla ulicu jer je bila preumorna” pažnja riječi „je” najviše je usmjerena na „životinja”. Kad se riječ „preumorna” zamijeni riječju „široka”, pažnja je najviše usmjerena na „ulicu”.](../../../../../translated_images/hr/CoreferenceResolution.861924d6d384a7d6.webp)

> Slika s [Googleova bloga](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

U transformatorima koristimo **višeglavu pažnju** kako bismo mreži omogućili učenje nekoliko različitih vrsta ovisnosti, primjerice dugoročnih nasuprot kratkoročnim odnosima među riječima, koreferencija nasuprot drugim odnosima itd.

[Bilježnica za TensorFlow](TransformersTF.ipynb) sadrži više pojedinosti o implementaciji slojeva transformatora.

### Pažnja enkodera i dekodera

U transformatorima se pažnja koristi na dva mjesta:

* Za otkrivanje obrazaca u ulaznom tekstu pomoću samopažnje
* Za prevođenje niza – to je sloj pažnje između enkodera i dekodera.

Pažnja enkodera i dekodera vrlo je slična mehanizmu pažnje koji se koristi u RNN-ovima, kako je opisano na početku ovog odjeljka. Ovaj animirani dijagram objašnjava ulogu pažnje enkodera i dekodera.

![Animirani GIF koji prikazuje kako se provode izračuni u modelima Transformer.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Budući da se svaki ulazni položaj zasebno preslikava u svaki izlazni položaj, transformatori omogućuju bolju paralelizaciju od RNN-ova, što omogućuje mnogo veće i izražajnije jezične modele. Svaka glava pažnje može učiti različite odnose među riječima, čime se poboljšavaju naknadni zadaci obrade prirodnog jezika.

## BERT

**BERT** (dvosmjerne reprezentacije enkodera iz transformatora) vrlo je velika višeslojna mreža Transformer s 12 slojeva za *BERT-base*, i 24 sloja za *BERT-large*. Model se najprije predtrenira na velikom korpusu tekstualnih podataka (Wikipedija + knjige) nesuperviziranim treniranjem (predviđanjem maskiranih riječi u rečenici). Tijekom predtreniranjar model usvaja značajnu razinu jezičnog razumijevanja, koje se zatim može iskoristiti s drugim skupovima podataka finim podešavanjem. Taj se postupak naziva **transferno učenje**.

![BERT prima rečenicu s maskiranom riječju i predviđa tu riječ na temelju izlaza na maskiranom položaju.](../../../../../translated_images/hr/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Slika [izvor](http://jalammar.github.io/illustrated-bert/)

## ✍️ Vježbe: transformatori

Nastavite učiti u sljedećim bilježnicama:

* [Transformatori u PyTorchu](TransformersPyTorch.ipynb)
* [Transformatori u TensorFlowu](TransformersTF.ipynb)

## Zaključak

U ovoj ste lekciji naučili o transformatorima i mehanizmima pažnje, ključnim alatima u skupu alata za NLP. Postoje mnoge varijante arhitektura Transformer koje se mogu fino podesiti, uključujući BERT, DistilBERT, BigBird, GPT i druge. Za treniranje mnogih od tih arhitektura uz PyTorch dostupan je [paket HuggingFace](https://github.com/huggingface/) koji nudi repozitorij. Verzija Transformers v5 više ne podržava TensorFlow, stoga [bilježnica za TensorFlow](TransformersTF.ipynb) implementira blok transformatora pomoću Kerasa i ne koristi modele Hugging Face.

## 🚀 Izazov

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Ponavljanje i samostalno učenje

* [Objava na blogu](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), koja objašnjava klasični rad [Pažnja je sve što vam treba](https://arxiv.org/abs/1706.03762) o transformatorima.
* [Niz objava na blogu](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) o transformatorima s detaljnim objašnjenjem arhitekture.

## [Zadatak](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->