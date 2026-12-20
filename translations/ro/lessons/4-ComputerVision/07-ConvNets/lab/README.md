# Clasificarea fețelor animalelor de companie

Temă de laborator din [Programa AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Sarcină

Imaginează-ți că trebuie să dezvolți o aplicație pentru o creșă de animale, în care să cataloghezi toate animalele. Una dintre funcțiile excelente ale unei astfel de aplicații ar fi identificarea automată a rasei pe baza unei fotografii. Acest lucru se poate realiza cu succes folosind rețele neuronale.

Trebuie să antrenezi o rețea neuronală convoluțională pentru a clasifica diferite rase de pisici și câini folosind **Pet Faces** datasetul.

## Setul de date

Vom folosi [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), care conține imagini cu 37 de rase diferite de câini și pisici.

![Setul de date cu care vom lucra](../../../../../../translated_images/ro/data.50b2a9d5484bdbf0.webp)

Pentru a descărca setul de date, folosește acest fragment de cod:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Notă:** Imaginile din Oxford-IIIT Pet Dataset sunt organizate după numele fișierului (de exemplu, `Abyssinian_1.jpg`, `Bengal_2.jpg`). Notebookul include cod pentru organizarea acestor imagini în subdirectoare specifice fiecărei rase, pentru a facilita clasificarea.

## Pornirea notebookului

Începe laboratorul deschizând [PetFaces.ipynb](PetFaces.ipynb)

## Concluzie

Ai rezolvat de la zero o problemă relativ complexă de clasificare a imaginilor! Au existat destul de multe clase și totuși ai reușit să obții o precizie rezonabilă! De asemenea, are sens să măsori precizia top-k, deoarece unele clase pot fi ușor confundate dacă nu sunt clar diferite nici pentru oameni.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->