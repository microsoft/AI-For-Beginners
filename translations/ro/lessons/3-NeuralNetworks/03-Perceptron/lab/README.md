# Clasificarea multi-clasă cu perceptronul

Temă de laborator din [Programa AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Sarcină

Folosind codul dezvoltat în această lecție pentru clasificarea binară a cifrelor scrise de mână din MNIST, creați un clasificator multi-clasă care să poată recunoaște orice cifră. Calculați acuratețea clasificării pe seturile de antrenare și de testare și afișați matricea de confuzie.

## Sugestii

1. Pentru fiecare cifră, creați un set de date pentru clasificatorul binar „această cifră vs. toate celelalte cifre”
1. Antrenați 10 perceptroni diferiți pentru clasificarea binară (câte unul pentru fiecare cifră)
1. Definiți o funcție care să clasifice o cifră dată ca intrare

> **Sugestie**: Dacă combinăm ponderile tuturor celor 10 perceptroni într-o singură matrice, ar trebui să putem aplica toți cei 10 perceptroni cifrelor de intrare printr-o singură înmulțire de matrice. Cifra cea mai probabilă poate fi apoi găsită doar prin aplicarea `argmax` operației asupra ieșirii.

## Pornirea notebookului

Începeți laboratorul deschizând [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->