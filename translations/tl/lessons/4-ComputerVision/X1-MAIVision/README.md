# Opsyonal: Pagbuo at pag-edit ng mga larawan gamit ang MAI image model

> **Katayuan: nasubukan nang live sa isang modelo, na may mga limitasyon.** Noong 2026-12-11, ang `generate` at `edit` mga operasyon, pag-sign in gamit ang Microsoft Entra ID, pagsusuri ng laki, ang budget para sa mga larawan, at mga mensahe ng error para sa maling pangalan ng deployment at sa sobrang dami ng kahilingan (429) ay sinubukan laban sa pribadong test deployment ng isang MAI image model. Hindi sinubukan nang live ang pag-sign in gamit ang API key, mga error ng content filter, mga redirect, pag-edit ng JPEG at maraming larawan, at mga laki na lampas sa 1,048,576 pixel **hindi** nang live (ilan lamang ang sinubukan laban sa isang lokal na pekeng server). Magre-retire ang test model na iyon sa 2027-05-01, kaya hindi ito pasok sa anim na buwang patakaran ng kursong ito; walang default na modelong pinangalanan sa lab na ito at wala rin itong inirerekomenda. Tingnan ang [Bago ka magsimula](#before-you-start).

Isa itong **opsyonal na** lab na naka-host. Pinapatakbo sa sarili mong computer ang iba pang mga aralin tungkol sa vision. Tumatawag ang lab na ito sa modelong nasa cloud, kaya kailangan nito ng Azure account at naka-deploy na modelo, at may bayad ang bawat larawan.

## Ano ang matututunan mo

- Paano utusan ang image model na **bumuo** ng larawan mula sa teksto.
- Paano ito utusang **mag-edit** ng larawang ibibigay mo rito.
- Paano panatilihing maliit at mura ang isang lab gamit ang nakalaang budget para sa mga larawan.
- Paano gamitin nang responsable ang mga larawang binuo.

## Ano ang kaya at hindi kayang gawin ng mga MAI image model

Tumatanggap ang mga MAI image model ng **teksto at mga larawan bilang input, at gumagawa ng larawan bilang output**. Gumagawa at nag-e-edit ang mga ito ng mga larawan.

Hindi **tumingin sa isang larawan at magsabi kung ano ang nilalaman nito. Batay sa mga pahina ng Microsoft Learn na sinuri namin noong 2026-12-11, walang MAI model na gumagawa ng image classification, object detection o segmentation. Kaya nananatili ang mga aralin tungkol sa classification, detection at segmentation sa seksiyong ito. Layunin ng mga araling iyon na ituro kung paano gumagana ang mga modelong iyon.** tumingin sa isang larawan at magsabi kung ano ang nilalaman nito. Batay sa mga pahina ng Microsoft Learn na sinuri namin noong 2026-12-11, walang MAI model na gumagawa ng image classification, object detection o segmentation. Kaya nananatili ang mga aralin tungkol sa classification, detection at segmentation sa seksiyong ito. Layunin ng mga araling iyon na ituro kung paano gumagana ang mga modelong iyon.

## Bago ka magsimula

### Suriin muna ang lifecycle ng modelo

Mabilis magbago ang availability ng mga modelo. Noong **2026-12-11** ito ang nakita namin:

| Pamilya ng modelo | Ayon sa Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Preview, **nag-retire noong 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Nakalista bilang GA sa [iskedyul ng pagreretiro](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) na may pagreretiro sa **2027-05-01**. Tinatawag silang Preview sa [pahina ng mga modelo](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) . Hindi magkatugma ang sinasabi ng Learn tungkol dito. |
| MAI-Image-2.7, 2.7-Flash | Preview. Wala pa sa iskedyul ng pagreretiro. |

Kaya **walang MAI image model na parehong karaniwang available at malayo pa sa pagreretiro** nang isulat ang araling ito. Buksan ang iskedyul ng pagreretiro, pumili ng modelong available pa, at gamitin ang pangalan ng deployment nito sa mga bahaging nagsasabing `<your-deployment-name>`. Ang iskedyul ang opisyal na batayan, hindi ang talahanayang ito.

### Gastos

May bayad ang bawat larawan. Hindi namin mabasa ang kasalukuyang presyo dahil (naglo-load ng mga numero ang pahina ng pagpepresyo ng Azure gamit ang mga script). Tingnan ang [pahina ng pagpepresyo ng Azure](https://azure.microsoft.com/pricing/) bago ka magsimula. Naglista ang isang halimbawa mula sa Microsoft ng $0.05 bawat larawan para sa MAI-Image-2.5, na nag-retire na, kaya huwag itong pagbatayan.

Gumagamit ang notebook ng **5 larawan** at humihinto sa **10**. Baguhin lamang ang budget kung nauunawaan mo ang gastos.

### Mga limitasyon sa rate

Maaaring makaranas ng mababang limitasyon ang mga bagong account. Nakalista sa Learn ang tier 1 na may 6 na kahilingan kada minuto para sa mga 2.6 model at 2 kada minuto para sa mga 2.5 model, at ang tier 0 (libre) na 0. Kung makakuha ka ng error na "too many requests" (HTTP 429, code `RateLimitReached`), hintayin ang oras na ipinapadala ng serbisyo sa `retry-after-ms` header (ipinapakita ito ng mensahe sa segundo) at subukang muli. Madalas ibinabalik ng deployment na may napakaliit na kapasidad ang error na ito, kahit sunod-sunod ang iisang kahilingan. Sadyang hindi awtomatikong sumusubok muli ang code para sa iyo, para hindi ka magbayad sa hindi nakikitang muling pagsubok. Walang nalikhang larawan dahil sa 429, kaya hindi ito ibinabawas sa budget mo para sa mga larawan.

Dalawa pang bagay ang nakita sa live na pagsubok: nagbabalik ng HTTP 404 ang maling pangalan ng deployment na may code `DeploymentNotFound`, at nagbabalik ang pag-edit ng PNG na hindi palaging kapareho ng laki ng input (bumalik bilang 1024 x 1024 ang 768 x 768 na input), kaya basahin ang laki ng resulta sa halip na ipagpalagay ito.

### Mga kailangan

- Isang Azure subscription at Microsoft Foundry resource.
- Isang naka-deploy na MAI image model. Kailangan ng tungkuling gaya ng Cognitive Services Contributor para mag-deploy.
- Pahintulot na tawagan ang modelo. Hindi namin matukoy kung aling data-plane role ang kailangan ng Entra ID, kaya magtanong sa may-ari ng resource.
- Python 3 (isinagawa ang mga offline na pagsubok gamit ang 3.13).

## Pag-setup

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Itakda ang mga environment variable na ito. Binabasa ng notebook ang mga ito at hindi kailanman ipinapakita ang mga ito.

| Variable | Kahulugan |
|---|---|
| `MAI_ENDPOINT` | Address ng resource mo, gaya ng `https://<resource>.services.ai.azure.com` (walang path sa dulo) |
| `MAI_IMAGE_DEPLOYMENT` | Pangalan ng deployment na ibinigay mo. Walang default. |
| `MAI_API_KEY` | Opsyonal. Kung hindi ito nakatakda, magso-sign in ang code gamit ang Microsoft Entra ID sa halip. |

**Mas piliin ang Entra ID.** Ginagamit nito ang sarili mong pag-sign in (halimbawa, pagkatapos ng `az login`) at walang lihim na maaaring maibunyag. Gumamit lamang ng key kung kinakailangan, itago ito sa isang environment variable, at huwag itong i-paste sa notebook o isama sa commit.

## Patakbuhin ang lab

Buksan ang [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) at patakbuhin ito nang paisa-isa bawat cell. Gagawin nito ang mga sumusunod:

1. Kumonekta at tingnan ang iyong mga setting bago magpadala ng anuman.
2. Bumuo ng larawan ng isang mug.
3. I-edit ang larawang iyon.
4. Gumuhit ng magaspang na sketch gamit ang Pillow at gawin itong larawan.
5. Paghambingin ang malabong prompt at ang tiyak na prompt.
6. Ipakita kung gaano pa kalaki ang natitirang budget mo.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) ay isang maliit na client na maaari mong basahin. Sinusuri nito ang laki ng larawan **bago** magpadala: hindi bababa sa 768 pixel ang bawat gilid, at hindi hihigit sa 1,048,576 pixel ang kabuuan bilang default (ang pinakamahigpit na nakadokumentong limitasyon, kaya gumagana ito saanman). Pinapayagan ng ilang modelo ang mas malaki; nakasaad sa model card ng MAI Image 2.7 ang 4,194,304. Maaari kang magpasa ng mas malaki gamit ang `Limits` kung pinapayagan ito ng modelo mo.

Para patakbuhin ang mga offline na pagsubok (hindi kailangan ng Azure):

```bash
python -m unittest discover -s tests -v
```

## Responsableng paggamit ng mga larawan

Maaari pa ring gumawa ang mga image model ng mapaminsala o hindi patas na mga larawan kahit may mga safety filter ng Microsoft. Tinutukoy ng Learn ang karahasan, seksuwal na nilalaman, mga public figure at mga trademark bilang mga posibleng panganib.

- **Huwag** bumuo o mag-edit ng mga larawan ng mga totoong tao nang walang pahintulot nila, o para gayahin ang isang tao.
- **Huwag** mag-edit ng mga larawan ng mga bata. Naka-block bilang default ang mga photorealistic na pag-edit ng mga menor de edad.
- **Huwag** gumamit ng sensitibong personal na datos bilang mga prompt o input na larawan.
- Maaaring magpakita ng pagkiling mula sa training data ang mga taong binuo. Suriin ang buong set, hindi lang ang isang larawan.
- **Sabihing binuo ito ng AI** kapag nagbahagi ka ng larawan. Wala kaming nakitang paglalarawan sa artikulong binasa namin tungkol sa built-in na provenance o watermark metadata, kaya huwag ipagpalagay na nakasaad ito mismo sa file.

Kung bina-block ng filter ang isang kahilingan, naglalabas ang code ng `MAIContentFilterError`. Hindi nakadokumento ang aktuwal na format ng error, kaya tinutukoy ito ng code sa pamamagitan ng pagsusuri sa mensahe. Ituring itong pinakamainam na pagtatantiya lamang.

## Karagdagang babasahin

- [Mag-deploy at gumamit ng mga MAI image model sa Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Iskedyul ng pagreretiro ng modelo](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Mga sample ng Microsoft AI](https://github.com/microsoft-foundry/microsoft-ai-samples) (hanapin ang mga `mai-image` folder)
- Mga kaugnay na aralin: [GANs](../10-GANs/README.md) at [Mga multimodal network](../../X-Extras/X1-MultiModal/README.md)

## Takdang-aralin

Gawin ang [takdang-aralin](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->