# Etická a zodpovedná umelá inteligencia

Tento kurz ste takmer dokončili a dúfam, že už jasne vidíte, že umelá inteligencia je založená na viacerých formálnych matematických metódach, ktoré nám umožňujú hľadať vzťahy v údajoch a trénovať modely tak, aby napodobňovali niektoré aspekty ľudského správania. V súčasnosti považujeme umelú inteligenciu za veľmi výkonný nástroj na získavanie vzorov z údajov a na využívanie týchto vzorov pri riešení nových problémov.

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

Vo vedecko-fantastických príbehoch však často vidíme situácie, v ktorých umelá inteligencia predstavuje nebezpečenstvo pre ľudstvo. Tieto príbehy sa zvyčajne sústreďujú na nejakú vzburu umelej inteligencie, keď sa rozhodne postaviť ľuďom. To naznačuje, že umelá inteligencia má nejaké emócie alebo sa dokáže rozhodovať spôsobom, ktorý jej vývojári nepredvídali.

Skutočné riziká sú všednejšie. Mnohé modely v tomto kurze využívajú numerické výpočty na učenie sa vzorov, zatiaľ čo iné systémy umelej inteligencie používajú symbolické pravidlá. Oba druhy môžu spôsobiť škodu v dôsledku zneužitia alebo chýb a rozhodnutí pri návrhu, aj keď nikto nemá v úmysle škodiť.

## Zásady zodpovednej umelej inteligencie

Aby sme predišli náhodnému alebo zámernému zneužitiu umelej inteligencie, spoločnosť Microsoft uvádza dôležité [Zásady zodpovednej umelej inteligencie](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste). Týchto šesť zásad je:

* **Spravodlivosť**: Systémy umelej inteligencie by mali zaobchádzať so všetkými ľuďmi spravodlivo. Model na výber uchádzačov, ktorý bol trénovaný na základe minulých rozhodnutí pri prijímaní, môže opakovať predchádzajúcu diskrimináciu. Skontrolujte trénovacie údaje a výsledky pre rôzne skupiny ľudí a zapojte ľudí, ktorých sa systém týka. Samotné vyváženie údajov nezaručuje spravodlivosť systému.
* **Spoľahlivosť a bezpečnosť**: Systémy umelej inteligencie by mali fungovať spoľahlivo a bezpečne. Modely robia chyby a na údajoch, ktoré sa líšia od údajov použitých pri testovaní, sa môžu správať inak. Testujte model v prostredí, v ktorom sa bude používať. Zamyslite sa nad tým, ako by mohol zlyhať, a pridajte ochranné opatrenia zodpovedajúce možnej ujme. Skóre modelu nie je vždy skutočnou pravdepodobnosťou: model, ktorý tvrdí, že si je „na 90 % istý“, môže mať pravdu menej než v 90 % prípadov.
* **Ochrana súkromia a bezpečnosť**: Systémy umelej inteligencie by mali byť bezpečné a rešpektovať súkromie. Model si môže zapamätať časti trénovacích údajov a neskôr ich odhaliť. Zhromažďujte iba citlivé údaje, ktoré potrebujete, kontrolujte, kto k nim má prístup, a posudzujte riziká počas celého životného cyklu systému. Trénovanie modelu na údajoch nezabezpečí ich súkromie.
* **Inkluzívnosť**: Systémy umelej inteligencie by mali posilňovať postavenie všetkých ľudí a zapájať ich bez ohľadu na ich pôvod. Pri navrhovaní a testovaní systému zapojte ľudí s rôznymi potrebami a zázemím vrátane ľudí so zdravotným postihnutím. Overte, či je systém prístupný a či dobre funguje pre skupiny, ktoré sa v údajoch vyskytujú zriedkavo.
* **Transparentnosť**: Systémy umelej inteligencie by mali byť zrozumiteľné. Informujte ľudí o tom, kedy sa používa umelá inteligencia, na čo slúži a aké má obmedzenia. Interpretovateľný model je taký, ktorého rozhodnutia ľudia dokážu vysvetliť. To je užitočné, samo osebe to však nedokazuje, že systém je bezpečný alebo spravodlivý.
* **Zodpovednosť**: Za systémy umelej inteligencie by mali niesť zodpovednosť ľudia. Určite, ktorí ľudia a organizácie zodpovedajú za rozhodnutia, monitorovanie a riešenie problémov. Ľudský dohľad funguje len vtedy, keď majú títo ľudia právomoc výsledok spochybniť alebo opraviť. Samotné zaradenie človeka do pracovného postupu nestačí.

## Nástroje na zodpovednú umelú inteligenciu

Spoločnosť Microsoft vyvinula [Responsible AI Toolbox](https://github.com/microsoft/responsible-ai-toolbox) , ktorý obsahuje súbor nástrojov:

* Panel interpretovateľnosti (InterpretML)
* Panel spravodlivosti (FairLearn)
* Panel analýzy chýb
* Panel zodpovednej umelej inteligencie, ktorý zahŕňa

   - EconML – nástroj na kauzálnu analýzu zameraný na otázky typu „čo keby“
   - DiCE – nástroj na kontrafaktuálnu analýzu, ktorý vám umožňuje zistiť, ktoré vlastnosti treba zmeniť, aby sa ovplyvnilo rozhodnutie modelu

Ďalšie informácie o etike umelej inteligencie nájdete v [tejto lekcii](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) v učebných osnovách strojového učenia, ktoré zahŕňajú zadania.

## Opakovanie a samoštúdium

Absolvujte tento [modul Learn](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) , aby ste sa dozvedeli viac o zodpovednej umelej inteligencii.

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->