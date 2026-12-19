# Klasifikácia viacerých tried pomocou perceptrónu

Laboratórna úloha z [učebných osnov AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Zadanie

Pomocou kódu, ktorý sme vytvorili v tejto lekcii na binárnu klasifikáciu ručne písaných číslic z MNIST, vytvorte klasifikátor viacerých tried, ktorý dokáže rozpoznať ľubovoľnú číslicu. Vypočítajte presnosť klasifikácie na trénovacej a testovacej množine a vypíšte maticu zámen.

## Rady

1. Pre každú číslicu vytvorte množinu údajov pre binárny klasifikátor „táto číslica verzus všetky ostatné číslice“.
1. Natrénujte 10 rôznych perceptrónov na binárnu klasifikáciu (jeden pre každú číslicu)
1. Definujte funkciu, ktorá klasifikuje vstupnú číslicu

> **Tip**: Ak spojíme váhy všetkých 10 perceptrónov do jednej matice, mali by sme byť schopní použiť všetkých 10 perceptrónov na vstupné číslice jedným násobením matíc. Najpravdepodobnejšiu číslicu potom môžeme nájsť jednoducho použitím funkcie `argmax` na výstupe.

## Spustenie zápisníka

Cvičenie začnite otvorením [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->