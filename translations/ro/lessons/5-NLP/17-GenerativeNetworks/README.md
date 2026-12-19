# Rețele generative

## [Test înainte de lecție](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Rețelele neuronale recurente (RNN-urile) și variantele lor cu celule cu porți, precum celulele cu memorie pe termen scurt și lung (LSTM-urile) și unitățile recurente cu porți (GRU-urile) au oferit un mecanism pentru modelarea limbajului, deoarece pot învăța ordinea cuvintelor și pot prezice cuvântul următor dintr-o secvență. Acest lucru ne permite să folosim RNN-urile pentru **sarcini generative**, precum generarea obișnuită de text, traducerea automată și chiar descrierea imaginilor.

> ✅ Gândește-te la toate momentele în care ai beneficiat de sarcini generative, precum completarea textului în timp ce tastezi. Cercetează aplicațiile tale preferate pentru a vedea dacă au folosit RNN-uri.

În arhitectura RNN pe care am discutat-o în unitatea anterioară, fiecare unitate RNN producea următoarea stare ascunsă ca ieșire. Totuși, putem adăuga și o altă ieșire la fiecare unitate recurentă, ceea ce ne-ar permite să obținem o **secvență** (egală ca lungime cu secvența inițială). Mai mult, putem folosi unități RNN care nu primesc o intrare la fiecare pas, ci preiau doar un vector de stare inițial și apoi produc o secvență de ieșiri.

Acest lucru permite diferite arhitecturi neuronale, prezentate în imaginea de mai jos:

![Imagine care prezintă tipare uzuale ale rețelelor neuronale recurente.](../../../../../translated_images/ro/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Imagine din articolul de pe blog [Eficacitatea uimitoare a rețelelor neuronale recurente](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) de [Andrej Karpaty](http://karpathy.github.io/)

* **Unu-la-unu** este o rețea neuronală tradițională, cu o singură intrare și o singură ieșire
* **Unu-la-mai-multe** este o arhitectură generativă care primește o singură valoare de intrare și generează o secvență de valori de ieșire. De exemplu, dacă dorim să antrenăm o rețea de **descriere a imaginilor** care să producă o descriere textuală a unei imagini, putem folosi o imagine ca intrare, o putem trece printr-o CNN pentru a obține starea sa ascunsă, apoi putem folosi un lanț recurent pentru a genera descrierea cuvânt cu cuvânt
* **Mai-multe-la-unu** corespunde arhitecturilor RNN descrise în unitatea anterioară, precum clasificarea textului
* **Mai-multe-la-mai-multe**, sau **secvență-la-secvență** corespunde unor sarcini precum **traducerea automată**, în care prima RNN colectează toate informațiile din secvența de intrare în starea ascunsă, iar un alt lanț RNN desfășoară această stare în secvența de ieșire.

În această unitate, ne vom concentra asupra unor modele generative simple, care ne ajută să generăm text. Pentru simplitate, vom folosi tokenizarea la nivel de caracter.

Vom antrena această RNN să genereze text pas cu pas. La fiecare pas, vom prelua o secvență de caractere cu lungimea `nchars`, iar rețeaua va genera următorul caracter de ieșire pentru fiecare caracter de intrare:

![Imagine care prezintă un exemplu de generare cu RNN a cuvântului „HELLO”.](../../../../../translated_images/ro/rnn-generate.56c54afb52f9781d.webp)

La generarea textului (în timpul inferenței), începem cu un anumit **prompt**, care este trecut prin celulele RNN pentru a genera starea intermediară, apoi generarea începe pornind de la această stare. Generăm câte un caracter pe rând și transmitem starea și caracterul generat unei alte celule RNN pentru a genera următorul caracter, până când generăm suficiente caractere.

<img src="../../../../../translated_images/ro/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Imagine realizată de autor

## ✍️ Exerciții: Rețele generative

Continuă să înveți în următoarele notebookuri:

* [Rețele generative cu PyTorch](GenerativePyTorch.ipynb)
* [Rețele generative cu TensorFlow](GenerativeTF.ipynb)

## Generare flexibilă de text și temperatura

Ieșirea fiecărei celule RNN este o distribuție de probabilitate a caracterelor. Dacă alegem întotdeauna caracterul cu cea mai mare probabilitate ca următorul caracter din textul generat, textul poate ajunge adesea să se „învârtă în cerc” între aceleași secvențe de caractere, iar și iar, ca în acest exemplu:

```
today of the second the company and a second the company ...
```

Totuși, dacă analizăm distribuția de probabilitate pentru următorul caracter, este posibil ca diferența dintre câteva dintre cele mai mari probabilități să nu fie semnificativă; de exemplu, un caracter poate avea probabilitatea 0,2, iar altul 0,19 etc. De exemplu, când căutăm următorul caracter din secvența '*play*', următorul caracter poate fi la fel de bine fie un spațiu, fie **e** (ca în cuvântul *player*).

De aici rezultă că nu este întotdeauna „corect” să selectăm caracterul cu probabilitatea mai mare, deoarece alegerea celui cu a doua cea mai mare probabilitate ne poate conduce tot la un text cu sens. Este mai bine să **eșantionăm** caractere din distribuția de probabilitate furnizată de ieșirea rețelei. Putem folosi și un parametru, **temperatură**, care va aplatiza distribuția de probabilitate dacă dorim să adăugăm mai multă aleatoritate sau o va face mai abruptă dacă dorim să favorizăm caracterele cu cele mai mari probabilități.

Explorează modul în care este implementată această generare flexibilă de text în notebookurile indicate mai sus.

## Concluzie

Deși generarea textului poate fi utilă în sine, principalele beneficii vin din capacitatea de a genera text cu ajutorul RNN-urilor pornind de la un vector inițial de caracteristici. De exemplu, generarea textului este folosită ca parte a traducerii automate (secvență-la-secvență; în acest caz, vectorul de stare din *codificator* este folosit pentru a genera sau *decoda* mesajul tradus), ori pentru a genera descrierea textuală a unei imagini (caz în care vectorul de caracteristici ar proveni de la un extractor CNN).

## 🚀 Provocare

Parcurge câteva lecții Microsoft Learn despre acest subiect

* Generarea textului cu [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Test după lecție](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Recapitulare și studiu individual

Iată câteva articole pentru a-ți aprofunda cunoștințele

* Diferite abordări ale generării textului cu lanțuri Markov, LSTM și GPT-2: [articol de blog](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Exemplu de generare a textului în [documentația Keras](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Temă](lab/README.md)

Am văzut cum se generează text caracter cu caracter. În laborator, vei explora generarea textului la nivel de cuvânt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->