# Reprezentácia textu ako tenzorov

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Klasifikácia textu

Počas prvej časti tejto sekcie sa budeme venovať úlohe **klasifikácie textu** . Použijeme [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) dataset, ktorý obsahuje spravodajské články, ako napríklad:

* Kategória: Sci/Tech
* Názov: Ky. Spoločnosť získala grant na výskum peptidov (AP)
* Text: Spoločnosť, ktorú založil výskumník v oblasti chémie na Univerzite v Louisville, získala grant na vývoj...

Naším cieľom bude klasifikovať spravodajský článok do jednej z kategórií na základe textu.

## Reprezentácia textu

Ak chceme riešiť úlohy spracovania prirodzeného jazyka (NLP) pomocou neurónových sietí, potrebujeme nejaký spôsob, ako reprezentovať text ako tenzory. Počítače už teraz reprezentujú textové znaky ako čísla, ktoré sa pomocou kódovaní, ako sú ASCII alebo UTF-8, mapujú na písma na obrazovke.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/sk/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Zdroj obrázka](https://www.seobility.net/en/wiki/ASCII)

Ako ľudia chápeme, čo každé písmeno **predstavuje**, a ako sa všetky znaky spájajú do slov vo vete. Počítače však samy osebe takémuto významu nerozumejú a neurónová sieť sa ho musí naučiť počas trénovania.

Pri reprezentácii textu preto môžeme použiť rôzne prístupy:

* **Reprezentácia na úrovni znakov**, pri ktorej reprezentujeme text tak, že každý znak považujeme za číslo. Ak máme *C* rôznych znakov v našom textovom korpuse, slovo *Hello* by bolo reprezentované tenzorom 5 ×*C* . Každé písmeno by zodpovedalo stĺpcu tenzora v one-hot kódovaní.
* **Reprezentácia na úrovni slov**, pri ktorej vytvoríme **slovník** všetkých slov v našom texte a potom budeme slová reprezentovať pomocou one-hot kódovania. Tento prístup je do istej miery lepší, pretože každé písmeno samo osebe nemá veľký význam, a tak použitím sémantických konceptov vyššej úrovne – slov – zjednodušujeme úlohu neurónovej siete. Vzhľadom na veľkú veľkosť slovníka však musíme pracovať s riedkymi tenzormi s vysokou dimenziou.

Bez ohľadu na reprezentáciu musíme najprv previesť text na sekvenciu **tokenov**, pričom každý token je znak, slovo alebo niekedy aj časť slova. Potom token prevedieme na číslo, zvyčajne pomocou **slovníka**, a toto číslo možno zadať do neurónovej siete pomocou one-hot kódovania.

## N-gramy

V prirodzenom jazyku možno presný význam slov určiť iba v kontexte. Napríklad významy výrazov *neurónová sieť* a *rybárska sieť* sa úplne líšia. Jedným zo spôsobov, ako to zohľadniť, je zostaviť model na dvojiciach slov a považovať dvojice slov za samostatné tokeny slovníka. Takto bude veta *Ja rád chodím na ryby* reprezentovaná nasledujúcou sekvenciou tokenov: *Ja rád*, *rád chodím*, *chodím na*, *na ryby*. Problémom tohto prístupu je, že veľkosť slovníka výrazne narastá a kombinácie ako *ísť na ryby* a *ísť na nákupy* sú reprezentované rôznymi tokenmi, ktoré napriek rovnakému slovesu nezdieľajú žiadnu sémantickú podobnosť.  

V niektorých prípadoch môžeme zvážiť aj použitie tri-gramov – kombinácií troch slov. Tento prístup sa preto často nazýva **n-gramy**. Zmysel má aj používanie n-gramov pri reprezentácii na úrovni znakov; v takom prípade budú n-gramy približne zodpovedať jednotlivým slabikám.

## Model vrecka slov a TF/IDF

Pri riešení úloh, ako je klasifikácia textu, potrebujeme vedieť reprezentovať text jedným vektorom pevnej veľkosti, ktorý použijeme ako vstup do finálneho plne prepojeného klasifikátora. Jedným z najjednoduchších spôsobov, ako to dosiahnuť, je skombinovať reprezentácie jednotlivých slov, napríklad ich sčítaním. Ak sčítame one-hot kódovania jednotlivých slov, získame vektor frekvencií, ktorý ukazuje, koľkokrát sa každé slovo v texte vyskytuje. Takáto reprezentácia textu sa nazýva **model vrecka slov** (BoW).

<img src="../../../../../translated_images/sk/bow.3811869cff59368d.webp" width="90%"/>

> Obrázok od autora

BoW v podstate vyjadruje, ktoré slová sa v texte vyskytujú a v akom množstve, čo môže byť dobrým ukazovateľom toho, o čom text je. Politický spravodajský článok bude napríklad pravdepodobne obsahovať slová ako *prezident* a *krajina*, zatiaľ čo vedecká publikácia môže obsahovať výrazy ako *urýchľovač častíc*, *objavený*, a pod. Frekvencie slov tak môžu byť v mnohých prípadoch dobrým ukazovateľom obsahu textu.

Problémom BoW je, že niektoré bežné slová, ako napríklad *a*, *je*, a pod., sa vyskytujú vo väčšine textov a majú najvyššie frekvencie, čím zakrývajú skutočne dôležité slová. Dôležitosť týchto slov môžeme znížiť zohľadnením frekvencie, s akou sa slová vyskytujú v celej kolekcii dokumentov. To je hlavná myšlienka prístupu TF/IDF, ktorému sa podrobnejšie venujú zápisníky priložené k tejto lekcii.

Žiadny z týchto prístupov však nedokáže plne zohľadniť **sémantiku** textu. Na to potrebujeme výkonnejšie modely neurónových sietí, o ktorých budeme hovoriť neskôr v tejto sekcii.

## ✍️ Cvičenia: Reprezentácia textu

Pokračujte v štúdiu v nasledujúcich zápisníkoch:

* [Reprezentácia textu pomocou PyTorch](TextRepresentationPyTorch.ipynb)
* [Reprezentácia textu pomocou TensorFlow](TextRepresentationTF.ipynb)

## Záver

Doteraz sme sa venovali technikám, ktoré dokážu priradiť rôznym slovám váhu podľa ich frekvencie. Nedokážu však reprezentovať význam ani poradie slov. Ako povedal známy lingvista J. R. Firth v roku 1935: „Úplný význam slova je vždy podmienený kontextom a žiadnu štúdiu významu mimo kontextu nemožno brať vážne.“ Neskôr v kurze sa naučíme zachytávať kontextové informácie z textu pomocou jazykového modelovania.

## 🚀 Výzva

Vyskúšajte ďalšie cvičenia s použitím modelu vrecka slov a rôznych dátových modelov. Inšpirovať sa môžete touto [súťažou na Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Opakovanie a samoštúdium

Precvičte si svoje zručnosti s textovými embeddingmi a technikami modelu vrecka slov na [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Zadanie: Zápisníky](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->