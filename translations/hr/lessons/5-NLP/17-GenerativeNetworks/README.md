# Generativne mreže

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Ponavljajuće neuronske mreže (RNNs) i njihove varijante s upravljanim ćelijama, kao što su ćelije dugoročnog kratkoročnog pamćenja (LSTMs) i upravljane ponavljajuće jedinice (GRUs) omogućile su modeliranje jezika jer mogu naučiti redoslijed riječi i predviđati sljedeću riječ u nizu. To nam omogućuje da RNNs upotrebljavamo za **generativne zadatke**, kao što su uobičajeno generiranje teksta, strojno prevođenje, pa čak i opisivanje slika.

> ✅ Razmislite o svim trenucima kada su vam koristili generativni zadaci, poput dovršavanja teksta tijekom tipkanja. Istražite svoje omiljene aplikacije da biste vidjeli koriste li RNNs.

U arhitekturi RNN-a o kojoj smo raspravljali u prethodnoj cjelini, svaka RNN jedinica proizvodila je sljedeće skriveno stanje kao izlaz. Međutim, svakoj ponavljajućoj jedinici možemo dodati i još jedan izlaz, što bi nam omogućilo da proizvedemo **niz** (koji je jednake duljine kao izvorni niz). Osim toga, možemo upotrebljavati RNN jedinice koje ne primaju ulaz u svakom koraku, već uzimaju samo neki početni vektor stanja, a zatim proizvode niz izlaza.

To omogućuje različite neuronske arhitekture prikazane na slici u nastavku:

![Slika koja prikazuje uobičajene obrasce ponavljajućih neuronskih mreža.](../../../../../translated_images/hr/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Slika iz objave na blogu [Neobična učinkovitost ponavljajućih neuronskih mreža](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) autora [Andreja Karpathyja](http://karpathy.github.io/)

* **Jedan-na-jedan** je tradicionalna neuronska mreža s jednim ulazom i jednim izlazom
* **Jedan-prema-više** je generativna arhitektura koja prihvaća jednu ulaznu vrijednost i generira niz izlaznih vrijednosti. Na primjer, ako želimo uvježbati **mrežu za opisivanje slika** koja bi proizvela tekstualni opis slike, kao ulaz možemo dati sliku, provesti je kroz CNN kako bismo dobili njezino skriveno stanje, a zatim dopustiti ponavljajućem nizu da generira opis riječ po riječ
* **Više-prema-jedan** odgovara arhitekturama RNN-a koje smo opisali u prethodnoj cjelini, poput klasifikacije teksta
* **Više-prema-više**, ili **niz-prema-nizu** odgovara zadacima kao što je **strojno prevođenje**, gdje prvi RNN prikuplja sve informacije iz ulaznog niza u skriveno stanje, a drugi niz RNN-ova razmotava to stanje u izlazni niz.

U ovoj ćemo se cjelini usredotočiti na jednostavne generativne modele koji nam pomažu generirati tekst. Radi jednostavnosti upotrebljavat ćemo tokenizaciju na razini znakova.

Uvježbat ćemo ovaj RNN da generira tekst korak po korak. U svakom ćemo koraku uzeti niz znakova duljine `nchars`i zatražiti od mreže da za svaki ulazni znak generira sljedeći izlazni znak:

![Slika koja prikazuje primjer generiranja riječi 'HELLO' pomoću RNN-a.](../../../../../translated_images/hr/rnn-generate.56c54afb52f9781d.webp)

Pri generiranju teksta (tijekom zaključivanja), počinjemo s nekim **početnim tekstom**, koji se prosljeđuje kroz RNN ćelije kako bi se generiralo njegovo međustanje, a zatim generiranje počinje iz tog stanja. Generiramo jedan znak odjednom i prosljeđujemo stanje i generirani znak drugoj RNN ćeliji kako bismo generirali sljedeći, sve dok ne generiramo dovoljno znakova.

<img src="../../../../../translated_images/hr/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Slika autora

## ✍️ Vježbe: Generativne mreže

Nastavite učiti u sljedećim bilježnicama:

* [Generativne mreže uz PyTorch](GenerativePyTorch.ipynb)
* [Generativne mreže uz TensorFlow](GenerativeTF.ipynb)

## Meko generiranje teksta i temperatura

Izlaz svake RNN ćelije jest distribucija vjerojatnosti znakova. Ako za sljedeći znak u generiranom tekstu uvijek odaberemo znak s najvećom vjerojatnošću, tekst često može početi „kružiti” između istih nizova znakova iznova i iznova, kao u ovom primjeru:

```
today of the second the company and a second the company ...
```

Međutim, ako pogledamo distribuciju vjerojatnosti za sljedeći znak, razlika između nekoliko najvećih vjerojatnosti možda neće biti velika, npr. vjerojatnost jednog znaka može biti 0,2, a drugog 0,19 itd. Primjerice, pri odabiru sljedećeg znaka u nizu '*play*', sljedeći znak može jednako tako biti razmak ili **e** (kao u riječi *player*).

Iz toga zaključujemo da nije uvijek „pošteno” odabrati znak s većom vjerojatnošću jer i odabir drugog po redu može dovesti do smislenog teksta. Bolje je **uzorkovati** znakove iz distribucije vjerojatnosti koju daje izlaz mreže. Možemo upotrebljavati i parametar **temperatura**, koji će izravnati distribuciju vjerojatnosti ako želimo dodati više slučajnosti ili je učiniti strmijom ako se želimo više držati znakova s najvećom vjerojatnošću.

Istražite kako je ovo meko generiranje teksta implementirano u gore povezanim bilježnicama.

## Zaključak

Iako generiranje teksta može biti korisno samo po sebi, glavne prednosti proizlaze iz mogućnosti generiranja teksta pomoću RNN-ova iz nekog početnog vektora značajki. Primjerice, generiranje teksta upotrebljava se kao dio strojnog prevođenja (niz-prema-nizu, u ovom se slučaju vektor stanja iz *kodera* upotrebljava za generiranje ili *dekodiranje* prevedene poruke), ili za generiranje tekstualnog opisa slike (u kojem slučaju bi vektor značajki dolazio iz CNN ekstraktora).

## 🚀 Izazov

Naučite nešto o ovoj temi putem lekcija na Microsoft Learn

* Generiranje teksta uz [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Ponavljanje i samostalno učenje

Evo nekoliko članaka za proširenje znanja

* Različiti pristupi generiranju teksta pomoću Markovljevih lanaca, LSTM-a i GPT-2: [objava na blogu](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Primjer generiranja teksta u [dokumentaciji za Keras](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Zadatak](lab/README.md)

Vidjeli smo kako generirati tekst znak po znak. U laboratorijskoj vježbi istražit ćete generiranje teksta na razini riječi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->