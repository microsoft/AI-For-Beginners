# Pagmomodelo ng Wika

Ang mga semantic embedding, tulad ng Word2Vec at GloVe, ay sa katunayan unang hakbang tungo sa **pagmomodelo ng wika** — paglikha ng mga modelong kahit paano ay *umuunawa* (o *kumakatawan sa*) kalikasan ng wika.

## [Pagsusulit bago ang lektura](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Ang pangunahing ideya sa likod ng pagmomodelo ng wika ay sanayin ang mga ito gamit ang mga dataset na walang label sa paraang unsupervised. Mahalaga ito dahil napakaraming tekstong walang label ang maaari nating gamitin, samantalang laging malilimitahan ang dami ng tekstong may label ng dami ng pagsisikap na kaya nating ilaan sa paglalagay ng mga label. Kadalasan, nakakabuo tayo ng mga language model na kayang **manghula ng mga nawawalang salita** sa teksto, dahil madaling takpan ang isang salitang pinili nang sapalaran sa teksto at gamitin ito bilang sample sa pagsasanay.

## Pagsasanay ng mga Embedding

Sa mga nauna nating halimbawa, gumamit tayo ng mga semantic embedding na paunang sinanay, pero kawili-wiling makita kung paano maaaring sanayin ang mga embedding na iyon. May ilang posibleng ideyang magagamit:

* **N-Gram** na pagmomodelo ng wika, kung saan hinuhulaan natin ang isang token sa pamamagitan ng pagtingin sa N na naunang token (N-gram)
* **Continuous Bag-of-Words** (CBoW), kung saan hinuhulaan natin ang token sa gitna $W_0$ sa isang pagkakasunod-sunod ng mga token $W_{-N}$, ..., $W_N$.
* **Skip-gram**, kung saan hinuhulaan natin ang isang hanay ng mga katabing token {$W_{-N},\tuldok-tuldok, W_{-1}, W_1,\tuldok-tuldok, W_N$} mula sa token sa gitna $W_0$.

![larawan mula sa papel tungkol sa pag-convert ng mga salita tungo sa mga vector](../../../../../translated_images/tl/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Larawan mula sa [artikulong ito](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Mga Halimbawang Notebook: Pagsasanay ng modelong CBoW

Ipagpatuloy ang pag-aaral mo sa mga sumusunod na notebook:

* [Pagsasanay ng CBoW Word2Vec gamit ang TensorFlow](CBoW-TF.ipynb)
* [Pagsasanay ng CBoW Word2Vec gamit ang PyTorch](CBoW-PyTorch.ipynb)

## Pagsasanay ng Word2Vec at FastText gamit ang Gensim

Pagkatapos mong sumulat ng training loop, subukan ang isang library na siyang bahala sa loop para sa iyo. [Pagsasanay ng Word2Vec at FastText gamit ang Gensim](Embeddings-Gensim.ipynb), na orihinal na iniambag ni @pravin-python, ay nagsasanay ng mga CBoW, skip-gram at FastText embedding gamit ang AG News. Sinusuri nito ang magkakatulad na salita, inilalarawan sa pamamagitan ng biswal ang mga vector, sine-save at nilo-load muli ang mga ito, at inihahambing ang mga embedding na hindi ina-update at ang mga inaangkop sa pagsasanay sa isang news classifier.

Gumamit ng Python 3.11 o 3.12 kasama ang Gensim 4.4.0. I-install ang [requirements](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) ng notebook na ito sa hiwalay na environment; pinananatili ng file na magkakasama ang NumPy 1.26.4 at SciPy 1.17.1. Tumagal ng 143 segundo ang buong CPU run sa Linux Docker noong 2026-12-12 gamit ang Python 3.11.18, at 151 segundo gamit ang Python 3.12.16, sa limitasyong apat na CPU at mga default na setting ng data at pagsasanay. Mga sukat ito, hindi mga limitasyon sa oras; maaaring mas matagal sa ibang makina. Ipinapaliwanag ng notebook kung paano nito pinangangasiwaan ang mga artikulong walang kilalang salita.

## Konklusyon

Sa nakaraang aralin, nakita natin na parang mahika ang paggana ng mga word embedding! ! Alam na natin ngayon na hindi naman napakakomplikado ang pagsasanay ng mga word embedding, at dapat kaya na nating sanayin ang sarili nating mga word embedding para sa tekstong espesipiko sa isang domain kung kinakailangan. 

## [Pagsusulit pagkatapos ng lektura](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Pagrepaso at Sariling Pag-aaral

* [Opisyal na tutorial ng PyTorch tungkol sa pagmomodelo ng wika](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Opisyal na tutorial ng TensorFlow tungkol sa pagsasanay ng modelong Word2Vec](https://www.TensorFlow.org/tutorials/text/word2vec).
* Tingnan ang [dokumentasyon ng Gensim Word2Vec](https://radimrehurek.com/gensim/models/word2vec.html) para sa mga parameter ng pagsasanay ng library.

## 🚀 [Takdang-Aralin: Sanayin ang Modelong Skip-Gram](lab/README.md)

Sa laboratoryo, hinahamon ka naming baguhin ang code mula sa araling ito upang sanayin ang modelong skip-gram sa halip na CBoW. [Basahin ang mga detalye](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->