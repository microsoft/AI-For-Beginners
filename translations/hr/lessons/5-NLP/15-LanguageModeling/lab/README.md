# Treniranje modela Skip-Gram

Laboratorijski zadatak iz [nastavnog programa AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Zadatak

U ovoj laboratorijskoj vježbi izazivamo vas da trenirate model Word2Vec koristeći tehniku Skip-Gram. Naučite mrežu s ugrađivanjem da predviđa susjedne riječi unutar prozora Skip-Gram širine $N$-tokena. Možete upotrijebiti [kod iz ove lekcije](../CBoW-TF.ipynb), uz manje izmjene.

## Skup podataka

Slobodno odaberite bilo koju knjigu. Mnogo besplatnih tekstova možete pronaći na [Project Gutenberg](https://www.gutenberg.org/), na primjer, ovdje je izravna poveznica na djelo [Alisa u zemlji čudesa](https://www.gutenberg.org/files/11/11-0.txt)) Lewisa Carrolla. Ili možete upotrijebiti Shakespeareove drame, koje možete dohvatiti pomoću sljedećeg koda:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Istražite!

Ako imate vremena i želite se detaljnije pozabaviti temom, pokušajte istražiti nekoliko stvari:

* Kako veličina vektorskog ugrađivanja utječe na rezultate?
* Kako različiti stilovi teksta utječu na rezultat?
* Odaberite nekoliko vrlo različitih vrsta riječi i njihove sinonime, dohvatite njihove vektorske prikaze, primijenite PCA kako biste smanjili dimenzionalnost na 2 i prikažite ih u 2D prostoru. Uočavate li neke obrasce?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->