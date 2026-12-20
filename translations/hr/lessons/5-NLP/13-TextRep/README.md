# Prikaz teksta kao tenzora

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Klasifikacija teksta

U prvom dijelu ovog odjeljka usredotočit ćemo se na zadatak **klasifikacije teksta** . Upotrijebit ćemo skup podataka [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) , koji sadrži novinske članke poput sljedećega:

* Kategorija: Znanost/i tehnologija
* Naslov: Tvrtka iz Kentuckyja dobila potporu za istraživanje peptida (AP)
* Tekst: AP – Tvrtka koju je osnovao istraživač kemije na Sveučilištu u Louisvilleu dobila je potporu za razvoj...

Cilj će nam biti razvrstati novinski članak u jednu od kategorija na temelju teksta.

## Prikaz teksta

Ako želimo rješavati zadatke obrade prirodnog jezika (OPJ) neuronskim mrežama, potreban nam je neki način prikaza teksta kao tenzora. Računala već prikazuju tekstualne znakove kao brojeve koji se pomoću kodiranja kao što su ASCII ili UTF-8 povezuju s fontovima na zaslonu.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/hr/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Izvor slike](https://www.seobility.net/en/wiki/ASCII)

Kao ljudi, razumijemo što svako slovo **predstavlja**, i kako se svi znakovi povezuju u riječi rečenice. Međutim, računala sama po sebi nemaju takvo razumijevanje, pa neuronska mreža mora naučiti značenje tijekom treniranja.

Stoga možemo upotrijebiti različite pristupe za prikaz teksta:

* **Prikaz na razini znakova**, pri kojem tekst prikazujemo tako da svaki znak tretiramo kao broj. Ako u našem korpusu teksta imamo *C* različitih znakova, riječ *Bok* bila bi prikazana kao tenzor dimenzija 5 ×*C* . Svako slovo odgovaralo bi stupcu tenzora u kodiranju one-hot.
* **Prikaz na razini riječi**, pri kojem stvaramo **rječnik** svih riječi u tekstu, a zatim riječi prikazujemo kodiranjem one-hot. Taj je pristup donekle bolji jer svako slovo zasebno nema mnogo značenja, pa upotrebom semantičkih pojmova više razine – riječi – pojednostavljujemo zadatak neuronskoj mreži. Međutim, s obzirom na velik rječnik, moramo raditi s rijetkim tenzorima velike dimenzionalnosti.

Bez obzira na način prikaza, najprije moramo pretvoriti tekst u niz **tokena**, , pri čemu svaki token može biti znak, riječ ili ponekad čak i dio riječi. Zatim token pretvaramo u broj, obično pomoću **rječnika**, , a taj broj može se unijeti u neuronsku mrežu pomoću kodiranja one-hot.

## N-grami

U prirodnom jeziku precizno značenje riječi može se odrediti samo u kontekstu. Primjerice, značenja izraza *neuronska mreža* i *ribarska mreža* potpuno su različita. Jedan od načina da to uzmemo u obzir jest izgraditi model na parovima riječi i svaki par riječi promatrati kao zaseban token rječnika. Na taj će način rečenica *Volim ići u ribolov* biti prikazana sljedećim nizom tokena: *Volim ići*, *ići u*, *u ribolov*, *ribolov*. Problem je ovog pristupa to što se rječnik znatno povećava, a kombinacije poput *ići u ribolov* i *ići u kupovinu* prikazane su različitim tokenima, koji nemaju nikakvu semantičku sličnost unatoč istom glagolu.  

U nekim slučajevima možemo razmotriti i uporabu tri-grama – kombinacija triju riječi. Stoga se ovaj pristup često naziva **n-gramima**. . Ima smisla koristiti n-grame i s prikazom na razini znakova; u tom će slučaju n-grami otprilike odgovarati različitim slogovima.

## Vreća riječi i TF/IDF

Pri rješavanju zadataka poput klasifikacije teksta moramo moći prikazati tekst jednim vektorom fiksne veličine, koji ćemo upotrijebiti kao ulaz završnom gustom klasifikatoru. Jedan od najjednostavnijih načina za to jest kombinirati prikaze pojedinačnih riječi, primjerice njihovim zbrajanjem. Ako zbrojimo kodiranja one-hot za svaku riječ, dobit ćemo vektor frekvencija koji pokazuje koliko se puta svaka riječ pojavljuje u tekstu. Takav se prikaz teksta naziva **vreća riječi** (VR).

<img src="../../../../../translated_images/hr/bow.3811869cff59368d.webp" width="90%"/>

> Slika autora

Prikaz VR-om u osnovi pokazuje koje se riječi pojavljuju u tekstu i koliko ih ima, što doista može biti dobar pokazatelj o čemu je tekst. Primjerice, u političkom će se novinskom članku vjerojatno pojaviti riječi kao što su *predsjednik* i *država*, dok će se u znanstvenoj publikaciji pojaviti riječi poput *sudarač*, *otkriven*, i sl. Stoga frekvencije riječi u mnogim slučajevima mogu biti dobar pokazatelj sadržaja teksta.

Problem je s VR-om to što se određene česte riječi, poput *i*, *jest*, i sl., pojavljuju u većini tekstova i imaju najveće frekvencije, prikrivajući riječi koje su doista važne. Važnost tih riječi možemo smanjiti uzimanjem u obzir frekvencije pojavljivanja riječi u cijeloj zbirci dokumenata. To je glavna zamisao pristupa TF-/IDF, koji je detaljnije obrađen u bilježnicama priloženima uz ovu lekciju.

Međutim, nijedan od tih pristupa ne može u potpunosti uzeti u obzir **semantiku** teksta. Za to su nam potrebni snažniji modeli neuronskih mreža, o kojima ćemo govoriti kasnije u ovom odjeljku.

## ✍️ Vježbe: prikaz teksta

Nastavite učiti u sljedećim bilježnicama:

* [Prikaz teksta s PyTorchom](TextRepresentationPyTorch.ipynb)
* [Prikaz teksta s TensorFlowom](TextRepresentationTF.ipynb)

## Zaključak

Dosad smo proučili tehnike koje mogu dodijeliti različite težine frekvencijama riječi. Međutim, one ne mogu prikazati značenje ni redoslijed. Kao što je slavni lingvist J. R. Firth rekao 1935. godine: „Cjelokupno značenje riječi uvijek ovisi o kontekstu i nijedno proučavanje značenja izvan konteksta ne može se smatrati ozbiljnim.” Kasnije ćemo na tečaju naučiti kako jezičnim modeliranjem izdvojiti kontekstualne informacije iz teksta.

## 🚀 Izazov

Isprobajte još neke vježbe s vrećom riječi i različitim podatkovnim modelima. Inspiraciju biste mogli pronaći u ovom [natjecanju na Kaggleu](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Ponavljanje i samostalno učenje

Vježbajte svoje vještine s ugnježđenjima teksta i tehnikama vreće riječi na [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Zadatak: bilježnice](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->