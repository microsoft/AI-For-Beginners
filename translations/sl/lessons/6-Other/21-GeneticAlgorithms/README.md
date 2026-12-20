# Genetski algoritmi

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Genetski algoritmi** (GA) temeljijo na **evolucijskem pristopu** k umetni inteligenci, pri katerem se populacija kandidatnih rešitev razvija v iskanju dobre rešitve. Genetski algoritmi ne zagotavljajo optimalnega rezultata. Metodo je leta 1975 predlagal [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Genetski algoritmi temeljijo na naslednjih zamislih:

* Veljavne rešitve problema lahko predstavimo kot **gene**
* **Križanje** nam omogoča združevanje dveh rešitev v novo veljavno rešitev
* **Izbor** se uporablja za izbiro boljših rešitev z uporabo neke **funkcije primernosti**
* **Mutacije** se uvedejo za porušitev optimizacije in izhod iz lokalnega minimuma

Če želite implementirati genetski algoritem, potrebujete naslednje:

 * Poiskati način kodiranja rešitev našega problema z uporabo **genov** g&in;&Gamma;
 * Na množici genov &Gamma; moramo definirati **funkcijo primernosti** fit: &Gamma;&rightarrow;**R**. Manjše vrednosti funkcije ustrezajo boljšim rešitvam.
 * Za opredelitev **križanja** mehanizem za združevanje dveh genov v nov veljaven gen, crossover: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Za opredelitev **mutacije** mehanizem, mutate: &Gamma;&rightarrow;&Gamma;.

V mnogih primerih sta križanje in mutacija precej preprosta algoritma za obdelavo genov kot številskih zaporedij ali bitnih vektorjev.

Konkretna implementacija genetskega algoritma se lahko razlikuje od primera do primera, vendar je njegova splošna struktura naslednja:

1. Izberite začetno populacijo G&subset;&Gamma;
2. Naključno izberite eno od operacij, ki bodo izvedene v tem koraku: križanje ali mutacijo
3. **Križanje**:
  * Naključno izberite dva gena g<sub>1</sub>, g<sub>2</sub> &in; G
  * Izračunajte križanje g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Če je fit(g)<fit(g<sub>1</sub>) ali fit(g)<fit(g<sub>2</sub>) – zamenjajte ustrezni gen v populaciji z genom g.
4. **Mutacija** – izberite naključni gen g&in;G in ga zamenjajte z mutate(g)
5. Ponavljajte od 2. koraka, dokler ne dobimo dovolj majhne vrednosti funkcije fit ali ne dosežemo omejitve števila korakov.

## Značilne naloge

Genetski algoritmi se običajno uporabljajo za reševanje naslednjih nalog:

1. Optimizacija urnikov
1. Optimalno pakiranje
1. Optimalno razrezovanje
1. Pospeševanje izčrpnega iskanja

## ✍️ Vaje: genetski algoritmi

Nadaljujte učenje v naslednjih zvezkih:

Odprite [ta zvezek](Genetic.ipynb) za ogled dveh primerov uporabe genetskih algoritmov:

1. Pravična delitev zaklada
1. Problem osmih dam

## Zaključek

Genetski algoritmi se uporabljajo za reševanje številnih problemov, vključno z logističnimi problemi in problemi iskanja. To področje se zgleduje po raziskavah, ki so združile psihologijo in računalništvo. 

## 🚀 Izziv

»Genetske algoritme je preprosto implementirati, njihovo vedenje pa je težko razumeti.« [vir](https://wikipedia.org/wiki/Genetic_algorithm) Raziščite implementacijo genetskega algoritma, na primer za reševanje sudokujev, in razložite, kako deluje, s skico ali diagramom poteka.

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Ponovitev in samostojno učenje

Oglejte si [ta odličen videoposnetek](https://www.youtube.com/watch?v=qv6UVOQ0F44) o tem, kako se lahko računalnik nauči igrati Super Mario z uporabo nevronskih mrež, učenih z genetskimi algoritmi. Več o tem, kako se računalnik nauči igrati takšne igre, bomo izvedeli [v naslednjem razdelku](../22-DeepRL/README.md).

## [Naloga: diofantska enačba](Diophantine.ipynb)

Vaš cilj je rešiti tako imenovano **diofantsko enačbo** – enačbo s celoštevilskimi koreni. Oglejte si na primer enačbo a+2b+3c+4d=30. Poiskati morate celoštevilske korene, ki zadoščajo tej enačbi.

*Ta naloga se zgleduje po [tej objavi](https://habr.com/post/128704/).*

Namigi:

1. Korene lahko omejite na interval [0;30]
1. Kot gen uporabite seznam vrednosti korenov

Uporabite [Diophantine.ipynb](Diophantine.ipynb) kot izhodišče.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->