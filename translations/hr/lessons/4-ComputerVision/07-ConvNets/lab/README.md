# Klasifikacija lica kućnih ljubimaca

Laboratorijska vježba iz [nastavnog programa AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Zadatak

Zamislite da trebate razviti aplikaciju za prihvatilište kućnih ljubimaca koja bi katalogizirala sve ljubimce. Jedna od sjajnih značajki takve aplikacije bila bi automatsko prepoznavanje pasmine na temelju fotografije. To se može uspješno postići neuronskim mrežama.

Trebate uvježbati konvolucijsku neuronsku mrežu za klasifikaciju različitih pasmina mačaka i pasa pomoću **Pet Faces** skupa podataka.

## Skup podataka

Koristit ćemo [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), koji sadržava slike 37 različitih pasmina pasa i mačaka.

![Skup podataka s kojim ćemo raditi](../../../../../../translated_images/hr/data.50b2a9d5484bdbf0.webp)

Za preuzimanje skupa podataka upotrijebite ovaj isječak koda:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Napomena:** Slike skupa Oxford-IIIT Pet Dataset organizirane su prema nazivima datoteka (npr. `Abyssinian_1.jpg`, `Bengal_2.jpg`). Bilježnica sadrži kod za organiziranje tih slika u poddirektorije prema pasmini radi lakše klasifikacije.

## Pokretanje bilježnice

Započnite laboratorijsku vježbu otvaranjem [PetFaces.ipynb](PetFaces.ipynb)

## Zaključak

Uspjeli ste riješiti razmjerno složen problem klasifikacije slika od nule! Bilo je prilično mnogo klasa, a ipak ste uspjeli postići zadovoljavajuću točnost! Ima smisla mjeriti i točnost top-k jer je lako zamijeniti neke klase koje se ne razlikuju jasno čak ni ljudima.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->