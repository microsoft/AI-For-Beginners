# Genetski algoritmi

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Genetski algoritmi** (GA) temelje se na **evolucijskom pristupu** umjetnoj inteligenciji, u kojoj populacija kandidatskih rješenja evoluira kako bi pronašla dobro rješenje. Genetski algoritmi ne jamče optimalan rezultat. Metodu je 1975. predložio [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Genetski algoritmi temelje se na sljedećim idejama:

* Valjana rješenja problema mogu se prikazati kao **geni**
* **Križanje** omogućuje nam kombiniranje dvaju rješenja kako bismo dobili novo valjano rješenje
* **Selekcija** služi za odabir optimalnijih rješenja pomoću neke **funkcije prilagođenosti**
* **Mutacije** uvode se kako bi destabilizirale optimizaciju i izvukle nas iz lokalnog minimuma

Ako želite implementirati genetski algoritam, potrebno je sljedeće:

 * Pronaći način kodiranja rješenja našeg problema pomoću **gena** g&in;&Gamma;
 * Na skupu gena &Gamma; trebamo definirati **funkciju prilagođenosti** fit: &Gamma;&rightarrow;**R**. Manje vrijednosti funkcije odgovaraju boljim rješenjima.
 * Definirati **križanje** mehanizam za kombiniranje dvaju gena radi dobivanja novog valjanog rješenja crossover: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Definirati **mutaciju** mehanizam mutate: &Gamma;&rightarrow;&Gamma;.

U mnogim slučajevima križanje i mutacija prilično su jednostavni algoritmi za manipuliranje genima kao numeričkim nizovima ili vektorima bitova.

Konkretna implementacija genetskog algoritma može se razlikovati od slučaja do slučaja, ali opća struktura je sljedeća:

1. Odaberite početnu populaciju G&subset;&Gamma;
2. Nasumično odaberite jednu od operacija koja će se izvesti u ovom koraku: križanje ili mutacija
3. **Križanje**:
  * Nasumično odaberite dva gena g<sub>1</sub>, g<sub>2</sub> &in; G
  * Izračunajte križanje g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Ako je fit(g)<fit(g<sub>1</sub>) ili fit(g)<fit(g<sub>2</sub>) - zamijenite odgovarajući gen u populaciji s g.
4. **Mutacija** - odaberite nasumični gen g&in;G i zamijenite ga s mutate(g)
5. Ponavljajte od 2. koraka dok ne dobijemo dovoljno malu vrijednost fit ili dok se ne dosegne ograničenje broja koraka.

## Uobičajeni zadaci

Zadaci koji se obično rješavaju genetskim algoritmima uključuju:

1. Optimizacija rasporeda
1. Optimalno pakiranje
1. Optimalno rezanje
1. Ubrzavanje iscrpnog pretraživanja

## ✍️ Vježbe: Genetski algoritmi

Nastavite učiti u sljedećim bilježnicama:

Idite na [ovu bilježnicu](Genetic.ipynb) kako biste vidjeli dva primjera uporabe genetskih algoritama:

1. Pravedna podjela blaga
1. Problem s 8 kraljica

## Zaključak

Genetski algoritmi upotrebljavaju se za rješavanje mnogih problema, uključujući logističke probleme i probleme pretraživanja. To je područje nadahnuto istraživanjima koja su povezala psihologiju i računalnu znanost. 

## 🚀 Izazov

„Genetske algoritme jednostavno je implementirati, ali njihovo je ponašanje teško razumjeti.” [izvor](https://wikipedia.org/wiki/Genetic_algorithm) Istražite kako biste pronašli implementaciju genetskog algoritma, primjerice za rješavanje Sudoku zagonetke, i objasnite kako funkcionira u obliku skice ili dijagrama toka.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Ponavljanje i samostalno učenje

Pogledajte [ovaj sjajan videozapis](https://www.youtube.com/watch?v=qv6UVOQ0F44) o tome kako računalo može naučiti igrati Super Mario pomoću neuronskih mreža treniranih genetskim algoritmima. Više ćemo naučiti o tome kako računalo uči igrati takve igre [u sljedećem odjeljku](../22-DeepRL/README.md).

## [Zadatak: Diofantska jednadžba](Diophantine.ipynb)

Cilj vam je riješiti takozvanu **Diofantsku jednadžbu** - jednadžbu s cjelobrojnim korijenima. Primjerice, razmotrite jednadžbu a+2b+3c+4d=30. Trebate pronaći cjelobrojne korijene koji zadovoljavaju tu jednadžbu.

*Ovaj zadatak nadahnut je [ovom objavom](https://habr.com/post/128704/).*

Savjeti:

1. Korijene možete ograničiti na interval [0;30]
1. Kao gen razmotrite uporabu popisa vrijednosti korijena

Upotrijebite [Diophantine.ipynb](Diophantine.ipynb) kao početnu točku.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->