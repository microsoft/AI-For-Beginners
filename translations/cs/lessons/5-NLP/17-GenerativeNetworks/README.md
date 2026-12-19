# Generativní sítě

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Rekurentní neuronové sítě (RNN) a jejich varianty s řízenými buňkami, jako jsou buňky dlouhodobé krátkodobé paměti (LSTM) a jednotky GRU (GRU) poskytly mechanismus pro modelování jazyka, protože se dokážou naučit pořadí slov a předpovídat následující slovo v posloupnosti. Díky tomu můžeme RNN používat pro **generativní úlohy**, jako je běžné generování textu, strojový překlad nebo dokonce popisování obrázků.

> ✅ Zamyslete se nad všemi situacemi, kdy vám generativní úlohy, jako je doplňování textu při psaní, přišly vhod. Prozkoumejte své oblíbené aplikace a zjistěte, zda využívají RNN.

V architektuře RNN, kterou jsme probírali v předchozí jednotce, každá jednotka RNN vytvářela jako výstup následující skrytý stav. Ke každé rekurentní jednotce však můžeme přidat také další výstup, který nám umožní vytvořit **posloupnost** (stejně dlouhou jako původní posloupnost). Navíc můžeme použít jednotky RNN, které v každém kroku nepřijímají vstup, ale pouze počáteční stavový vektor a poté vytvářejí posloupnost výstupů.

To umožňuje různé neuronové architektury, které jsou znázorněny na obrázku níže:

![Obrázek znázorňující běžné vzory rekurentních neuronových sítí.](../../../../../translated_images/cs/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Obrázek z blogového příspěvku [Neuvěřitelná účinnost rekurentních neuronových sítí](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) od [Andreje Karpathyho](http://karpathy.github.io/)

* **Jeden na jednoho** je tradiční neuronová síť s jedním vstupem a jedním výstupem
* **Jeden k mnoha** je generativní architektura, která přijímá jednu vstupní hodnotu a generuje posloupnost výstupních hodnot. Například pokud chceme natrénovat síť pro **popisování obrázků** , která by vytvářela textový popis obrázku, můžeme jako vstup použít obrázek, předat jej přes CNN, abychom získali její skrytý stav, a poté nechat rekurentní řetězec generovat popisek slovo po slově
* **Mnoho k jednomu** odpovídá architekturám RNN, které jsme popsali v předchozí jednotce, například klasifikaci textu
* **Mnoho k mnoha**, nebo **sekvence na sekvenci** odpovídá úlohám, jako je **strojový překlad**, kde nejprve jedna RNN shromáždí všechny informace ze vstupní posloupnosti do skrytého stavu a druhý řetězec RNN tento stav rozvine do výstupní posloupnosti.

V této jednotce se zaměříme na jednoduché generativní modely, které nám pomohou vytvářet text. Pro zjednodušení použijeme tokenizaci na úrovni znaků.

Tuto RNN natrénujeme, aby postupně generovala text. V každém kroku vezmeme posloupnost znaků o délce `nchars`, a požádáme síť, aby pro každý vstupní znak vygenerovala následující výstupní znak:

![Obrázek znázorňující příklad generování slova „HELLO“ pomocí RNN.](../../../../../translated_images/cs/rnn-generate.56c54afb52f9781d.webp)

Při generování textu (během inference)začínáme nějakým **promptem**, , který se předá buňkám RNN, aby vytvořily svůj mezistav, a poté se z tohoto stavu spustí generování. Generujeme vždy jeden znak a předáme stav i vygenerovaný znak další buňce RNN, aby vytvořila následující znak. Takto pokračujeme, dokud nevygenerujeme dostatek znaků.

<img src="../../../../../translated_images/cs/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Obrázek od autora

## ✍️ Cvičení: Generativní sítě

Pokračujte ve studiu v následujících noteboocích:

* [Generativní sítě s PyTorch](GenerativePyTorch.ipynb)
* [Generativní sítě s TensorFlow](GenerativeTF.ipynb)

## Měkké generování textu a teplota

Výstupem každé buňky RNN je rozdělení pravděpodobnosti znaků. Pokud jako další znak v generovaném textu vždy vybereme znak s nejvyšší pravděpodobností, text se často může opakovaně „zacyklit“ mezi stejnými posloupnostmi znaků, jako v tomto příkladu:

```
today of the second the company and a second the company ...
```

Když se však podíváme na rozdělení pravděpodobnosti pro následující znak, může se ukázat, že rozdíl mezi několika nejpravděpodobnějšími znaky není velký, například jeden znak může mít pravděpodobnost 0,2, jiný 0,19 atd. Při hledání dalšího znaku v posloupnosti '*play*', může být stejně dobře dalším znakem mezera nebo **e** (jako ve slově *player*).

Z toho vyplývá, že výběr znaku s vyšší pravděpodobností není vždy „spravedlivý“, protože výběr znaku s druhou nejvyšší pravděpodobností může stále vést ke smysluplnému textu. Rozumnější je **vzorkovat** znaky z rozdělení pravděpodobnosti daného výstupem sítě. Můžeme také použít parametr, **teplota**, který rozprostře rozdělení pravděpodobnosti, pokud chceme přidat více náhodnosti, nebo ho naopak zúží, pokud chceme více upřednostňovat znaky s nejvyšší pravděpodobností.

Prozkoumejte, jak je toto měkké generování textu implementováno ve výše odkazovaných noteboocích.

## Závěr

Generování textu může být užitečné samo o sobě, hlavní přínos však spočívá v možnosti generovat text pomocí RNN z počátečního příznakového vektoru. Generování textu se například používá jako součást strojového překladu (typu sekvence na sekvenci; v tomto případě se stavový vektor z *kodéru* používá ke generování neboli *dekódování* přeložené zprávy), případně při generování textového popisu obrázku (; v takovém případě by příznakový vektor pocházel z extraktoru CNN).

## 🚀 Výzva

Absolvujte několik lekcí na Microsoft Learn věnovaných tomuto tématu

* Generování textu pomocí [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Opakování a samostudium

Zde je několik článků, které rozšíří vaše znalosti

* Různé přístupy ke generování textu pomocí Markovových řetězců, LSTM a GPT-2: [blogový příspěvek](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Ukázka generování textu v [dokumentaci Keras](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Zadání](lab/README.md)

Viděli jsme, jak generovat text znak po znaku. V laboratorním cvičení prozkoumáte generování textu na úrovni slov.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->