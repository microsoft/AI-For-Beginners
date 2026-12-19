# Algoritmi genetici

## [Test înainte de curs](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Algoritmii genetici** (AG) se bazează pe o **abordare evolutivă** a IA, în care o populație de soluții candidate evoluează pentru a căuta o soluție bună. Algoritmii genetici nu garantează un rezultat optim. Metoda a fost propusă în 1975 de [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Algoritmii genetici se bazează pe următoarele idei:

* Soluțiile valide la problemă pot fi reprezentate ca **gene**
* **Încrucișarea** ne permite să combinăm două soluții pentru a obține o nouă soluție validă
* **Selecția** este utilizată pentru a selecta soluții mai bune folosind o **funcție de fitness**
* **Mutațiile** sunt introduse pentru a destabiliza optimizarea și a ne scoate din minimul local

Dacă doriți să implementați un algoritm genetic, aveți nevoie de următoarele:

 * Să găsim o metodă de codificare a soluțiilor problemei noastre folosind **gene** g&in;&Gamma;
 * Pe mulțimea genelor &Gamma; trebuie să definim o **funcție de fitness** fit: &Gamma;&rightarrow;**R**. Valorile mai mici ale funcției corespund unor soluții mai bune.
 * Să definim **încrucișarea** mecanism de combinare a două gene pentru a obține o nouă soluție validă crossover: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Să definim **mutația** mecanism de mutație mutate: &Gamma;&rightarrow;&Gamma;.

În multe cazuri, încrucișarea și mutația sunt algoritmi destul de simpli de manipulare a genelor sub formă de secvențe numerice sau vectori de biți.

Implementarea concretă a unui algoritm genetic poate varia de la un caz la altul, însă structura generală este următoarea:

1. Selectați o populație inițială G&subset;&Gamma;
2. Selectați aleatoriu una dintre operațiile care vor fi efectuate în acest pas: încrucișare sau mutație
3. **Încrucișare**:
  * Selectați aleatoriu două gene g<sub>1</sub>, g<sub>2</sub> &in; G
  * Calculați încrucișarea g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Dacă fit(g)<fit(g<sub>1</sub>) sau fit(g)<fit(g<sub>2</sub>) - înlocuiți gena corespunzătoare din populație cu g.
4. **Mutație** - selectați o genă aleatorie g&in;G și înlocuiți-o cu mutate(g)
5. Repetați începând de la pasul 2 până când obținem o valoare suficient de mică a lui fit sau până când este atinsă limita numărului de pași.

## Sarcini tipice

Printre sarcinile rezolvate de obicei cu ajutorul algoritmilor genetici se numără:

1. Optimizarea programării
1. Împachetarea optimă
1. Tăierea optimă
1. Accelerarea căutării exhaustive

## ✍️ Exerciții: Algoritmi genetici

Continuați procesul de învățare în următoarele notebookuri:

Accesați [acest notebook](Genetic.ipynb) pentru a vedea două exemple de utilizare a algoritmilor genetici:

1. Împărțirea echitabilă a comorii
1. Problema celor 8 regine

## Concluzie

Algoritmii genetici sunt utilizați pentru a rezolva multe probleme, inclusiv probleme de logistică și de căutare. Domeniul este inspirat de cercetări care au reunit subiecte din psihologie și informatică. 

## 🚀 Provocare

„Algoritmii genetici sunt simpli de implementat, dar comportamentul lor este dificil de înțeles.” [sursa](https://wikipedia.org/wiki/Genetic_algorithm) Căutați o implementare a unui algoritm genetic, de exemplu pentru rezolvarea unui puzzle Sudoku, și explicați cum funcționează printr-o schiță sau o diagramă de flux.

## [Test după curs](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Recapitulare și studiu individual

Urmăriți [acest videoclip grozav](https://www.youtube.com/watch?v=qv6UVOQ0F44) despre cum poate un computer să învețe să joace Super Mario folosind rețele neuronale antrenate cu algoritmi genetici. Vom afla mai multe despre cum învață un computer să joace jocuri de acest fel [în secțiunea următoare](../22-DeepRL/README.md).

## [Temă: Ecuația diofantină](Diophantine.ipynb)

Scopul vostru este să rezolvați așa-numita **ecuație diofantină** - o ecuație cu rădăcini întregi. De exemplu, considerați ecuația a+2b+3c+4d=30. Trebuie să găsiți rădăcinile întregi care satisfac această ecuație.

*Această temă este inspirată de [această postare](https://habr.com/post/128704/).*

Indicii:

1. Puteți considera că rădăcinile se află în intervalul [0;30]
1. Ca genă, puteți folosi lista valorilor rădăcinilor

Folosiți [Diophantine.ipynb](Diophantine.ipynb) ca punct de plecare.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->