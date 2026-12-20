# Višeklasna klasifikacija perceptronom

Laboratorijski zadatak iz [kurikuluma AI-ja za početnike](https://github.com/microsoft/ai-for-beginners).

## Zadatak

Koristeći kôd koji smo razvili u ovoj lekciji za binarnu klasifikaciju rukom pisanih znamenki iz skupa MNIST, izradite višeklasni klasifikator koji može prepoznati bilo koju znamenku. Izračunajte točnost klasifikacije na skupu za treniranje i testnom skupu te ispišite matricu zabune.

## Savjeti

1. Za svaku znamenku izradite skup podataka za binarni klasifikator „ova znamenka naspram svih ostalih znamenki”
1. Uvježbajte 10 različitih perceptrona za binarnu klasifikaciju (po jedan za svaku znamenku)
1. Definirajte funkciju koja će klasificirati ulaznu znamenku

> **Savjet**: Ako težine svih 10 perceptrona objedinimo u jednu matricu, trebali bismo moći primijeniti svih 10 perceptrona na ulazne znamenke jednim množenjem matrica. Najvjerojatniju znamenku zatim možemo pronaći jednostavnom primjenom `argmax` operacije na izlaz.

## Pokretanje bilježnice

Započnite laboratorijski zadatak otvaranjem [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->