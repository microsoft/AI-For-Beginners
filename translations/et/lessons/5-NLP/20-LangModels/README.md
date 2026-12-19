# Eeltreenitud suured keelemudelid

Kõigis meie varasemates ülesannetes treenisime närvivõrku märgendatud andmestiku abil kindlat ülesannet täitma. Suurte transformer-mudelite, näiteks BERT-i puhul kasutame keelemudeli loomiseks enesejuhendatud viisil keelemudeldamist ning spetsialiseerime selle seejärel konkreetsele järgnevülesandele täiendava valdkonnapõhise treeninguga. On aga näidatud, et suured keelemudelid suudavad lahendada ka paljusid ülesandeid ilma IGASUGUSE valdkonnapõhise treeninguta. Selliste mudelite perekonda nimetatakse **GPT-ks**: generatiivseks eeltreenitud transformeriks.

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Teksti genereerimine ja perpleksus

Ideed, et närvivõrk suudab täita üldisi ülesandeid ilma järgneva treeninguta, tutvustatakse artiklis [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . Peamine idee on see, et paljusid teisi ülesandeid saab modelleerida kasutades **teksti genereerimist**, , sest teksti mõistmine tähendab sisuliselt ka oskust seda toota. Kuna mudelit treenitakse tohutul hulgal teksti sisaldavate andmetega, mis hõlmavad inimkonna teadmisi, saab see ühtlasi palju teadmisi mitmesuguste teemade kohta.

> Teksti mõistmine ja selle tootmise oskus eeldavad ka teadmisi meid ümbritseva maailma kohta. Ka inimesed õpivad suurel määral lugedes ning GPT-võrk sarnaneb selles suhtes inimestega.

Teksti genereerivad võrgud töötavad nii, et ennustavad järgmise sõna tõenäosust $$P(w_N)$$ Järgmise sõna tingimusteta tõenäosus võrdub aga selle sõna esinemissagedusega tekstikorpuses. GPT suudab anda meile **tingimusliku tõenäosuse** järgmise sõna kohta, võttes arvesse eelnevaid sõnu: $$P(w_N | w_{n-1}, ..., w_0)$$

> Tõenäosuste kohta saad lähemalt lugeda meie [andmeteaduse algajate õppekavast](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Keelemudeli genereeritud teksti kvaliteeti saab hinnata mõõdikuga **perpleksus**. See on mudeli sisemine mõõdik, mis võimaldab hinnata mudeli kvaliteeti ilma ülesandepõhise andmestikuta. See põhineb mõistel *lause tõenäosus* – mudel omistab tõenäolisele lausele suure tõenäosuse ((st mudel ei ole selle üle **hämmingus** ))ning vähem mõistlikele lausetele väikese tõenäosuse (nt *Kas see suudab teha seda, mida?*). Kui anname mudelile lauseid päris tekstikorpusest, eeldame, et nende tõenäosus on suur ja **perpleksus**. väike. Matemaatiliselt defineeritakse see testandmestiku normaliseeritud pöördtõenäosusena:
$$
\mathrm{Perpleksus}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Saad teksti genereerimist katsetada demoga [Write With Transformer, Hugging Face'i demoga, mis kasutab vanemaid GPT-2 mudeleid](https://transformer.huggingface.co/doc/gpt2-large)**. See on vanem demo, mistõttu võib see olla aeglane või aeg-ajalt kättesaamatu. Kirjuta selles redaktoris alustuseks tekst ning vajuta **[TAB]** — sulle pakutakse mitu jätkamisvõimalust. Kui need on liiga lühikesed või sa pole nendega rahul, vajuta [TAB] uuesti ja sulle pakutakse veel võimalusi, sealhulgas pikemaid tekstilõike.

## GPT on mudelite perekond

GPT ei ole üksainus mudel, vaid pigem mudelite kogu, mille on loonud ja treeninud [OpenAI](https://openai.com). 

Siin on kolm ajaloolist näidet. Need näitavad, kuidas mudelite perekond kasvas, ega ole soovitused tänapäeval kasutatava mudeli kohta:

| [GPT-2](https://openai.com/index/better-language-models/) (teatati 2019. aastal) | [GPT-3](https://arxiv.org/abs/2005.14165) (kirjeldati 2020. aastal) | [GPT-4](https://arxiv.org/abs/2303.08774) (raporteeriti 2023. aastal) |
| -- | -- | -- |
| Suur transformeril põhinev keelemudel, millel on 1,5 miljardit parameetrit ja mida treeniti 8 miljonit veebilehte sisaldava andmestikuga. | Autoregressiivne keelemudel (see ennustab iga järgmise sõna varasemate sõnade põhjal) 175 miljardi parameetriga. | Multimodaalne mudel, mis võtab vastu pildi- ja tekstisisendeid ning väljastab teksti. Tehnilises aruandes ei avaldata mudeli suurust. |

Arvud pärinevad lingitud teadaandest, artiklist ja aruandest. Kuna GPT-4 aruanne ei avalda mudeli suurust, suhtu kõigisse GPT-4 kohta esitatud parameetrite arvudesse kui kontrollimata andmetesse.

## Käivita mudel kohapeal või kasuta majutatud juurutust

Keelemudeliga töötamiseks on kaks võimalust:

* **Kohalik mudel**: Mudel töötab sinu enda arvutis. Selle tunni [näidismärkmik](GPT-PyTorch.ipynb) kasutab seda võimalust: see laadib alla [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), väikese avatud mudeli (362 miljonit parameetrit, Apache-2.0 litsents) , mida on treenitud teksti järgmise sõna ennustamiseks, ja käivitab selle Hugging Face'i `transformers` teegi abil. OpenAI algne GPT („GPT-1”, 2018) on ajalooline lähtepunkt, kuid see on märkmiku juhiste järgimiseks liiga väike. Sul pole vaja Azure'i kontot, tellimust ega API-võtit.
* **Majutatud mudel**: Pilveteenus käivitab mudeli sinu eest. Microsoft Foundrys lood *juurutuse* (ehk nimega mudeli lõpp-punkti) oma Azure'i tellimuses ja kasutad seda nime järgi. See võimalus on valikuline, vajab Azure'i tellimust ja võib olla tasuline. Teenus lõpetab mudelite pakkumise vastavalt [avaldatud kasutuselt kõrvaldamise ajakavale](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), seega ei pruugi artiklis või vanemas juhendis kirjeldatud mudel enam saadaval olla. Kontrolli, millist mudelit ja versiooni sinu juurutus kasutab ning millal selle pakkumine lõpetatakse.

Lisavõimalused: käivita väike mudel oma arvutis, kasutades [Foundry Locali](../../X-Extras/X2-FoundryLocal/README.md), või proovi majutatud juurutust teenusega [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Promptide koostamine

Kuna GPT-d on treenitud tohutul hulgal andmetel, et mõista keelt ja koodi, annab see sisendite ehk (promptide)põhjal väljundeid. Promptid on GPT sisendid või päringud, millega antakse mudelile juhised ülesannete kohta, mida see peab täitma. Soovitud tulemuse saavutamiseks tuleb koostada võimalikult tõhus prompt, valides sobivad sõnad, vormingud, fraasid või isegi sümbolid. Seda lähenemist nimetatakse [promptide koostamiseks](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[See dokumentatsioon](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) annab promptide koostamise kohta lisateavet.

## ✍️ Näidismärkmik: [GPT-laadse mudeliga katsetamine](GPT-PyTorch.ipynb)

Jätka õppimist järgmistes märkmikes:

* [Teksti genereerimine väikese GPT-laadse mudeli ja Hugging Face Transformersiga](GPT-PyTorch.ipynb)

## Kokkuvõte

Uued üldotstarbelised eeltreenitud keelemudelid ei modelleeri üksnes keele struktuuri, vaid sisaldavad ka tohutul hulgal loomulikku keelt. Seetõttu saab neid tõhusalt kasutada mõne NLP-ülesande lahendamiseks nullnäite või väheste näidete tingimustes.

## [Loengujärgne viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->