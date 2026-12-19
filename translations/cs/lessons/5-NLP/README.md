# Zpracování přirozeného jazyka

![Přehled úloh zpracování přirozeného jazyka v podobě čmáranice](../../../../translated_images/cs/ai-nlp.b22dcb8ca4707cea.webp)

V této části se zaměříme na použití neuronových sítí k řešení úloh souvisejících se **zpracováním přirozeného jazyka (NLP)**. Existuje mnoho problémů v oblasti NLP, které chceme, aby počítače dokázaly řešit:

* **Klasifikace textu** je typickým klasifikačním problémem týkajícím se textových sekvencí. Příkladem je klasifikace e-mailových zpráv na spam a zprávy, které spam nejsou, nebo kategorizace článků jako sport, obchod, politika atd. Při vývoji chatovacích botů také často potřebujeme porozumět tomu, co chtěl uživatel říct — v takovém případě řešíme **klasifikaci záměrů**. Při klasifikaci záměrů často pracujeme s mnoha kategoriemi.
* **Analýza sentimentu** určuje sentiment textu. Může jít o klasifikační úlohu (například pozitivní nebo negativní) nebo regresní úlohu (předpovídající spojité skóre). Při **analýze sentimentu založené na aspektech** (ABSA)přiřazujeme sentiment k různým aspektům, například: *V této restauraci mi chutnalo jídlo, ale atmosféra byla hrozná*.
* **Rozpoznávání pojmenovaných entit** (NER) označuje úlohu extrakce určitých entit z textu. Například bychom mohli potřebovat rozpoznat, že ve větě *Zítra potřebuji letět do Paříže* slovo *zítra* označuje DATUM a *Paříž* je LOKALITA.  
* **Extrakce klíčových slov** je podobná rozpoznávání pojmenovaných entit, ale potřebujeme automaticky extrahovat slova důležitá pro význam věty, aniž bychom předem trénovali model na konkrétní typy entit.
* **Shlukování textu** se může hodit, když chceme seskupit podobné věty, například podobné požadavky v konverzacích s technickou podporou.
* **Odpovídání na otázky** označuje schopnost modelu odpovědět na konkrétní otázku. Model dostane jako vstup textovou pasáž a otázku a musí určit místo v textu, kde se odpověď na otázku nachází (nebo někdy vytvořit text odpovědi).
* **Generování textu** je schopnost modelu vytvářet nový text. Lze ho považovat za klasifikační úlohu, která předpovídá další písmeno/slovo na základě určitého *textového podnětu*. Pokročilé modely pro generování textu, známé jako velké jazykové modely (jedním příkladem je rodina GPT, viz [lekci 20](./20-LangModels/README.md)), dokážou řešit i další úlohy NLP, například klasifikaci, a to pomocí techniky zvané [programování pomocí promptů](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) nebo [inženýrství promptů](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Shrnutí textu** je technika, při které chceme, aby počítač dlouhý text „přečetl“ a shrnul ho do několika vět.
* **Strojový překlad** lze chápat jako kombinaci porozumění textu v jednom jazyce a generování textu v jiném jazyce.

Zpočátku se většina úloh NLP řešila tradičními metodami, například pomocí gramatik. Při strojovém překladu se například používaly syntaktické analyzátory k převodu původní věty na syntaktický strom. Poté se extrahovaly struktury vyšší úrovně reprezentující význam věty a na základě tohoto významu a gramatiky cílového jazyka se vytvořil výsledný překlad. V současnosti se mnoho úloh NLP řeší efektivněji pomocí neuronových sítí.

> Mnoho klasických metod NLP je implementováno v knihovně [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) pro Python. Na internetu je k dispozici skvělá [kniha NLTK](https://www.nltk.org/book/) , která popisuje, jak lze pomocí NLTK řešit různé úlohy NLP.

V našem kurzu se zaměříme především na použití neuronových sítí pro NLP a podle potřeby budeme používat NLTK.

Již jsme se naučili používat neuronové sítě pro práci s tabulkovými daty a obrázky. Hlavní rozdíl mezi těmito typy dat a textem spočívá v tom, že text je sekvence proměnlivé délky, zatímco velikost vstupu u obrázků je předem známá. Konvoluční sítě dokážou ze vstupních dat extrahovat vzory, ale vzory v textu jsou složitější. Například zápor může být od podmětu oddělen libovolným počtem slov (např. *Nemám rád pomeranče*, oproti *Nemám rád ty velké, barevné a chutné pomeranče*), a přesto by se to mělo vykládat jako jeden vzor. Abychom tedy mohli pracovat s jazykem, musíme představit nové typy neuronových sítí, například *rekurentní sítě* a *transformery*.

## Instalace knihoven

Požadavky PyTorch (`requirements-pytorch.txt`) a požadavky TensorFlow (`requirements-tf.txt`) byly aktualizovány pro aktuální notebooky. Konkrétně:

* Notebooky PyTorch již nepoužívají `torchtext`, jejichž [vývoj byl ukončen](https://docs.pytorch.org/text/stable/). Data načítají a slovníky vytvářejí pomocí malého `nlpdata.py` pomocného programu v adresáři každé lekce a vektory GloVe v notebooku s vnořeními pocházejí z `gensim.downloader`.
* Notebooky TensorFlow používají Keras 3 s verzemi uvedenými v souboru [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Soubor neuvádí Hugging Face Transformers: [Transformers v5 odstraňuje backend TensorFlow](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), takže notebook s transformery pro TensorFlow vytváří vlastní blok transformeru a nedolaďuje modely Hugging Face BERT; k tomu použijte notebook PyTorch.
* `tensorflow_text` nemá balíčky pro Windows, a proto se instaluje pouze v Linuxu a macOS. Žádný z notebooků TensorFlow ho nepotřebuje.
* `tensorflow-datasets` importuje `importlib_resources` ale uvádí jej jako závislost pouze pro Python starší než verze 3.9, takže je uveden jak v tomto souboru, tak v požadavcích kurzu. Také připínají PyArrow na verzi 25.0.0, aby zůstala zachována kompatibilita s prostředím kurzu s NumPy 1.26. Kořenový soubor requirements nyní používá stejnou řadu TensorFlow 2.21; ve starších prostředích TensorFlow 2.17 může docházet ke konfliktu s protobuf (viz [troubleshoot.md](../../troubleshoot.md)).
* Notebook TensorFlow pro rozpoznávání pojmenovaných entit potřebuje `ner_dataset.csv` soubor z [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), který je nutné stáhnout do složky s notebookem.

Používejte izolované prostředí a ověřte závislosti pro notebook, který si vyberete. Oba frameworky mají samostatné požadavky.

**ÚPLNÉ PROVEDENÍ:** Aktuální požadavky TensorFlow byly nainstalovány společně s požadavky kurzu a Binderu v Linux Dockeru s Pythonem 3.11.18 a 3.12.16, NumPy 1.26.4 a SciPy 1.13.1. Z kořenového adresáře repozitáře `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` úspěšně prošlo všech osm offline kontrol, včetně přípravy datové sady, tokenizace, trénování a uložení modelu.

**ZÁKLADNÍ KONTROLA:** Dřívější verze těchto požadavků byly nainstalovány v Pythonu 3.13, kde šest notebooků TensorFlow Datasets a sedm notebooků PyTorch prošlo prvních šest buněk kódu.

**NESPUŠTĚNO:** Notebooky NLP nebyly v aktualizované sestavě znovu spuštěny celé. Některé stahují datové sady nebo předtrénované modely (notebook s vnořeními stahuje přibližně 1,7 GB), což může vyžadovat značné místo na disku a přístup k síti.

> NLP s TensorFlow si můžete vyzkoušet na webu [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Poznámky k pomocnému kódu PyTorch

Pomocné nástroje PyTorch vyhrazují ve slovníku datové sady index 0 pro doplnění a index 1 pro neznámá slova. Při použití externího slovníku bez `<unk>`zadejte `unk` index pro `encode` a zajistěte, aby model měl odpovídající řádek pro vnoření. Uváděná ztráta za epochu je průměr skalárních ztrát jednotlivých dávek vážený počtem vzorků; ztráty s redukcí typu sum se dělí počtem příkladů.

## Upozornění týkající se GPU

V této části budeme v některých příkladech trénovat poměrně velké modely.
* **Používejte počítač s GPU**: Při práci s velkými modely doporučujeme spouštět notebooky na počítači s GPU, abyste zkrátili čekání.
* **Omezení paměti GPU**: Při běhu na GPU může dojít k vyčerpání paměti GPU, zejména při trénování velkých modelů.
* **Spotřeba paměti GPU**: Množství paměti GPU spotřebované během trénování závisí na různých faktorech, včetně velikosti minibatchů.
* **Zmenšete velikost minibatchů**: Pokud máte problémy s pamětí GPU, zkuste jako možné řešení zmenšit velikost minibatchů v kódu.
* **Uvolňování paměti GPU v TensorFlow**: Starší verze TensorFlow nemusí při trénování více modelů v jednom jádře Pythonu správně uvolňovat paměť GPU. Chcete-li efektivně spravovat využití paměti GPU, můžete TensorFlow nastavit tak, aby paměť GPU přiděloval pouze podle potřeby.
* **Zařazení kódu**: Chcete-li nastavit TensorFlow tak, aby přiděloval další paměť GPU pouze podle potřeby, vložte do notebooků následující kód:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Pokud se chcete dozvědět o NLP z pohledu klasického strojového učení, navštivte [tuto sadu lekcí](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## V této části
V této části se naučíme:

* [Reprezentace textu jako tenzorů](13-TextRep/README.md)
* [Vnoření slov](14-Embeddings/README.md)
* [Jazykové modelování](15-LanguageModeling/README.md)
* [Rekurentní neuronové sítě](16-RNN/README.md)
* [Generativní sítě](17-GenerativeNetworks/README.md)
* [Transformery](18-Transformers/README.md)
* [Rozpoznávání pojmenovaných entit](19-NER/README.md)
* [Předtrénované velké jazykové modely](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->