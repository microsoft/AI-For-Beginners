# Rekurentní neuronové sítě

## [Kvíz před přednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/31)

V předchozích částech jsme používali bohaté sémantické reprezentace textu a jednoduchý lineární klasifikátor nad embeddingy. Tato architektura zachycuje souhrnný význam slov ve větě, ale nebere v úvahu **pořadí** slov, protože operace agregace nad embeddingy tuto informaci z původního textu odstranila. Protože tyto modely nedokážou modelovat pořadí slov, nemohou řešit složitější nebo nejednoznačné úlohy, jako je generování textu nebo zodpovídání otázek.

Abychom zachytili význam textové sekvence, potřebujeme použít jinou architekturu neuronové sítě, která se nazývá **rekurentní neuronová síť**, nebo RNN. V RNN předáváme větu sítí po jednotlivých znacích a síť vytváří určitý **stav**, který pak předáme síti znovu společně s dalším znakem.

![RNN](../../../../../translated_images/cs/rnn.27f5c29c53d727b5.webp)

> Obrázek vytvořil autor

Pro danou vstupní sekvenci tokenů X<sub>0</sub>,...,X<sub>n</sub>, RNN vytváří posloupnost bloků neuronové sítě a trénuje tuto posloupnost jako celek pomocí zpětné propagace. Každý blok sítě přijímá dvojici (X<sub>i</sub>,S<sub>i</sub>) jako vstup a vytváří S<sub>i+1</sub> jako výsledek. Konečný stav S<sub>n</sub> nebo (výstup Y<sub>n</sub>) vstupuje do lineárního klasifikátoru, který vytvoří výsledek. Všechny bloky sítě sdílejí stejné váhy a trénují se jako celek v rámci jednoho průchodu zpětné propagace.

Protože se stavové vektory S<sub>0</sub>,...,S<sub>n</sub> předávají sítí, dokáže se síť naučit sekvenční závislosti mezi slovy. Například když se někde v sekvenci objeví slovo *ne* dokáže se naučit negovat určité prvky stavového vektoru, což vede k negaci.

> ✅ Protože jsou váhy všech bloků RNN na obrázku výše sdílené, lze tutéž síť znázornit jako jeden blok (vpravo) s rekurentní zpětnou vazbou, která předává výstupní stav sítě zpět na vstup.

## Anatomie buňky RNN

Podívejme se, jak je uspořádána jednoduchá buňka RNN. Přijímá předchozí stav S<sub>i-1</sub> a aktuální znak X<sub>i</sub> jako vstupy a musí vytvořit výstupní stav S<sub>i</sub> (a někdy nás zajímá také další výstup Y<sub>i</sub>, jako v případě generativních sítí).

Jednoduchá buňka RNN obsahuje dvě matice vah: jedna transformuje vstupní znak (říkejme jí W)a druhá transformuje vstupní stav (H). V tomto případě se výstup sítě vypočítá jako &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), kde &sigma; je aktivační funkce a b je dodatečné zkreslení.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/cs/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Obrázek vytvořil autor

V mnoha případech se vstupní tokeny před vstupem do RNN předávají vrstvou embeddingů, aby se snížila jejich dimenzionalita. V tomto případě, pokud je dimenze vstupních vektorů *emb_size*, a stavový vektor má dimenzi *hid_size* — velikost matice W je *emb_size*&times;*hid_size*, a velikost matice H je *hid_size*&times;*hid_size*.

## Dlouhá krátkodobá paměť (LSTM)

Jedním z hlavních problémů klasických RNN jsou takzvané **mizející gradienty** — tento problém. Protože se RNN trénují jako celek v rámci jednoho průchodu zpětné propagace, je obtížné propagovat chybu do prvních vrstev sítě, a síť se tak nedokáže naučit vztahy mezi vzdálenými tokeny. Jedním ze způsobů, jak se tomuto problému vyhnout, je zavést **explicitní správu stavu** pomocí takzvaných **bran**. Existují dvě známé architektury tohoto typu: **dlouhá krátkodobá paměť** (LSTM) a **bránovaná rekurentní jednotka** (GRU).

![Obrázek znázorňující příklad buňky dlouhé krátkodobé paměti](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Zdroj obrázku bude doplněn

Síť LSTM je uspořádána podobně jako RNN, ale z vrstvy do vrstvy se předávají dva stavy: vlastní stav C a skrytý vektor H. V každé jednotce se skrytý vektor H<sub>i</sub> zřetězí se vstupem X<sub>i</sub>a společně určují, co se stane se stavem C, pomocí **bran**. Každá brána je neuronová síť se sigmoidální aktivační funkcí (a výstupem v rozsahu [0,1]), kterou si lze představit jako bitovou masku, jež se násobí stavovým vektorem. Zleva doprava jsou na obrázku výše tyto brány (v tomto pořadí):

* Brána **zapomínání** přijímá skrytý vektor a určuje, které složky vektoru C máme zapomenout a které zachovat.
* Brána **vstupu** přebírá některé informace ze vstupního a skrytého vektoru a vkládá je do stavu.
* Brána **výstupu** transformuje stav pomocí lineární vrstvy s aktivací *tanh* a poté pomocí skrytého vektoru H vybere některé jeho složky<sub>i</sub> a vytvoří nový stav C<sub>i+1</sub>.

Složky stavu C si lze představit jako příznaky, které lze zapnout a vypnout. Například když v sekvenci narazíme na jméno *Alice* , můžeme předpokládat, že označuje ženskou postavu, a zapnout ve stavu příznak, že se ve větě vyskytuje podstatné jméno ženského rodu. Když později narazíme na frázi *a Tom*, , zapneme příznak, že se vyskytuje podstatné jméno v množném čísle. Manipulací se stavem tedy můžeme průběžně sledovat gramatické vlastnosti částí věty.

> ✅ Skvělým zdrojem pro pochopení vnitřního fungování LSTM je tento výborný článek [Porozumění sítím LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) od Christophera Olaha.

## Obousměrné a vícevrstvé RNN

Probrali jsme rekurentní sítě, které pracují jedním směrem, od začátku sekvence ke konci. To je přirozené, protože to připomíná způsob, jakým čteme a posloucháme řeč. V mnoha praktických případech však máme k vstupní sekvenci náhodný přístup, takže může dávat smysl provádět rekurentní výpočty v obou směrech. Takové sítě se nazývají **obousměrné** RNN. Při práci s obousměrnou sítí potřebujeme dva skryté stavové vektory, jeden pro každý směr.

Rekurentní síť, ať už jednosměrná, nebo obousměrná, zachycuje určité vzory v sekvenci a může je ukládat do stavového vektoru nebo předávat do výstupu. Stejně jako u konvolučních sítí můžeme nad první rekurentní vrstvu přidat další rekurentní vrstvu, která zachytí vzory vyšší úrovně a naváže na nízkoúrovňové vzory získané první vrstvou. Tím se dostáváme k pojmu **vícevrstvá RNN** , která se skládá ze dvou nebo více rekurentních sítí, přičemž výstup předchozí vrstvy se předává jako vstup další vrstvě.

![Obrázek znázorňující vícevrstvou RNN s dlouhou krátkodobou pamětí](../../../../../translated_images/cs/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Obrázek z [tohoto skvělého příspěvku](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) od Fernanda Lópeze*

## ✍️ Cvičení: Embeddingy

Pokračujte ve studiu v následujících noteboocích:

* [RNN s PyTorchem](RNNPyTorch.ipynb)
* [RNN s TensorFlow](RNNTF.ipynb)

## Závěr

V této části jsme viděli, že RNN lze použít ke klasifikaci sekvencí, ale ve skutečnosti zvládají mnoho dalších úloh, například generování textu, strojový překlad a další. Těmto úlohám se budeme věnovat v příští části.

## 🚀 Výzva

Přečtěte si něco o LSTM a zamyslete se nad jejich využitím:

- [Mřížková dlouhá krátkodobá paměť](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Podívejte, zaměřte pozornost a vyprávějte: neuronové popisování obrázků
generování s vizuální pozorností](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Opakování a samostudium

- [Porozumění sítím LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) od Christophera Olaha.

## [Zadání: Notebooky](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->