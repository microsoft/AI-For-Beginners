# Klasifikacija kućnih ljubimaca iz Oxforda primjenom prijenosnog učenja

Laboratorijski zadatak iz [programa AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Zadatak

Zamislite da trebate razviti aplikaciju za vrtić kućnih ljubimaca koja bi katalogizirala sve ljubimce. Jedna od odličnih značajki takve aplikacije bila bi automatsko prepoznavanje pasmine na temelju fotografije. U ovom ćemo zadatku upotrijebiti prijenosno učenje za klasifikaciju slika kućnih ljubimaca iz stvarnog svijeta iz [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) skupa podataka kućnih ljubimaca.

## Skup podataka

Upotrijebit ćemo izvorni [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) skup podataka kućnih ljubimaca, koji sadrži 37 različitih pasmina pasa i mačaka.

Za preuzimanje skupa podataka upotrijebite ovaj isječak koda:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Pokretanje bilježnice

Započnite laboratorijsku vježbu otvaranjem [OxfordPets.ipynb](OxfordPets.ipynb)

## Zaključak

Prijenosno učenje i unaprijed istrenirane mreže omogućuju nam da relativno lako rješavamo stvarne probleme klasifikacije slika. Međutim, unaprijed istrenirane mreže dobro rade sa slikama slične vrste, a ako počnemo klasificirati vrlo različite slike (npr. medicinske snimke), vjerojatno ćemo postići mnogo lošije rezultate.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->