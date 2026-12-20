# Rekurentne neuronske mreže

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/31)

U prethodnim smo odjeljcima koristili bogate semantičke prikaze teksta i jednostavan linearni klasifikator povrh ugrađivanja. Ova arhitektura obuhvaća agregirano značenje riječi u rečenici, ali ne uzima u obzir **redoslijed** riječi jer se operacijom agregiranja povrh ugrađivanja ta informacija uklanja iz izvornog teksta. Budući da ti modeli ne mogu modelirati redoslijed riječi, ne mogu riješiti složenije ili dvosmislene zadatke kao što su generiranje teksta ili odgovaranje na pitanja.

Kako bismo obuhvatili značenje niza teksta, trebamo upotrijebiti drugu arhitekturu neuronske mreže, koja se naziva **rekurentna neuronska mreža**, ili RNN. U RNN-u prosljeđujemo rečenicu kroz mrežu jedan simbol po jedan, a mreža proizvodi neko **stanje**, koje zatim ponovno prosljeđujemo mreži zajedno sa sljedećim simbolom.

![RNN](../../../../../translated_images/hr/rnn.27f5c29c53d727b5.webp)

> Slika autora

S obzirom na ulazni niz tokena X<sub>0</sub>,...,X<sub>n</sub>, RNN stvara niz blokova neuronske mreže i trenira taj niz od početka do kraja pomoću povratnog širenja pogreške. Svaki blok mreže prima par (X<sub>i</sub>,S<sub>i</sub>) kao ulaz i proizvodi S<sub>i+1</sub> kao rezultat. Završno stanje S<sub>n</sub> ili (izlaz Y<sub>n</sub>) prosljeđuje se linearnom klasifikatoru kako bi se dobio rezultat. Svi blokovi mreže dijele iste težine i treniraju se od početka do kraja jednim prolaskom povratnog širenja pogreške.

Budući da se vektori stanja S<sub>0</sub>,...,S<sub>n</sub> prosljeđuju kroz mrežu, ona može naučiti sekvencijalne ovisnosti među riječima. Na primjer, kada se riječ *ne* pojavi negdje u nizu, mreža može naučiti negirati određene elemente vektora stanja, što rezultira negacijom.

> ✅ Budući da svi blokovi RNN-a na gornjoj slici dijele iste težine, mogu se prikazati i kao jedan blok (s desne strane) s rekurentnom povratnom vezom koja izlazno stanje mreže vraća na ulaz.

## Građa RNN ćelije

Pogledajmo kako je organizirana jednostavna RNN ćelija. Ona prima prethodno stanje S<sub>i-1</sub> i trenutačni simbol X<sub>i</sub> kao ulaze te mora proizvesti izlazno stanje S<sub>i</sub> (a ponekad nas zanima i neki drugi izlaz Y<sub>i</sub>, kao u slučaju generativnih mreža).

Jednostavna RNN ćelija sadrži dvije matrice težina: jedna transformira ulazni simbol (nazovimo je W), a druga transformira ulazno stanje (H). U tom se slučaju izlaz mreže računa kao &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), gdje &sigma; je aktivacijska funkcija, a b dodatni pomak.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/hr/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Slika autora

U mnogim se slučajevima ulazni tokeni prosljeđuju kroz sloj ugrađivanja prije ulaska u RNN kako bi se smanjila dimenzionalnost. U tom slučaju, ako je dimenzija ulaznih vektora *emb_size*, a dimenzija vektora stanja *hid_size* – veličina matrice W je *emb_size*&times;*hid_size*, a veličina matrice H je *hid_size*&times;*hid_size*.

## Dugoročno kratkoročno pamćenje (LSTM)

Jedan od glavnih problema klasičnih RNN-ova takozvani je problem **nestajućih gradijenata** . Budući da se RNN-ovi treniraju od početka do kraja jednim prolaskom povratnog širenja pogreške, teško je propagirati pogrešku do prvih slojeva mreže, pa mreža ne može naučiti odnose između udaljenih tokena. Jedan od načina da se izbjegne taj problem jest uvođenje **izričitog upravljanja stanjem** pomoću takozvanih **vrata**. . Postoje dvije dobro poznate arhitekture te vrste: **dugoročno kratkoročno pamćenje** (LSTM) i **jedinica s upravljanim prolazom** (GRU).

![Slika koja prikazuje primjer ćelije dugoročnog kratkoročnog pamćenja](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Izvor slike još nije određen

LSTM mreža organizirana je slično kao RNN, ali postoje dva stanja koja se prosljeđuju iz sloja u sloj: trenutačno stanje C i skriveni vektor H. U svakoj se jedinici skriveni vektor H<sub>i</sub> spaja s ulazom X<sub>i</sub>, a zajedno upravljaju onime što se događa sa stanjem C putem **vrata**. . Svaka su vrata neuronska mreža sa sigmoidnom aktivacijom (čiji je izlaz u rasponu [0,1]), što se može smatrati bitovnom maskom kada se pomnoži s vektorom stanja. Sljedeća su vrata (slijeva nadesno na gornjoj slici):

* Vrata **zaboravljanja** primaju skriveni vektor i određuju koje komponente vektora C trebamo zaboraviti, a koje propustiti.
* Ulazna **vrata** uzimaju neke informacije iz ulaznih i skrivenih vektora te ih umeću u stanje.
* Izlazna **vrata** transformiraju stanje linearnim slojem s aktivacijom *tanh* , a zatim odabiru neke njegove komponente pomoću skrivenog vektora H<sub>i</sub> kako bi proizvela novo stanje C<sub>i+1</sub>.

Komponente stanja C mogu se smatrati zastavicama koje se mogu uključiti i isključiti. Primjerice, kada naiđemo na ime *Alice* u nizu, možemo pretpostaviti da se odnosi na ženski lik i podići zastavicu u stanju koja označava da se u rečenici nalazi imenica ženskog roda. Kada poslije naiđemo na izraze *i Tom*, podići ćemo zastavicu koja označava da imamo imenicu u množini. Manipuliranjem stanjem možemo, dakle, pratiti gramatička svojstva dijelova rečenice.

> ✅ Izvrstan je izvor za razumijevanje unutarnjeg ustroja LSTM-a ovaj odličan članak [Razumijevanje LSTM mreža](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) autora Christophera Olaha.

## Dvosmjerni i višeslojni RNN-ovi

Razgovarali smo o rekurentnim mrežama koje rade u jednom smjeru, od početka niza do njegova kraja. To djeluje prirodno jer nalikuje načinu na koji čitamo i slušamo govor. Međutim, budući da u mnogim praktičnim slučajevima imamo nasumičan pristup ulaznom nizu, može imati smisla izvoditi rekurentne izračune u oba smjera. Takve se mreže nazivaju **dvosmjernim** RNN-ovima. Pri radu s dvosmjernom mrežom potrebna su nam dva vektora skrivenog stanja, po jedan za svaki smjer.

Rekurentna mreža, jednosmjerna ili dvosmjerna, prepoznaje određene obrasce unutar niza i može ih pohraniti u vektor stanja ili proslijediti u izlaz. Kao i kod konvolucijskih mreža, možemo izgraditi još jedan rekurentni sloj povrh prvoga kako bismo prepoznali obrasce više razine i nadogradili obrasce niže razine koje je izdvojio prvi sloj. Tako dolazimo do pojma **višeslojnog RNN-a** koji se sastoji od dvije ili više rekurentnih mreža, pri čemu se izlaz prethodnog sloja prosljeđuje sljedećem sloju kao ulaz.

![Slika višeslojnog RNN-a s dugoročnim kratkoročnim pamćenjem](../../../../../translated_images/hr/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Slika preuzeta iz [ove izvrsne objave](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) autora Fernanda Lópeza*

## ✍️ Vježbe: ugrađivanja

Nastavite učiti u sljedećim bilježnicama:

* [RNN-ovi s PyTorchom](RNNPyTorch.ipynb)
* [RNN-ovi s TensorFlowom](RNNTF.ipynb)

## Zaključak

U ovoj smo cjelini vidjeli da se RNN-ovi mogu upotrebljavati za klasifikaciju nizova, no zapravo mogu obavljati mnogo više zadataka, kao što su generiranje teksta, strojno prevođenje i drugi. Tim ćemo se zadacima baviti u sljedećoj cjelini.

## 🚀 Izazov

Pročitajte literaturu o LSTM-ovima i razmotrite njihovu primjenu:

- [Mreža dugoročnog kratkoročnog pamćenja s rešetkom](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Pogledaj, obrati pažnju i opiši: generiranje opisa slika neuronskom mrežom
s vizualnom pažnjom](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Ponavljanje i samostalno učenje

- [Razumijevanje LSTM mreža](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) autora Christophera Olaha.

## [Zadatak: bilježnice](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->