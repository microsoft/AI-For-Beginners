# Vnaprej naučeni veliki jezikovni modeli

Pri vseh naših prejšnjih nalogah smo nevronsko mrežo učili izvajati določeno nalogo z uporabo označenega nabora podatkov. Pri velikih transformatorskih modelih, kot je BERT, za izdelavo jezikovnega modela uporabljamo jezikovno modeliranje na samonadzorovan način, nato pa ga z dodatnim domensko specifičnim učenjem prilagodimo določeni nadaljnji nalogi. Vendar se je izkazalo, da lahko veliki jezikovni modeli rešujejo tudi številne naloge brez KAKRŠNEGA KOLI domensko specifičnega učenja. Družina modelov, ki to zmore, se imenuje **GPT**: generativni vnaprej naučeni transformator.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Ustvarjanje besedila in perpleksnost

Zamisel, da lahko nevronska mreža izvaja splošne naloge brez nadaljnjega učenja, je predstavljena v članku [Jezikovni modeli so nenadzorovani večopravilni učenci](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . Glavna zamisel je, da je mogoče številne druge naloge modelirati z uporabo **ustvarjanja besedila**, , saj razumevanje besedila v bistvu pomeni, da ga znamo ustvariti. Ker je model naučen na ogromni količini besedila, ki zajema človeško znanje, pridobi tudi znanje o najrazličnejših temah.

> Razumevanje in zmožnost ustvarjanja besedila pomenita tudi poznavanje sveta okoli nas. Tudi ljudje se v veliki meri učimo z branjem, zato je GPT-jeva mreža v tem pogledu podobna.

Mreže za ustvarjanje besedila delujejo tako, da napovedujejo verjetnost naslednje besede $$P(w_N)$$ Vendar je brezpogojna verjetnost naslednje besede enaka pogostosti te besede v besedilnem korpusu. GPT nam lahko poda **pogojno verjetnost** naslednje besede glede na predhodne besede: $$P(w_N | w_{n-1}, ..., w_0)$$

> Več o verjetnostih lahko preberete v našem [učnem načrtu Podatkovna znanost za začetnike](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Kakovost modela za ustvarjanje jezika lahko opredelimo z mero **perpleksnosti**. To je notranja metrika, ki nam omogoča merjenje kakovosti modela brez nabora podatkov za določeno nalogo. Temelji na pojmu *verjetnosti stavka* – model pripiše visoko verjetnost stavku, za katerega je verjetno, da je resničen ((tj. model nad njim ni **zmeden** )), stavkom, ki so manj smiselni, pa pripiše nizko verjetnost (npr. *Ali lahko naredi, kar?*). Ko modelu podamo stavke iz resničnega besedilnega korpusa, pričakujemo, da bodo imeli visoko verjetnost in nizko **perpleksnost**. Matematično je opredeljena kot normirana obratna vrednost verjetnosti testnega nabora:
$$
\mathrm{Perpleksnost}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Ustvarjanje besedila lahko preizkusite z orodjem [Write With Transformer, predstavitvijo Hugging Face, ki poganja starejše modele GPT-2](https://transformer.huggingface.co/doc/gpt2-large)**. Gre za starejšo predstavitev, zato je lahko občasno počasna ali nedosegljiva. V tem urejevalniku začnete pisati besedilo, pritisk na **[TAB]** pa vam ponudi več možnosti za nadaljevanje. Če so prekratke ali z njimi niste zadovoljni, pritisnite [TAB] znova in na voljo boste imeli več možnosti, tudi daljše odlomke besedila.

## GPT je družina modelov

GPT ni en sam model, temveč zbirka modelov, ki jih je razvilo in naučilo podjetje [OpenAI](https://openai.com). 

Tukaj so trije zgodovinski primeri. Prikazujejo razvoj te družine in niso priporočila, kateri model uporabljati danes:

| [GPT-2](https://openai.com/index/better-language-models/) (predstavljen leta 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (opisan leta 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (o njem poročali leta 2023) |
| -- | -- | -- |
| Velik jezikovni model, temelječ na transformatorju, z 1,5 milijarde parametrov, naučen na naboru podatkov z 8 milijoni spletnih strani. | Avtoregresivni jezikovni model (napoveduje vsako naslednjo besedo na podlagi predhodnih besed) s 175 milijardami parametrov. | Večmodalni model, ki sprejema slikovne in besedilne vhode ter ustvarja besedilne izhode. Njegovo tehnično poročilo ne razkriva velikosti modela. |

Podatki izhajajo iz povezanih objav, članka in poročila. Ker poročilo o GPT-4 ne navaja velikosti, vse navedbe o številu parametrov GPT-4 obravnavajte kot nepreverjene.

## Zaženite model lokalno ali uporabite gostovano uvedbo

Z jezikovnim modelom lahko delate na dva načina:

* **Lokalni model**: Model deluje v vašem računalniku. Ta [zvezek z zgledom](GPT-PyTorch.ipynb) v tej lekciji uporablja ta pristop: prenese [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), majhen odprt model (z 362 milijoni parametrov in licenco Apache-2.0) ki je naučen napovedovati naslednjo besedo v besedilu, ter ga zažene z uporabo knjižnice Hugging Face `transformers` Prvotni GPT podjetja OpenAI (»GPT-1«, 2018) je zgodovinsko izhodišče, vendar je premajhen za uporabo pozivov iz zvezka. Ne potrebujete računa Azure, naročnine ali ključa API.
* **Gostovani model**: Storitev v oblaku za vas zažene model. V Microsoft Foundry ustvarite *uvedbo* (poimenovano končno točko modela) v svoji naročnini Azure in jo pokličete po imenu. Ta možnost ni obvezna, zanjo potrebujete naročnino Azure in je lahko plačljiva. Storitev modele umakne po [objavljenem urniku umika](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), zato model, o katerem ste brali v članku ali starejši vadnici, morda ni več na voljo. Preverite, kateri model in različico uporablja vaša uvedba ter kdaj bo umaknjena.

Dodatne možnosti: zaženite majhen model v svojem računalniku z orodjem [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)ali preizkusite gostovano uvedbo z orodjem [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Inženirstvo pozivov

Ker je bil GPT naučen na ogromni količini podatkov za razumevanje jezika in kode, ustvarja izhode kot odziv na vhode (pozive). Pozivi so vhodi oziroma poizvedbe za GPT, s katerimi modelom podamo navodila za naloge, ki naj jih nato opravijo. Za želeni rezultat potrebujemo čim učinkovitejši poziv, pri čemer izberemo ustrezne besede, oblike, besedne zveze ali celo simbole. Ta pristop se imenuje [inženirstvo pozivov](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Ta dokumentacija](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) vsebuje več informacij o inženirstvu pozivov.

## ✍️ Zvezek z zgledom: [Preizkušanje modela v slogu GPT](GPT-PyTorch.ipynb)

Učenje nadaljujte v naslednjih zvezkih:

* [Ustvarjanje besedila z majhnim modelom v slogu GPT in knjižnico Hugging Face Transformers](GPT-PyTorch.ipynb)

## Sklep

Novi splošni vnaprej naučeni jezikovni modeli ne modelirajo le jezikovne strukture, temveč vsebujejo tudi ogromno naravnega jezika. Zato jih je mogoče učinkovito uporabljati za reševanje nekaterih nalog obdelave naravnega jezika brez primerov ali z nekaj primeri.

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->