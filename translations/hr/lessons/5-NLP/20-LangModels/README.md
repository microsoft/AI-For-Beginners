# Veliki jezični modeli unaprijed trenirani na velikim količinama podataka

U svim našim prethodnim zadacima trenirali smo neuronsku mrežu za obavljanje određenog zadatka koristeći označeni skup podataka. Kod velikih transformatorskih modela, kao što je BERT, jezično modeliranje koristimo na samonadzirani način kako bismo izgradili jezični model, koji se zatim specijalizira za određeni nizvodni zadatak dodatnim treningom prilagođenim domeni. Međutim, pokazalo se da veliki jezični modeli mogu riješiti i mnoge zadatke bez IKAKVOG treninga prilagođenog domeni. Obitelj modela sposobnih za to naziva se **GPT**: generativni unaprijed trenirani transformator.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Generiranje teksta i perpleksnost

Ideja da neuronska mreža može obavljati opće zadatke bez nizvodnog treninga predstavljena je u radu [Jezični modeli su nenadzirani višezadaćni učenici](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . Glavna je ideja da se mnogi drugi zadaci mogu modelirati pomoću **generiranja teksta**, jer razumjeti tekst u biti znači biti sposoban proizvesti ga. Budući da je model treniran na golemim količinama teksta koje obuhvaćaju ljudsko znanje, postaje upućen i u širok raspon tema.

> Razumijevanje i sposobnost stvaranja teksta podrazumijevaju i poznavanje svijeta oko nas. Ljudi također velikim dijelom uče čitajući, a GPT mreža u tom je pogledu slična.

Mreže za generiranje teksta rade tako da predviđaju vjerojatnost sljedeće riječi $$P(w_N)$$ Međutim, bezuvjetna vjerojatnost sljedeće riječi jednaka je učestalosti te riječi u korpusu teksta. GPT nam može dati **uvjetnu vjerojatnost** sljedeće riječi, s obzirom na prethodne riječi: $$P(w_N | w_{n-1}, ..., w_0)$$

> Više o vjerojatnostima možete pročitati u našem kurikulumu [Znanost o podacima za početnike](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Kvaliteta modela za generiranje jezika može se definirati pomoću metrike **perpleksnosti**. To je intrinzična metrika koja nam omogućuje mjerenje kvalitete modela bez skupa podataka specifičnog za određeni zadatak. Temelji se na pojmu *vjerojatnosti rečenice* model dodjeljuje visoku vjerojatnost rečenici koja će vjerojatno biti stvarna (odnosno, model nije **zbunjen** njome)i dodjeljuje nisku vjerojatnost rečenicama koje imaju manje smisla (npr. *Može li to učiniti?*). Kad modelu zadamo rečenice iz stvarnog korpusa teksta, očekujemo da im dodijeli visoku vjerojatnost, a nisku **perpleksnost**. Matematički se definira kao normirana recipročna vrijednost vjerojatnosti testnog skupa:
$$
\mathrm{Perpleksnost}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Možete eksperimentirati s generiranjem teksta pomoću alata [Write With Transformer, Hugging Faceove demonstracije koja pokreće starije modele GPT-2](https://transformer.huggingface.co/doc/gpt2-large)**. Riječ je o starijoj demonstraciji pa ponekad može biti spora ili nedostupna. U ovom uređivaču počnite pisati tekst, a pritiskom na **[TAB]** ponudit će vam se nekoliko mogućih dovršetaka. Ako su prekratki ili vam ne odgovaraju, pritisnite [TAB] ponovno i dobit ćete više mogućnosti, uključujući i dulje odlomke teksta.

## GPT je obitelj modela

GPT nije jedan model, već zbirka modela koje je razvio i trenirao [OpenAI](https://openai.com). 

Evo triju povijesnih primjera. Oni pokazuju kako je obitelj rasla i ne predstavljaju preporuku za model koji biste danas trebali koristiti:

| [GPT-2](https://openai.com/index/better-language-models/) (predstavljen 2019.) | [GPT-3](https://arxiv.org/abs/2005.14165) (opisan 2020.) | [GPT-4](https://arxiv.org/abs/2303.08774) (objavljen 2023.) |
| -- | -- | -- |
| Veliki jezični model temeljen na transformatoru s 1,5 milijardi parametara, treniran na skupu podataka koji sadrži 8 milijuna web-stranica. | Autoregresivni jezični model (predviđa svaku sljedeću riječ na temelju prethodnih riječi) sa 175 milijardi parametara. | Multimodalni model koji prima slike i tekst kao ulaz te generira tekst kao izlaz. Njegovo tehničko izvješće ne otkriva veličinu modela. |

Podaci su preuzeti iz povezanih objava, rada i izvješća. Budući da izvješće o GPT-4 ne navodi veličinu, svaku navedenu brojku parametara za GPT-4 smatrajte nepotvrđenom.

## Pokretanje modela lokalno ili pozivanje implementacije u oblaku

Postoje dva načina rada s jezičnim modelom:

* **Lokalni model**: Model se pokreće na vašem računalu. U ovom pristupu koristi se [primjer bilježnice](GPT-PyTorch.ipynb) iz ove lekcije: preuzima se [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), mali otvoreni model (s 362 milijuna parametara i licencom Apache-2.0) koji je treniran za predviđanje sljedeće riječi u tekstu, a pokreće se pomoću Hugging Faceove `transformers` biblioteke. Izvorni OpenAI-jev GPT („GPT-1”, 2018.) povijesna je polazna točka, ali je premalen za praćenje uputa iz bilježnice. Ne trebate Azure račun, pretplatu ni API ključ.
* **Model u oblaku**: Usluga u oblaku pokreće model umjesto vas. U Microsoft Foundryju stvarate *implementaciju* (krajnju točku modela s određenim nazivom) u vlastitoj pretplati na Azure i pozivate je po nazivu. Ovaj je pristup neobavezan, zahtijeva pretplatu na Azure i može se naplaćivati. Usluga povlači modele prema [objavljenom rasporedu povlačenja](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), stoga model o kojem čitate u radu ili starijem vodiču možda više nije dostupan. Provjerite koji model i verziju koristi vaša implementacija te kada će biti povučen.

Dodatne neobavezne mogućnosti: pokrenite mali model na računalu pomoću alata [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)ili isprobajte implementaciju u oblaku pomoću usluge [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Inženjerstvo upita

Budući da je GPT treniran na golemim količinama podataka kako bi razumio jezik i kod, daje izlaze kao odgovor na ulaze (upite). Upiti su ulazi ili naredbe za GPT kojima se modelima zadaju upute o zadacima koje trebaju izvršiti. Da biste dobili željeni rezultat, potreban vam je što učinkovitiji upit, što uključuje odabir pravih riječi, formata, izraza ili čak simbola. Taj se pristup naziva [inženjerstvo upita](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Ova dokumentacija](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) pruža vam više informacija o inženjerstvu upita.

## ✍️ Primjer bilježnice: [Eksperimentiranje s modelom nalik GPT-u](GPT-PyTorch.ipynb)

Nastavite učiti uz sljedeće bilježnice:

* [Generiranje teksta malim modelom nalik GPT-u i bibliotekom Hugging Face Transformers](GPT-PyTorch.ipynb)

## Zaključak

Novi opći jezični modeli unaprijed trenirani na velikim količinama podataka ne modeliraju samo jezičnu strukturu, već sadrže i goleme količine prirodnog jezika. Stoga se mogu učinkovito koristiti za rješavanje nekih zadataka obrade prirodnog jezika u postavkama s nula ili nekoliko primjera.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->