# Generatiivsed võrgud

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Korduvad närvivõrgud (RNN-id) ja nende väravatega rakuvariandid, näiteks pika lühimäluga rakud (LSTM-id) ja väravatega korduvad ühikud (GRU-d) pakuvad keelemudeldamiseks võimalust, sest suudavad õppida sõnade järjekorda ja ennustada jadast järgmist sõna. See võimaldab kasutada RNN-e **generatiivsete ülesannete**, jaoks, näiteks tavalise teksti genereerimiseks, masintõlkeks ja isegi piltidele allkirjade lisamiseks.

> ✅ Mõtle kõigile kordadele, mil oled saanud kasu generatiivsetest ülesannetest, näiteks teksti automaatsest lõpetamisest tippimise ajal. Uuri oma lemmikrakenduste kohta, et teada saada, kas need kasutavad RNN-e.

Eelmises üksuses käsitletud RNN-i arhitektuuris andis iga RNN-i üksus väljundina järgmise peitoleku. Kuid igale korduva kihi üksusele saab lisada ka teise väljundi, mis võimaldaks väljastada **jada** (mille pikkus on võrdne algse jada pikkusega). Lisaks saame kasutada RNN-i üksusi, mis ei võta igal sammul sisendit vastu, vaid kasutavad ainult algset olekuvektorit ja väljastavad seejärel jada.

See võimaldab kasutada erinevaid närvivõrkude arhitektuure, mida on näidatud alloleval pildil:

![Pildil on levinud korduvate närvivõrkude mustrid.](../../../../../translated_images/et/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Pilt blogipostitusest [Korduvate närvivõrkude hämmastav tõhusus](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) autor [Andrej Karpathy](http://karpathy.github.io/)

* **Üks-ühele** on tavaline närvivõrk ühe sisendi ja ühe väljundiga
* **Üks-mitmele** on generatiivne arhitektuur, mis võtab vastu ühe sisendväärtuse ja genereerib väljundväärtuste jada. Näiteks kui tahame treenida **piltidele allkirjade lisamise** võrku, mis koostaks pildi kohta tekstilise kirjelduse, saame anda sisendiks pildi, edastada selle CNN-i kaudu peitoleku saamiseks ning lasta seejärel korduvate üksuste ahelal genereerida pealdise sõnahaaval
* **Mitu-ühele** vastab eelmises üksuses kirjeldatud RNN-i arhitektuuridele, näiteks teksti klassifitseerimisele
* **Mitu-mitmele**, ehk **jadast-jadaks** vastab sellistele ülesannetele nagu **masintõlge**, kus esimene RNN koondab kogu sisendjada teabe peitolekusse ja teine RNN-i ahel teisendab selle oleku väljundjadaks.

Selles üksuses keskendume lihtsatele generatiivsetele mudelitele, mis aitavad teksti genereerida. Lihtsuse huvides kasutame märgitaseme tokeniseerimist.

Treenime seda RNN-i teksti sammhaaval genereerima. Igal sammul võtame märgijada pikkusega `nchars`, ja palume võrgul genereerida iga sisendmärgi jaoks järgmine väljundmärk:

![Pildil on näide sõna „HELLO” genereerimisest RNN-iga.](../../../../../translated_images/et/rnn-generate.56c54afb52f9781d.webp)

Teksti genereerimisel (järeldamise ajal)alustame mingi **viibaga**, mis edastatakse RNN-i rakkude kaudu vaheoleku loomiseks, ning seejärel algab genereerimine sellest olekust. Genereerime ühe märgi korraga ning edastame oleku ja genereeritud märgi järgmisele RNN-i rakule, et genereerida järgmine märk, kuni oleme saanud piisavalt märke.

<img src="../../../../../translated_images/et/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Pilt autorilt

## ✍️ Harjutused: generatiivsed võrgud

Jätka õppimist järgmistes märkmikes:

* [Generatiivsed võrgud PyTorchiga](GenerativePyTorch.ipynb)
* [Generatiivsed võrgud TensorFlowga](GenerativeTF.ipynb)

## Pehme teksti genereerimine ja temperatuur

Iga RNN-i raku väljund on märkide tõenäosusjaotus. Kui valime genereeritud tekstis järgmiseks märgiks alati kõige tõenäolisema märgi, võib tekst hakata ikka ja jälle samade märgijadade vahel tsüklisse jääma, nagu selles näites:

```
today of the second the company and a second the company ...
```

Kui aga vaatame järgmise märgi tõenäosusjaotust, võib mõne kõige tõenäolisema märgi tõenäosuste erinevus olla väike, näiteks võib ühe märgi tõenäosus olla 0,2 ja teise oma 0,19. Näiteks kui otsime jadast järgmist märki '*play*', võib järgmine märk olla sama hästi tühik või **e** (nagu sõnas *player*).

Sellest järeldub, et suurema tõenäosusega märgi valimine ei ole alati „õiglane”, sest ka suuruselt teise tõenäosusega märgi valimine võib anda tähendusliku teksti. Mõistlikum on **valida juhuslikult** märke võrgu väljundi antud tõenäosusjaotusest. Samuti saame kasutada parameetrit **temperatuur**, mis muudab tõenäosusjaotuse laugemaks, kui tahame lisada rohkem juhuslikkust, või järsemaks, kui tahame eelistada suurema tõenäosusega märke.

Uuri, kuidas pehmet teksti genereerimist ülal lingitud märkmikes rakendatakse.

## Kokkuvõte

Kuigi teksti genereerimine võib olla kasulik ka omaette, on selle peamine eelis võimalus genereerida RNN-ide abil teksti algse tunnusvektori põhjal. Näiteks kasutatakse teksti genereerimist masintõlkes (jadast-jadaks mudeli puhul; sel juhul kasutatakse kodeerijast pärit olekuvektorit selleks, et *kodeerija* genereerida või *dekodeerida* tõlgitud sõnumit)või pildi tekstilise kirjelduse genereerimiseks (sel juhul pärineb tunnusvektor CNN-i ekstraktorist).

## 🚀 Väljakutse

Läbi selle teemaga seotud Microsoft Learn’i õppetunde

* Teksti genereerimine [PyTorchiga](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlowga](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Kordamine ja iseseisev õppimine

Siin on mõned artiklid, mis aitavad sul oma teadmisi täiendada

* Teksti genereerimise eri lähenemised Markovi ahela, LSTM-i ja GPT-2 abil: [blogipostitus](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Teksti genereerimise näide [Kerase dokumentatsioonis](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Ülesanne](lab/README.md)

Oleme näinud, kuidas teksti märgihaaval genereerida. Laboritöös uurid sõnatasemel teksti genereerimist.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->