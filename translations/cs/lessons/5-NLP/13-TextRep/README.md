# Reprezentace textu jako tenzorů

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Klasifikace textu

V první části této sekce se zaměříme na úlohu **klasifikace textu** . Použijeme [datovou sadu AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) , která obsahuje například následující zpravodajské články:

* Kategorie: Věda/Tech
* Název: Firma z Kentucky získala grant na výzkum peptidů (AP)
* Text: AP – Firma založená výzkumníkem v oboru chemie na Univerzitě v Louisville získala grant na vývoj...

Naším cílem bude klasifikovat zpravodajský článek do jedné z kategorií na základě textu.

## Reprezentace textu

Pokud chceme řešit úlohy zpracování přirozeného jazyka (NLP) pomocí neuronových sítí, potřebujeme nějaký způsob, jak reprezentovat text jako tenzory. Počítače už nyní reprezentují textové znaky jako čísla, která se pomocí kódování, jako je ASCII nebo UTF-8, mapují na písma zobrazovaná na obrazovce.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/cs/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Zdroj obrázku](https://www.seobility.net/en/wiki/ASCII)

Jako lidé chápeme, co jednotlivá písmena **představují**, a jak se všechny znaky spojují do slov ve větě. Počítače samy o sobě však takové porozumění nemají a neuronová síť se musí význam naučit během trénování.

Při reprezentaci textu proto můžeme použít různé přístupy:

* **Reprezentace na úrovni znaků**, kdy text reprezentujeme tak, že každý znak považujeme za číslo. Pokud máme *C* různých znaků v textovém korpusu, slovo *Hello* by bylo reprezentováno tenzorem o rozměrech 5×*C* . Každé písmeno by odpovídalo sloupci tenzoru v reprezentaci one-hot.
* **Reprezentace na úrovni slov**, při níž vytvoříme **slovník** všech slov v textu a potom slova reprezentujeme pomocí kódování one-hot. Tento přístup je o něco lepší, protože jednotlivá písmena sama o sobě nemají velký význam, a použitím sémantických konceptů vyšší úrovně – slov – tak neuronové síti úlohu zjednodušíme. Vzhledem k velké velikosti slovníku se však musíme vypořádat s řídkými tenzory o vysoké dimenzi.

Bez ohledu na reprezentaci musíme text nejprve převést na posloupnost **tokenů**, , přičemž tokenem může být znak, slovo nebo někdy i část slova. Poté token převedeme na číslo, obvykle pomocí **slovníku**, a toto číslo lze do neuronové sítě zadat pomocí kódování one-hot.

## N-gramy

V přirozeném jazyce lze přesný význam slov určit pouze z kontextu. Například významy výrazů *neuronová síť* a *rybářská síť* se zcela liší. Jedním ze způsobů, jak to zohlednit, je založit model na dvojicích slov a považovat dvojice slov za samostatné tokeny slovníku. Věta *Rád chodím na ryby* bude tímto způsobem reprezentována následující posloupností tokenů: *Rád chodím*, *chodím na*, *na ryby*, *ryby*. Problémem tohoto přístupu je, že velikost slovníku výrazně narůstá a kombinace jako *chodím na ryby* a *chodím nakupovat* jsou reprezentovány různými tokeny, které spolu nesdílejí žádnou sémantickou podobnost, přestože obsahují stejné sloveso.  

V některých případech můžeme použít také trigramy – kombinace tří slov. Tento přístup se proto často nazývá **n-gramy**. Dává také smysl používat n-gramy s reprezentací na úrovni znaků; v takovém případě budou n-gramy zhruba odpovídat různým slabikám.

## Pytel slov a TF/IDF

Při řešení úloh, jako je klasifikace textu, musíme umět reprezentovat text jedním vektorem pevné velikosti, který použijeme jako vstup do výsledného klasifikátoru s plně propojenou vrstvou. Jedním z nejjednodušších způsobů je spojit jednotlivé reprezentace slov, například jejich sečtením. Pokud sečteme kódování one-hot jednotlivých slov, získáme vektor četností, který ukazuje, kolikrát se každé slovo v textu vyskytuje. Taková reprezentace textu se nazývá **pytel slov** (BoW).

<img src="../../../../../translated_images/cs/bow.3811869cff59368d.webp" width="90%"/>

> Obrázek vytvořil autor

Reprezentace BoW v podstatě zachycuje, která slova se v textu vyskytují a v jakém množství, což může skutečně napovědět, o čem text pojednává. Například politický zpravodajský článek bude pravděpodobně obsahovat slova jako *prezident* a *země*, zatímco vědecká publikace by mohla obsahovat například slova *urychlovač*, *objeven*, atd. Četnosti slov tak mohou být v mnoha případech dobrým ukazatelem obsahu textu.

Problémem BoW je, že některá běžná slova, jako *a*, *je*, atd., se vyskytují ve většině textů a mají nejvyšší četnosti, čímž zastírají slova, která jsou skutečně důležitá. Význam těchto slov můžeme snížit tím, že zohledníme četnost jejich výskytu v celé kolekci dokumentů. To je hlavní myšlenka přístupu TF/IDF, který je podrobněji popsán v noteboocích přiložených k této lekci.

Žádný z těchto přístupů však nedokáže plně zachytit **sémantiku** textu. K tomu potřebujeme výkonnější modely neuronových sítí, o nichž budeme hovořit později v této sekci.

## ✍️ Cvičení: Reprezentace textu

Pokračujte ve studiu v následujících noteboocích:

* [Reprezentace textu pomocí PyTorch](TextRepresentationPyTorch.ipynb)
* [Reprezentace textu pomocí TensorFlow](TextRepresentationTF.ipynb)

## Závěr

Dosud jsme se zabývali technikami, které dokážou přiřadit různým slovům váhu podle jejich četnosti. Nedokážou však reprezentovat význam ani pořadí. Jak řekl slavný lingvista J. R. Firth v roce 1935: „Úplný význam slova vždy závisí na kontextu a žádné zkoumání významu mimo kontext nelze brát vážně.“ Později v kurzu se naučíme, jak pomocí jazykového modelování zachytit kontextové informace z textu.

## 🚀 Výzva

Vyzkoušejte další cvičení s využitím pytle slov a různých datových modelů. Inspirací vám může být tato [soutěž na Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Opakování a samostudium

Procvičte si práci s textovými embeddingy a technikami pytle slov na [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Zadání: Notebooky](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->