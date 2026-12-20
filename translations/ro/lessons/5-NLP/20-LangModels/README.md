# Modele lingvistice mari preantrenate

În toate sarcinile noastre anterioare, antrenam o rețea neuronală să îndeplinească o anumită sarcină folosind un set de date etichetat. Cu modelele mari de tip transformer, precum BERT, folosim modelarea limbajului într-un mod auto-supervizat pentru a construi un model lingvistic, care este apoi specializat pentru o anumită sarcină din aval printr-o instruire suplimentară, specifică domeniului. Totuși, s-a demonstrat că modelele lingvistice mari pot rezolva și multe sarcini fără NICIO instruire specifică domeniului. O familie de modele capabile să facă acest lucru se numește **GPT**: Transformer generativ preantrenat.

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Generarea textului și perplexitatea

Ideea unei rețele neuronale capabile să îndeplinească sarcini generale fără instruire suplimentară este prezentată în [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . Ideea principală este că multe alte sarcini pot fi modelate folosind **generarea textului**, deoarece înțelegerea textului înseamnă, în esență, să fii capabil să îl produci. Deoarece modelul este antrenat pe o cantitate enormă de text care cuprinde cunoștințele umanității, acesta dobândește și cunoștințe despre o gamă largă de subiecte.

> Înțelegerea și capacitatea de a produce text presupun și cunoașterea lumii din jurul nostru. Oamenii învață, de asemenea, în mare măsură citind, iar rețeaua GPT este asemănătoare din acest punct de vedere.

Rețelele de generare a textului funcționează prezicând probabilitatea următorului cuvânt $$P(w_N)$$ Totuși, probabilitatea necondiționată a următorului cuvânt este egală cu frecvența acestui cuvânt în corpusul de text. GPT ne poate oferi **probabilitatea condiționată** a următorului cuvânt, ținând cont de cuvintele precedente: $$P(w_N | w_{n-1}, ..., w_0)$$

> Puteți citi mai multe despre probabilități în [Programa Data Science for Beginners](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Calitatea unui model de generare a limbajului poate fi definită folosind **perplexitatea**. Este o metrică intrinsecă ce ne permite să măsurăm calitatea modelului fără un set de date specific unei anumite sarcini. Se bazează pe noțiunea de *probabilitatea unei propoziții* — modelul atribuie o probabilitate mare unei propoziții care este probabil să fie reală ((adică modelul nu este **nedumerit** de aceasta), iar propozițiilor care au mai puțin sens le atribuie o probabilitate mică (de exemplu, *Poate face ce?*)? Când îi oferim modelului nostru propoziții dintr-un corpus de text real, ne așteptăm să aibă o probabilitate mare și o **perplexitate mică**. Din punct de vedere matematic, aceasta este definită ca probabilitatea inversă normalizată a setului de testare:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Puteți experimenta cu generarea textului folosind [Write With Transformer, o demonstrație Hugging Face care rulează modelele GPT-2 mai vechi](https://transformer.huggingface.co/doc/gpt2-large)**. Este o demonstrație mai veche, deci poate funcționa lent sau poate fi indisponibilă uneori. În acest editor, începeți să scrieți textul, iar apăsarea **[TAB]** vă va oferi mai multe variante de completare. Dacă sunt prea scurte sau nu sunteți mulțumit de ele, apăsați [TAB] din nou și veți primi mai multe variante, inclusiv fragmente de text mai lungi.

## GPT este o familie de modele

GPT nu este un singur model, ci o colecție de modele dezvoltate și antrenate de [OpenAI](https://openai.com). 

Iată trei exemple istorice. Acestea arată cum a evoluat familia și nu sunt recomandări pentru un model de folosit astăzi:

| [GPT-2](https://openai.com/index/better-language-models/) (anunțat în 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (descris în 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (raportat în 2023) |
| -- | -- | -- |
| Un model lingvistic mare, bazat pe transformer, cu 1,5 miliarde de parametri, antrenat pe un set de date format din 8 milioane de pagini web. | Un model lingvistic autoregresiv (acesta prezice fiecare cuvânt următor pe baza cuvintelor precedente) cu 175 de miliarde de parametri. | Un model multimodal care acceptă imagini și text ca intrări și generează text. Raportul său tehnic nu dezvăluie dimensiunea modelului. |

Cifrele provin din anunțul, lucrarea și raportul menționate prin linkuri. Deoarece raportul GPT-4 nu precizează dimensiunea, considerați neverificată orice valoare a numărului de parametri pe care o vedeți atribuită GPT-4.

## Rulați un model local sau apelați o implementare găzduită

Există două moduri de a lucra cu un model lingvistic:

* **Model local**: Modelul rulează pe propriul computer. Caietul [exemplu](GPT-PyTorch.ipynb) din această lecție folosește această metodă: descarcă [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), un model deschis de dimensiuni mici (362 de milioane de parametri, licență Apache-2.0) care este antrenat să prezică următorul cuvânt dintr-un text și îl rulează cu ajutorul bibliotecii Hugging Face `transformers` . GPT-ul original de la OpenAI („GPT-1”, 2018) este punctul de pornire istoric, dar este prea mic pentru a urma instrucțiunile din caiet. Nu aveți nevoie de un cont Azure, de un abonament sau de o cheie API.
* **Model găzduit**: Un serviciu cloud rulează modelul în locul dvs. În Microsoft Foundry creați o *implementare* (un punct final pentru un model, cu un nume) în propriul abonament Azure și îl apelați după nume. Această metodă este opțională, necesită un abonament Azure și poate costa bani. Serviciul retrage modelele conform unui [calendar publicat al retragerilor](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), așadar este posibil ca un model despre care ați citit într-o lucrare sau într-un tutorial mai vechi să nu mai fie disponibil. Verificați ce model și ce versiune folosește implementarea dvs. și când va fi retrasă.

Opțiuni suplimentare: rulați un model mic pe computerul dvs. cu [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)sau încercați o implementare găzduită cu [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Ingineria prompturilor

Deoarece GPT a fost antrenat pe volume uriașe de date pentru a înțelege limbajul și codul, acesta generează rezultate ca răspuns la intrări (prompturi). Prompturile sunt intrări sau interogări pentru GPT, prin care se oferă modelelor instrucțiuni privind sarcinile pe care trebuie să le îndeplinească. Pentru a obține rezultatul dorit, aveți nevoie de cel mai eficient prompt, ceea ce presupune alegerea cuvintelor, formatelor, expresiilor sau chiar simbolurilor potrivite. Această abordare se numește [Ingineria prompturilor](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Această documentație](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) vă oferă mai multe informații despre ingineria prompturilor.

## ✍️ Caiet de exemplu: [Experimentați cu un model de tip GPT](GPT-PyTorch.ipynb)

Continuați să învățați folosind următoarele caiete:

* [Generarea textului cu un model mic de tip GPT și Hugging Face Transformers](GPT-PyTorch.ipynb)

## Concluzie

Noile modele lingvistice generale preantrenate nu modelează doar structura limbajului, ci conțin și cantități uriașe de limbaj natural. Prin urmare, ele pot fi folosite eficient pentru a rezolva unele sarcini NLP în setări zero-shot sau few-shot.

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->