# Antrenarea Mountain Car pentru a evada

Temă de laborator din [Programa AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Sarcină

Obiectivul tău este să antrenezi un agent RL să controleze [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) în Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/ro/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Mediul

Mountain Car constă într-o mașină prinsă într-o vale. Obiectivul este să ajungă la steagul de pe dealul din dreapta. Acțiunile sunt să accelereze spre stânga, să accelereze spre dreapta sau să nu accelereze. Observațiile sunt poziția și viteza. Fiecare pas are o recompensă de -1; un episod se încheie când se ajunge la obiectiv sau este întrerupt la limita de timp.

## Notebook de pornire

Începe laboratorul deschizând [MountainCar.ipynb](MountainCar.ipynb)

## Ce ai de făcut

Adaptează codul CartPole din lecție la Mountain Car. Gymnasium oferă tuturor mediilor aceeași interfață, dar algoritmul tău trebuie să se potrivească în continuare observațiilor, acțiunilor, recompenselor și condițiilor de încheiere ale fiecărui mediu. Mountain Car are două observații (poziția și viteza) și trei acțiuni, iar recompensele sale diferă de cele din CartPole.

După ce termini, testează politica antrenată în multe episoade distincte și compar-o cu baza de referință aleatorie din notebook. Notează seed-urile și setările, astfel încât și alții să poată repeta rularea.

## Concluzie

Gymnasium oferă tuturor mediilor aceeași interfață, așa că încercarea unui algoritm RL într-un mediu nou este adesea simplă. Totuși, trebuie să verifici dacă algoritmul se potrivește observațiilor, acțiunilor și recompenselor mediului.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->