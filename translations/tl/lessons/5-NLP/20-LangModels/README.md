# Mga Paunang Sinanay na Malalaking Modelo ng Wika

Sa lahat ng dati nating gawain, nagsasanay tayo ng neural network upang magsagawa ng isang partikular na gawain gamit ang may-label na dataset. Sa malalaking transformer model, gaya ng BERT, ginagamit natin ang pagmomodelo ng wika sa paraang self-supervised upang bumuo ng isang modelo ng wika, na pagkatapos ay iniangkop sa isang partikular na downstream na gawain sa pamamagitan ng karagdagang pagsasanay na espesipiko sa domain. Gayunman, naipakita na kayang lutasin ng malalaking modelo ng wika ang maraming gawain nang walang ANUMANG pagsasanay na espesipiko sa domain. Ang pamilya ng mga modelong kayang gawin iyon ay tinatawag na **GPT**: Generative Pre-Trained Transformer.

## [Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Pagbuo ng Teksto at Perplexity

Inilalahad ang ideya ng isang neural network na kayang magsagawa ng mga pangkalahatang gawain nang walang downstream na pagsasanay sa [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) na papel. Ang pangunahing ideya ay maaaring imodelo ang maraming iba pang gawain gamit ang **pagbuo ng teksto**, dahil ang pag-unawa sa teksto ay nangangahulugan, sa diwa nito, ng kakayahang bumuo nito. Dahil sinanay ang modelo sa napakaraming teksto na sumasaklaw sa kaalaman ng tao, nagiging maalam din ito tungkol sa napakaraming paksa.

> Bahagi rin ng pag-unawa at kakayahang bumuo ng teksto ang pagkakaroon ng kaalaman tungkol sa mundong nakapaligid sa atin. Natututo rin ang mga tao sa malaking bahagi sa pamamagitan ng pagbabasa, at kahawig nito ang GPT network.

Gumagana ang mga network na bumubuo ng teksto sa pamamagitan ng paghula sa posibilidad ng susunod na salita $$P(w_N)$$ Gayunman, katumbas ng dalas ng salitang ito sa corpus ng teksto ang walang-kondisyong posibilidad ng susunod na salita. Naibibigay sa atin ng GPT ang **kondisyunal na posibilidad** ng susunod na salita, batay sa mga naunang salita: $$P(w_N | w_{n-1}, ..., w_0)$$

> Mababasa mo ang higit pa tungkol sa mga posibilidad sa aming [Kurikulum sa Data Science para sa mga Baguhan](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Maaaring tukuyin ang kalidad ng modelong bumubuo ng wika gamit ang **perplexity**. Isa itong panloob na panukat na nagbibigay-daan sa atin na sukatin ang kalidad ng modelo nang walang dataset na espesipiko sa gawain. Nakabatay ito sa konsepto ng *posibilidad ng isang pangungusap* —nagtatalaga ang modelo ng mataas na posibilidad sa pangungusap na malamang na tunay ((ibig sabihin, hindi **nalilito** rito ang modelo), at mababa ang posibilidad sa mga pangungusap na hindi gaanong makabuluhan (hal. *Kaya ba nitong gawin iyon?*). Kapag binigyan natin ang modelo ng mga pangungusap mula sa tunay na corpus ng teksto, aasahan nating mataas ang posibilidad ng mga ito, at mababa ang **perplexity**. Sa matematika, tinutukoy ito bilang normalisadong kabaligtaran ng posibilidad ng set ng pagsubok:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Maaari kang mag-eksperimento sa pagbuo ng teksto gamit ang [Write With Transformer, isang demo ng Hugging Face na nagpapatakbo ng mas lumang mga GPT-2 model](https://transformer.huggingface.co/doc/gpt2-large)**. Mas lumang demo ito, kaya maaaring mabagal o hindi ito magamit paminsan-minsan. Sa editor na ito, sisimulan mong isulat ang teksto mo, at kapag pinindot mo ang **[TAB]** mag-aalok ito sa iyo ng ilang opsiyon para sa pagpapatuloy. Kung masyadong maikli ang mga ito, o hindi ka nasisiyahan sa mga ito, pindutin ang [TAB] muli, at makakakita ka ng mas maraming opsiyon, kabilang ang mas mahahabang bahagi ng teksto.

## Pamilya ang GPT

Hindi iisang modelo ang GPT, kundi koleksiyon ng mga modelong binuo at sinanay ng [OpenAI](https://openai.com). 

Narito ang tatlong makasaysayang halimbawa. Ipinapakita ng mga ito kung paano lumawak ang pamilya, at hindi mga rekomendasyon ang mga ito kung aling modelo ang gagamitin sa kasalukuyan:

| [GPT-2](https://openai.com/index/better-language-models/) (inihayag noong 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (inilarawan noong 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (iniulat noong 2023) |
| -- | -- | -- |
| Isang malaking modelong pangwika na nakabatay sa transformer, na may 1.5 bilyong parameter at sinanay sa dataset na binubuo ng 8 milyong web page. | Isang autoregressive na modelo ng wika (hinuhulaan nito ang bawat susunod na salita batay sa mga naunang salita) na may 175 bilyong parameter. | Isang multimodal na modelong tumatanggap ng mga input na larawan at teksto at bumubuo ng mga output na teksto. Hindi inilalahad sa teknikal na ulat nito ang laki ng modelo. |

Mula sa naka-link na anunsiyo, papel at ulat ang mga bilang. Dahil walang ibinibigay na laki ang ulat tungkol sa GPT-4, ituring na hindi beripikado ang anumang bilang ng parameter para sa GPT-4 na makita mong binanggit.

## Magpatakbo ng modelo nang lokal o tumawag sa naka-host na deployment

May dalawang paraan para gumamit ng modelo ng wika:

* **Lokal na modelo**: Tumatakbo ang modelo sa sarili mong computer. Ginagamit ng [halimbawang notebook](GPT-PyTorch.ipynb) sa araling ito ang paraang ito: dina-download nito ang [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), isang maliit at bukas na modelo (na may 362 milyong parameter at lisensiyang Apache-2.0) na sinanay upang hulaan ang susunod na salita sa teksto, at pinapatakbo ito gamit ang `transformers` library ng Hugging Face. Ang orihinal na OpenAI GPT ("GPT-1", 2018) ang makasaysayang panimulang punto, pero napakaliit nito para masunod ang mga prompt ng notebook. Hindi mo kailangan ng Azure account, subscription o API key.
* **Naka-host na modelo**: Pinapatakbo ng serbisyong cloud ang modelo para sa iyo. Sa Microsoft Foundry, gagawa ka ng *deployment* (isang pinangalanang endpoint ng modelo) sa sarili mong Azure subscription at tatawagin ito gamit ang pangalan nito. Opsiyonal ang paraang ito, nangangailangan ng Azure subscription at maaaring may bayad. Inaalis ng serbisyo ang mga modelo ayon sa [inilathalang iskedyul ng pag-aalis](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), kaya maaaring hindi na iniaalok ang modelong nabasa mo sa isang papel o mas lumang tutorial. Tingnan kung aling modelo at bersiyon ang ginagamit ng deployment mo at kung kailan ito aalisin.

Mga opsiyonal na dagdag: magpatakbo ng maliit na modelo sa computer mo gamit ang [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md), o sumubok ng naka-host na deployment gamit ang [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Prompt Engineering

Dahil sinanay ang GPT gamit ang napakaraming datos upang maunawaan ang wika at code, nagbibigay ito ng mga output bilang tugon sa mga input (na prompt). Mga input o query ng GPT ang mga prompt na nagbibigay rito ng mga tagubilin tungkol sa mga gawaing dapat nitong isagawa. Upang makuha ang ninanais na resulta, kailangan ang pinakamabisang prompt, na kinabibilangan ng pagpili ng mga tamang salita, format, parirala o maging mga simbolo. Ang paraang ito ay [Prompt Engineering](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Nagbibigay sa iyo ang dokumentasyong ito](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) ng higit pang impormasyon tungkol sa prompt engineering.

## ✍️ Halimbawang Notebook: [Pag-eeksperimento sa modelong istilong GPT](GPT-PyTorch.ipynb)

Ipagpatuloy ang pag-aaral mo sa mga sumusunod na notebook:

* [Pagbuo ng teksto gamit ang maliit na modelong istilong GPT at Hugging Face Transformers](GPT-PyTorch.ipynb)

## Konklusyon

Hindi lamang hinuhulaan ng mga bagong pangkalahatang modelong pangwika na paunang sinanay ang kayarian ng wika, kundi naglalaman din ang mga ito ng napakaraming natural na wika. Kaya epektibo silang magagamit upang lutasin ang ilang gawaing NLP sa mga sitwasyong zero-shot o few-shot.

## [Pagsusulit pagkatapos ng leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->