# Mga Multimodal na Network

Matapos magtagumpay ang mga transformer model sa paglutas ng mga gawain sa NLP, inilapat ang mga katulad na arkitektura sa computer vision. Pinagsasama ng mga multimodal na modelo ang iba't ibang uri ng datos, gaya ng mga larawan at teksto. Ipinapakilala sa araling ito ang CLIP, na nagtutugma ng mga larawan at teksto, at pagkatapos ay ang mga generator na lumilikha ng mga larawan mula sa teksto: DALL·E (isang retiradong modelo na pinanatili bilang sanggunian sa kasaysayan) at ang mga naka-host na text-to-image model na pumalit dito.

## Paunang Pagsasanay sa Wika at Larawan sa Pamamagitan ng Paghahambing (CLIP)

Ang pangunahing ideya ng CLIP ay maihambing ang mga text prompt sa isang larawan at matukoy kung gaano katugma ang larawan sa prompt.

![Gumagamit ang CLIP ng magkahiwalay na encoder ng larawan at teksto upang paghambingin ang mga pares na representasyon](../../../../../translated_images/tl/clip-arch.b3dbf20b4e8ed8be.webp)

> *Larawan mula sa [blog post ng CLIP ng OpenAI](https://openai.com/index/clip/)*

Sinasanay ang modelo gamit ang mga larawang nakuha mula sa Internet at ang mga caption ng mga ito. Para sa bawat batch, kumukuha tayo ng N pares ng (larawan at teksto), at kino-convert ang mga ito sa ilang representasyong vector na I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Pagkatapos ay itinutugma ang mga representasyong ito. Itinatakda ang loss function upang mapalaki ang cosine similarity sa pagitan ng mga vector na tumutugma sa iisang pares (hal. I<sub>i</sub> at T<sub>i</sub>), at mapaliit ang cosine similarity sa pagitan ng lahat ng iba pang pares. Ito ang dahilan kung bakit tinatawag na **contrastive**.

Makukuha ang modelo at library ng CLIP mula sa [GitHub repository ng OpenAI](https://github.com/openai/CLIP). Inilalarawan ang pamamaraang ito sa [blog post ng CLIP ng OpenAI](https://openai.com/index/clip/), at mas detalyado sa papel na [Pagkatuto ng mga Naililipat na Visual na Modelo mula sa Supervision ng Natural na Wika](https://arxiv.org/pdf/2103.00020.pdf).

Kapag na-pre-train na ang modelong ito, maaari natin itong bigyan ng mga larawan at text prompt upang makakuha ng mga similarity score. Nagbibigay ang softmax sa mga score ng mga relatibong halaga para sa mga ibinigay na kandidato, hindi ng mga naka-calibrate na posibilidad na totoo ang isang paglalarawan. Nakadepende ang mga score at prediksyon sa mga piniling prompt at alternatibo. Magagamit ang CLIP sa ilang gawain:

**Pag-uuri ng Larawan**

Ipagpalagay na kailangan nating uriin ang mga larawan bilang, halimbawa, pusa, aso, o tao. Sa ganitong sitwasyon, maaari nating bigyan ang modelo ng isang larawan at sunod-sunod na text prompt: "*larawan ng pusa*", "*larawan ng aso*", "*larawan ng tao*". Piliin ang prompt na may pinakamataas na similarity score, habang isinasaisip na maaaring wala sa mga pagpipilian ang tamang paglalarawan.

![Ang parehong diagram ng CLIP: iniiskoran ang bawat larawan batay sa bawat text prompt sa isang grid; pinipili sa pag-uuri ang pinakamataas na score sa hanay ng isang larawan](../../../../../translated_images/tl/clip-class.3af42ef0b2b19369.webp)

> *Larawan mula sa [blog post ng CLIP ng OpenAI](https://openai.com/index/clip/)*

**Paghahanap ng Larawan Batay sa Teksto**

Maaari rin nating gawin ang kabaligtaran. Kung mayroon tayong koleksiyon ng mga larawan, maipapasa natin ang koleksiyong ito sa modelo kasama ang isang text prompt — ibibigay nito sa atin ang larawang pinakatugma sa prompt.

## ✍️ Halimbawa: [Paggamit ng CLIP sa Pag-uuri at Paghahanap ng Larawan](Clip.ipynb)

Buksan ang [Clip.ipynb](Clip.ipynb) notebook upang makita kung paano gumagana ang CLIP.

## Pagbuo ng Larawan gamit ang VQGAN+CLIP

Magagamit din ang CLIP para sa **pagbuo ng larawan** mula sa text prompt. Para magawa ito, kailangan natin ng **modelo ng generator** na makagagawa ng mga larawan batay sa isang input na vector. Isa sa mga modelong ito ay tinatawag na [VQGAN](https://compvis.github.io/taming-transformers/) (GAN na may Quantization ng Vector).

Pinagsasama ng pamamaraang VQGAN ang convolutional na encoder at decoder ng larawan at isang natutuhang **codebook**, isang koleksiyon ng mga bahaging larawan na maaaring gamitin muli. Sa pagsasanay, tumutulong ang isang patch-based na **discriminator** sa decoder upang makagawa ng makatotohanang detalye. Isa itong network na sumusuri kung mukhang tunay ang bawat patch ng larawan. Pagkatapos, natututo ang isang autoregressive transformer na hulaan ang mga pagkakasunod-sunod ng entry sa codebook, na siyang paraan ng orihinal na gawa sa pagbuo ng mga bagong larawan. Maaaring gumamit ang hiwalay na CLIP-guided na optimization ng decoder nang hindi nagsa-sample mula sa transformer na iyon.

Matuto pa tungkol sa VQGAN sa [Taming Transformers](https://compvis.github.io/taming-transformers/) website.

Hindi ginagarantiyahan ng VQGAN o ng karaniwang GAN na magkakaugnay ang larawang malilikha para sa bawat input. Nagbibigay ang CLIP guidance ng paraan upang itulak ang pagbuo tungo sa isang paglalarawan sa teksto, ngunit hindi nito ginagarantiyang tutugma rito ang resulta.

![Lumilikha ng larawan ang isang generator na inihahambing ng CLIP sa isang text prompt; ginagabayan ng paghahambing ang optimization](../../../../../translated_images/tl/vqgan.5027fe05051dfa31.webp)

Upang makabuo ng larawang tumutugma sa isang text prompt, nagsisimula tayo sa isang random na encoding vector na ipinapadaan sa VQGAN upang makalikha ng larawan. Pagkatapos, ginagamit ang CLIP upang makabuo ng loss function na nagpapakita kung gaano katugma ang larawan sa text prompt. Layunin ngayong paliitin ang loss na ito, gamit ang backpropagation upang isaayos ang mga parameter ng input vector.

Ang isang library na nagpatupad ng VQGAN+CLIP ay [Pixray](https://github.com/pixray/pixray). Hindi nagbago ang pangunahing branch nito mula pa noong 2022, kaya ituring ito bilang halimbawa sa kasaysayan sa halip na kasangkapang dapat simulang gamitin.

![Larawang ginawa ng Pixray](../../../../../translated_images/tl/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Larawang ginawa ng Pixray](../../../../../translated_images/tl/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Larawang ginawa ng Pixray](../../../../../translated_images/tl/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Larawang ginawa mula sa prompt *closeup na watercolor portrait ng isang batang lalaking guro ng panitikan na may hawak na aklat* | Larawang ginawa mula sa prompt *closeup na oil portrait ng isang batang babaeng guro ng computer science na may computer* | Larawang ginawa mula sa prompt *closeup na oil portrait ng matandang lalaking guro ng matematika sa harap ng pisara*

> Mga larawan mula sa **Koleksiyon ng mga Artipisyal na Guro** na koleksiyon ni [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (retirado) at ang pumalit dito

Ang DALL·E ang unang pamilya ng text-to-image ng OpenAI na naging malawak na kilala. Ito ay **retirado**, kaya hindi mo na ito mapapatakbo ngayon. Gayunman, mahalagang malaman ito bilang bahagi ng kasaysayan, dahil gumamit ang dalawang bersiyon ng magkaibang ideya.

* **DALL·E 1** ([anunsiyo](https://openai.com/index/dall-e/)) ay isang bersiyon ng GPT-3 na may 12 bilyong parameter. Binasa nito ang teksto at larawan bilang iisang daloy ng token, kaya nagagawa nitong ipagpatuloy ang text prompt gamit ang mga token ng isang larawan.
* **DALL·E 2** ([anunsiyo](https://openai.com/index/dall-e-2/)) ay gumamit ng **diffusion model** na ginabayan ng mga embedding ng larawan mula sa CLIP sa halip na isang daloy ng token. Nagsisimula ang diffusion model sa random na ingay at inaalis ito nang paisa-isang hakbang. Tingnan ang [paglalarawan ng pananaliksik ng mga may-akda](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

Ang pahina ng OpenAI tungkol sa [mga paghinto sa suporta](https://developers.openai.com/api/docs/deprecations) (na binasa noong 2026-12-11) ay naglilista ng `dall-e-2` at `dall-e-3` na may petsa ng paghinto sa 12 Mayo 2026 at itinuturo ang gabay nito sa pagbuo ng larawan bilang kapalit. Hindi na naglilista ng anumang modelo ng DALL·E ang [listahan ng mga modelong direktang ibinebenta sa Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (na binasa noong 2026-12-11) . Hindi namin nakumpirma kung kailan itinigil ang pagiging available ng DALL·E 1.

### Mga text-to-image model sa kasalukuyan

Sa Microsoft Foundry, pangunahing nagmumula ngayon sa dalawang pamilya ang mga text-to-image model: ang mga modelo ng OpenAI na **gpt-image** at ang mga modelo ng Microsoft na **MAI-Image** . Inililista ng pahina ng Learn sa itaas ang mga modelo ng gpt-image, at ginagamit ng opsyonal na [lab para sa mga modelo ng MAI image](../../4-ComputerVision/X1-MAIVision/README.md) ang MAI-Image API.

Paano naiiba ang mga ito sa mga pamamaraan noong 2021 at 2022? Karaniwan nang batayan ng mga image generator ang diffusion, ang ideyang nasa likod ng DALL·E 2, at inilalarawan ng Microsoft ang MAI-Image 2.7 bilang nakabatay sa diffusion sa [card ng modelo nito](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (ang PDF na binasa namin ay may petsang Nobyembre 2026). Wala kaming mahanap na maihahambing na paglalarawan ng arkitektura para sa mga modelo ng gpt-image, kaya hindi kami nag-aangkin ng gayon. Mas madaling tiyakin ang dalawang praktikal na pagkakaiba: maaari ring **mag-edit** ng larawang ibinigay mo ang mga kasalukuyang modelo, at ginagamit mo ang mga ito bilang naka-host na serbisyo sa sarili mong deployment sa halip na ikaw mismo ang magpatakbo ng modelo.

Mabilis magbago ang mga pangalan at petsa ng modelo, kaya larawan lamang sa isang takdang panahon ang talahanayang ito, hindi rekomendasyon. Tingnan ang [iskedyul ng paghinto sa suporta ng mga modelo sa Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) bago gumamit ng anumang modelo.

**Mga modelo ng larawan noong Disyembre 2026** (Microsoft Learn, binasa noong 2026-12-11)

| Modelo | Yugto | Petsa ng paghinto sa suporta |
|---|---|---|
| gpt-image-1 | Preview | 2026-10-28 (nagretiro na) |
| gpt-image-1-mini | GA | 2027-04-07 |
| gpt-image-1.5 | GA | 2027-06-16 |
| gpt-image-2 | GA | 2027-10-21 |
| gpt-image-2.5-flare | GA | 2027-09-09 |
| gpt-image-2.5-sunburst | GA | 2027-09-09 |
| MAI-Image-2.6 at 2.6-Flash | GA ayon sa iskedyul ng paghinto sa suporta, Preview sa pahina ng mga modelo | 2027-05-01 |
| MAI-Image-2.7 at 2.7-Flash | Preview | hindi nakalista |

Maaaring magkaiba ang mga petsa para sa sariling API ng OpenAI at sa Azure. Halimbawa, nakalista sa pahina ng OpenAI tungkol sa paghinto sa suporta ang `gpt-image-2` na may petsa ng paghinto sa 10 Pebrero 2027, na mas maaga kaysa sa petsa sa Azure sa itaas. Palaging tingnan ang platform na gagamitin mo. Hindi rin namin nakumpirma kung bukas sa mga bagong user ang bawat modelo o kung kailangan ng pagpaparehistro; sinasabi ng [pahina para sa limitadong access](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) na kailangan lamang magparehistro para sa mga modelong minarkahang may limitadong access.

### Text-to-video

Nakakagawa rin ang mga modelo ng maiikling video mula sa teksto. Pinakakilala ang Sora ng OpenAI. Sinasabi sa [artikulo ng tulong ng OpenAI](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (na binasa noong 2026-12-11) na itinigil ang mga karanasan sa web at app ng Sora noong 26 Abril 2026 at ang Sora API noong 24 Setyembre 2026. Inililista rin sa parehong pahina tungkol sa paghinto sa suporta ang `sora-2` na walang katumbas na kapalit. Gayunman, inilalarawan pa rin sa pahina ng mga modelo ng Microsoft Learn ang `sora-2` bilang “nasa preview” sa araw ding iyon, at hindi namin natiyak ang petsa ng paghinto nito sa Azure. Dahil hindi nagkakatugma ang mga sanggunian, hindi gumagamit o nagrerekomenda ng modelo ng video ang araling ito.

## Mga larawan mula 2023

Ginawa ang tatlong larawang ito noong Hunyo 2023 gamit ang DALL·E 2, na retirado na ngayon. Ipinapakita ng mga ito ang kakayahan ng mga image generator noon; gumamit ng kasalukuyang modelo kung nais mong ulitin ang eksperimento.

![Closeup na watercolor portrait ng isang batang lalaking guro ng panitikan na may hawak na aklat](../../../../../translated_images/tl/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Closeup na oil portrait ng isang batang babaeng guro ng computer science na may computer](../../../../../translated_images/tl/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Oil portrait ng isang nakatatandang lalaking guro ng matematika na nakatayo sa harap ng pisara](../../../../../translated_images/tl/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Hunyo 2023, DALL·E 2 (retirado). Prompt: *closeup na watercolor portrait ng isang batang lalaking guro ng panitikan na may aklat* | Hunyo 2023, DALL·E 2 (retirado). Prompt: *closeup na oil portrait ng isang batang babaeng guro ng computer science na may computer* | Hunyo 2023, DALL·E 2 (retirado). Prompt: *closeup na oil portrait ng matandang lalaking guro ng matematika sa harap ng pisara*

Maaaring magpakita ang mga larawang nabuo ng mga pagkiling sa datos ng pagsasanay o magkamali sa paglalarawan ng mga tao at detalye. Suriin kung angkop ang mga output sa nilalayong gamit, sabihin sa mga tao kapag AI ang gumawa ng larawan, at huwag ituring na ebidensiya ang nabuong nilalaman.

## Pagsubok sa naka-host na text-to-image model

Kung gusto mong bumuo at mag-edit ng mga larawan gamit ang kasalukuyang naka-host na modelo, tingnan ang opsyonal na [lab para sa mga modelo ng MAI image](../../4-ComputerVision/X1-MAIVision/README.md). Kailangan nito ng Azure account, may bayad ang bawat larawan, at sinubukan ito nang live sa isang modelo noong 2026-12-11.

## Mga sanggunian

* Papel tungkol sa VQGAN: [Taming Transformers para sa Pagbuo ng mga Larawang Mataas ang Resolusyon](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* Papel tungkol sa CLIP: [Pagkatuto ng mga Naililipat na Visual na Modelo mula sa Supervision ng Natural na Wika](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->