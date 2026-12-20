# Spracovanie prirodzeného jazyka

![Prehľad úloh NLP v podobe čmáranice](../../../../translated_images/sk/ai-nlp.b22dcb8ca4707cea.webp)

V tejto časti sa zameriame na používanie neurónových sietí pri riešení úloh súvisiacich so **spracovaním prirodzeného jazyka (NLP)**. Existuje mnoho problémov NLP, ktoré chceme, aby počítače dokázali riešiť:

* **Klasifikácia textu** je typická klasifikačná úloha týkajúca sa textových sekvencií. Medzi príklady patrí klasifikácia e-mailových správ na spam a správy, ktoré nie sú spamom, alebo kategorizácia článkov na športové, obchodné, politické atď. Pri vývoji chatbotov tiež často potrebujeme pochopiť, čo chcel používateľ povedať – v tomto prípade riešime **klasifikáciu zámerov**. Pri klasifikácii zámerov často potrebujeme pracovať s mnohými kategóriami.
* **Analýza sentimentu** určuje sentiment textu. Môže ísť o klasifikačnú úlohu (napríklad pozitívny alebo negatívny sentiment) alebo regresnú úlohu (predpovedanie spojitej hodnoty). Pri **analýze sentimentu založenej na aspektoch** (ABSA)priraďujeme sentiment k rôznym aspektom, napríklad: *V tejto reštaurácii mi chutilo jedlo, ale atmosféra bola hrozná*.
* **Rozpoznávanie pomenovaných entít** (NER) označuje problém extrahovania určitých entít z textu. Napríklad môžeme potrebovať pochopiť, že vo fráze *Zajtra potrebujem letieť do Paríža* slovo *zajtra* označuje DÁTUM a *Paríž* je LOKALITA.  
* **Extrakcia kľúčových slov** je podobná rozpoznávaniu pomenovaných entít, ale potrebujeme automaticky extrahovať slová dôležité pre význam vety bez predchádzajúceho trénovania na konkrétnych typoch entít.
* **Klastrovanie textu** môže byť užitočné, keď chceme zoskupiť podobné vety, napríklad podobné požiadavky v konverzáciách s technickou podporou.
* **Odpovedanie na otázky** označuje schopnosť modelu odpovedať na konkrétnu otázku. Model dostane ako vstup úryvok textu a otázku a musí určiť miesto v texte, kde sa nachádza odpoveď na otázku (alebo niekedy vygenerovať text odpovede).
* **Generovanie textu** je schopnosť modelu vytvárať nový text. Možno ho považovať za klasifikačnú úlohu, ktorá predpovedá nasledujúce písmeno/alebo slovo na základe určitého *textového podnetu*. Pokročilé modely generovania textu, známe ako veľké jazykové modely (rodina GPT je jedným z príkladov, pozri [lekciu 20](./20-LangModels/README.md)), dokážu riešiť aj ďalšie úlohy NLP, napríklad klasifikáciu, pomocou techniky nazývanej [programovanie pomocou promptov](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) alebo [inžinierstvo promptov](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Zhrnutie textu** je technika, ktorú používame, keď chceme, aby počítač „prečítal“ dlhý text a zhrnul ho do niekoľkých viet.
* **Strojový preklad** možno považovať za kombináciu porozumenia textu v jednom jazyku a generovania textu v inom jazyku.

Spočiatku sa väčšina úloh NLP riešila tradičnými metódami, ako sú gramatiky. Pri strojovom preklade sa napríklad používali syntaktické analyzátory na prevod pôvodnej vety na syntaktický strom. Potom sa extrahovali vyššie sémantické štruktúry, ktoré reprezentovali význam vety, a na základe tohto významu a gramatiky cieľového jazyka sa vygeneroval výsledný text. V súčasnosti sa mnohé úlohy NLP riešia efektívnejšie pomocou neurónových sietí.

> Mnohé klasické metódy NLP sú implementované v knižnici [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) pre Python. Online je k dispozícii skvelá [kniha o NLTK](https://www.nltk.org/book/) , ktorá vysvetľuje, ako možno pomocou NLTK riešiť rôzne úlohy NLP.

V tomto kurze sa zameriame najmä na používanie neurónových sietí pri spracovaní prirodzeného jazyka a podľa potreby budeme používať NLTK.

Už sme sa naučili používať neurónové siete na prácu s tabuľkovými údajmi a obrázkami. Hlavný rozdiel medzi týmito typmi údajov a textom spočíva v tom, že text je sekvencia premenlivej dĺžky, zatiaľ čo veľkosť vstupu pri obrázkoch poznáme vopred. Konvolučné siete dokážu extrahovať vzory zo vstupných údajov, no vzory v texte sú zložitejšie. Napríklad zápor môže byť od podmetu oddelený ľubovoľným počtom slov (napr. *Nemám rád pomaranče*, oproti *Nemám rád tie veľké, farebné a chutné pomaranče*), pričom to stále treba interpretovať ako jeden vzor. Na spracovanie jazyka preto potrebujeme zaviesť nové typy neurónových sietí, ako sú *rekurentné siete* a *transformery*.

## Inštalácia knižníc

Požiadavky PyTorch (`requirements-pytorch.txt`) aj požiadavky TensorFlow (`requirements-tf.txt`) boli aktualizované pre aktuálne notebooky. Konkrétne:

* Notebooky PyTorch už nepoužívajú `torchtext`, ktorého [vývoj bol ukončený](https://docs.pytorch.org/text/stable/). Údaje načítavajú a slovníky vytvárajú pomocou malého `nlpdata.py` pomocného nástroja v priečinku každej lekcie. Vektory GloVe v notebooku s vloženiami pochádzajú z `gensim.downloader`.
* Notebooky TensorFlow používajú Keras 3 s verziami určenými v súbore [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Súbor neuvádza Hugging Face Transformers: [Transformers v5 odstraňuje backend TensorFlow](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), takže notebook s transformermi pre TensorFlow vytvára vlastný blok transformera a nedolaďuje modely Hugging Face BERT; na tento účel použite notebook PyTorch.
* `tensorflow_text` nemá balíky wheel pre Windows, preto sa inštaluje iba v systémoch Linux a macOS. Žiadny z notebookov TensorFlow ho nepotrebuje.
* `tensorflow-datasets` importuje `importlib_resources` ho, ale uvádza ho ako závislosť iba pre Python starší než 3.9, preto ho obsahujú tento súbor aj súbor požiadaviek kurzu. Zároveň určujú PyArrow 25.0.0, aby sa zachovala kompatibilita s prostredím kurzu, ktoré používa NumPy 1.26. Koreňový súbor požiadaviek teraz používa rovnakú verziu TensorFlow 2.21; v starších prostrediach TensorFlow 2.17 môže dôjsť ku konfliktu s protobufom (pozri [troubleshoot.md](../../troubleshoot.md)).
* Notebook TensorFlow na rozpoznávanie pomenovaných entít potrebuje súbor `ner_dataset.csv` zo stránky [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), ktorý si musíte stiahnuť do priečinka notebooku.

Používajte izolované prostredie a skontrolujte závislosti pre notebook, ktorý si vyberiete. Tieto dva frameworky majú samostatné požiadavky.

**PLNE VYKONANÉ:** Aktuálne požiadavky TensorFlow sa nainštalovali spolu s požiadavkami kurzu a Binder v prostredí Linux Docker s Pythonom 3.11.18 a 3.12.16, NumPy 1.26.4 a SciPy 1.13.1. Z koreňového priečinka repozitára `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` úspešne prebehlo všetkých osem offline kontrol vrátane prípravy množiny údajov, tokenizácie, trénovania a ukladania modelu.

**VYKONANÉ – ZÁKLADNÁ KONTROLA:** Staršie verzie týchto požiadaviek sa nainštalovali v Pythone 3.13. V ňom šesť notebookov TensorFlow Datasets a sedem notebookov PyTorch prešlo prvými šiestimi bunkami kódu.

**NESPUSTENÉ:** Notebooky NLP sa po aktualizácii zásobníka nespustili znova v plnom rozsahu. Niektoré sťahujú množiny údajov alebo predtrénované modely (notebook s vloženiami sťahuje približne 1,7 GB), čo môže vyžadovať značné miesto na disku a prístup k sieti.

> NLP s TensorFlow si môžete vyskúšať na stránke [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Poznámky k pomocnému kódu PyTorch

Pomocné nástroje PyTorch vyhradzujú index 0 na dopĺňanie a index 1 pre neznáme slová v slovníku množiny údajov. Pri použití externej slovnej zásoby bez `<unk>`, zadajte `unk` index pre `encode` a zabezpečte, aby model obsahoval zodpovedajúci riadok vloženia. Uvádzaná strata za epochu je priemer skalárnych strát dávok vážený podľa počtu vzoriek; straty sčítané pomocou redukcie sum sa delia počtom príkladov.

## Upozornenie týkajúce sa GPU

V tejto časti budeme v niektorých príkladoch trénovať pomerne veľké modely.
* **Používajte počítač s GPU**: Pri práci s veľkými modelmi odporúčame spúšťať notebooky na počítači s GPU, aby sa skrátil čas čakania.
* **Obmedzenia pamäte GPU**: Pri spúšťaní na GPU môže dôjsť k vyčerpaniu jej pamäte, najmä pri trénovaní veľkých modelov.
* **Spotreba pamäte GPU**: Množstvo pamäte GPU spotrebovanej počas trénovania závisí od rôznych faktorov vrátane veľkosti minibatchu.
* **Znížte veľkosť minibatchu**: Ak narazíte na problémy s pamäťou GPU, skúste ako jedno z možných riešení zmenšiť minibatch v kóde.
* **Uvoľňovanie pamäte GPU v TensorFlow**: Staršie verzie TensorFlow nemusia pri trénovaní viacerých modelov v rámci jedného jadra Pythonu správne uvoľňovať pamäť GPU. Efektívnejšie využívanie pamäte GPU môžete zabezpečiť nastavením TensorFlow tak, aby prideľoval pamäť GPU iba podľa potreby.
* **Zahrnutie kódu**: Ak chcete nastaviť TensorFlow tak, aby prideľoval pamäť GPU postupne, iba keď je to potrebné, vložte do notebookov nasledujúci kód:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Ak sa chcete dozvedieť viac o NLP z pohľadu klasického strojového učenia, navštívte [túto sústavu lekcií](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## V tejto časti
V tejto časti sa naučíme:

* [Reprezentácia textu ako tenzorov](13-TextRep/README.md)
* [Vkladanie slov](14-Embeddings/README.md)
* [Jazykové modelovanie](15-LanguageModeling/README.md)
* [Rekurentné neurónové siete](16-RNN/README.md)
* [Generatívne siete](17-GenerativeNetworks/README.md)
* [Transformery](18-Transformers/README.md)
* [Rozpoznávanie pomenovaných entít](19-NER/README.md)
* [Predtrénované veľké jazykové modely](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->