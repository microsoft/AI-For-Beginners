# Clasificarea animalelor de companie Oxford folosind transferul învățării

Temă de laborator din [Curriculumul AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Sarcină

Imaginează-ți că trebuie să dezvolți o aplicație pentru o creșă de animale de companie, care să catalogheze toate animalele. Una dintre funcțiile excelente ale unei astfel de aplicații ar fi identificarea automată a rasei dintr-o fotografie. În această temă, vom folosi transferul învățării pentru a clasifica imagini cu animale de companie din viața reală, din [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) datasetul cu animale de companie.

## Setul de date

Vom folosi setul de date original [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) cu animale de companie, care conține 37 de rase diferite de câini și pisici.

Pentru a descărca setul de date, folosește acest fragment de cod:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Notebook de pornire

Începe laboratorul deschizând [OxfordPets.ipynb](OxfordPets.ipynb)

## Concluzie

Transferul învățării și rețelele preantrenate ne permit să rezolvăm relativ ușor probleme reale de clasificare a imaginilor. Totuși, rețelele preantrenate funcționează bine pe imagini de același tip, iar dacă începem să clasificăm imagini foarte diferite (de ex., imagini medicale), este probabil să obținem rezultate mult mai slabe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->