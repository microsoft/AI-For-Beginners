# Optional: How to generate and edit images with MAI image model

> **Status: we test am live with one model, but e get limits.** On 2026-12-11, we test the `generate` and `edit` operations, Microsoft Entra ID sign-in, size checks, the image budget and the error messages for wrong deployment name and too many requests (429) against one private test deployment of MAI image model. We no test API-key sign-in, content-filter errors, redirects, JPEG and multi-image edits, or sizes wey pass 1,048,576 pixels **live** ; na only some of dem we test with local fake server (we test only some of dem with local fake server). Dem go retire that test model on 2027-05-01, so e no meet this course six-month rule; this lab no name any default model and no recommend one. See [Before you start](#before-you-start).

This na **optional** hosted lab. You fit run all the other vision lessons for your own computer. This one dey call model wey dey cloud, so you need Azure account and deployed model, and dem go charge you for each image.

## Wetin you go learn

- How to tell image model make e **generate** picture from text.
- How to tell am make e **edit** picture wey you give am.
- How to keep lab small and cheap with image budget wey dey built inside.
- How to use images wey model generate responsibly.

## Wetin MAI image models fit and no fit do

MAI image models dey take **text and images, then dem dey produce image**. Dem dey create and edit pictures.

Dem **no** look picture and tell you wetin dey inside. As far as the Microsoft Learn pages we check on 2026-12-11 show, no MAI model dey do image classification, object detection or segmentation. Na why the classification, detection and segmentation lessons for this section remain as dem be. The point of those lessons na to learn how those models dey work.

## Before you start

### First check the model lifecycle

Model availability dey change quick. On **2026-12-11** we find this:

| Model family | Wetin Microsoft Learn talk |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Preview, **dem retire am on 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Dem list am as GA for the [retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) and say dem go retire am on **2027-05-01**. The [models page](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) call dem Preview. Learn no agree with itself for this matter. |
| MAI-Image-2.7, 2.7-Flash | Preview. No row dey for retirement schedule yet. |

So **no MAI image model dey generally available and still get plenty time before retirement** when dem write this lesson. Open the retirement schedule, choose model wey still dey available, and use the deployment name for the place wey this lesson talk `<your-deployment-name>`. The schedule na the correct source, no be this table.

### Cost

Each image dey cost money. We no fit read the current price because (the Azure pricing page dey load the numbers with scripts). Check the [Azure pricing page](https://azure.microsoft.com/pricing/) before you start. One sample from Microsoft talk say $0.05 for each image for MAI-Image-2.5, but dem don retire am, so no depend on that price.

The notebook dey use **5 images** and e dey stop at **10**. Change the budget only if you sabi the cost.

### Rate limits

New accounts fit get low limits. Learn talk say tier 1 na 6 requests per minute for 2.6 models and 2 per minute for 2.5 models, and tier 0 (free) na 0. If you get "too many requests" error (HTTP 429, code `RateLimitReached`), wait for the time wey the service send inside the `retry-after-ms` header (the message dey show am in seconds) then try again. Deployment wey get very small capacity dey return this error often, even if na one request after another. The code no dey retry for you, na by choice, so you no go pay for retry wey you no see. 429 no produce image, so e no count for your image budget.

Two other things we see during the live test: wrong deployment name dey give HTTP 404 with code `DeploymentNotFound`, and edit dey return PNG wey size no always match the input size (input of 768 x 768 come back as 1024 x 1024), so check the result size instead of assuming.

### Wetin you need

- Azure subscription and Microsoft Foundry resource.
- MAI image model wey don deploy. To deploy am, you need role like Cognitive Services Contributor.
- Permission to call the model. We no fit find which data-plane role Entra ID need, so ask the resource owner.
- Python 3 (we run the offline tests with 3.13).

## Setup

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Set these environment variables. The notebook dey read dem and e no dey print dem.

| Variable | Meaning |
|---|---|
| `MAI_ENDPOINT` | Your resource address, like `https://<resource>.services.ai.azure.com` (no path for the end) |
| `MAI_IMAGE_DEPLOYMENT` | The name wey you give your deployment. No default dey. |
| `MAI_API_KEY` | Optional. If you no set am, the code go sign in with Microsoft Entra ID instead. |

**Use Entra ID if possible.** E dey use your own sign-in (for example after `az login`) and no secret dey wey fit leak. Use key only if you must, keep am for environment variable, and no ever paste am inside notebook or commit am.

## Run the lab

Open [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) then run am one cell at a time. E go:

1. Connect, then check your settings before e send anything.
2. Generate picture of mug.
3. Edit that picture.
4. Use Pillow to draw rough sketch and turn am to picture.
5. Compare vague prompt with specific one.
6. Show how much of your budget remain.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) na small client wey you fit read. E dey check image sizes **before** e send am: each side must get at least 768 pixels, and total no fit pass 1,048,576 pixels by default (na the strictest documented limit, so e go work everywhere). Some models fit allow more; the MAI Image 2.7 model card talk say 4,194,304. You fit pass bigger `Limits` if your model allow am.

To run the offline tests (you no need Azure):

```bash
python -m unittest discover -s tests -v
```

## Use images responsibly

Image models fit still produce harmful or unfair pictures even with Microsoft safety filters. Learn mention violence, sexual content, public figures and trademarks as areas wey fit cause risk.

- **No** generate or edit pictures of real people without their consent, or use am to imitate person.
- **No** edit photos of children. By default, dem dey block realistic edits of minors.
- **No** use sensitive personal data as prompts or input images.
- People wey model generate fit reflect bias for the training data. Check the whole set, no be just one picture.
- **Talk say na AI generate am** when you share image. We no find any description of built-in provenance or watermark metadata for the article we read, so no assume say the file dey say so by itself.

If filter block request, the code go raise `MAIContentFilterError`. Dem no document the real error format, so the code dey detect am by checking the message. Treat am as best guess.

## More things to read

- [Deploy and use MAI image models in Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Microsoft AI samples](https://github.com/microsoft-foundry/microsoft-ai-samples) (look for the `mai-image` folders)
- Lessons wey relate: [GANs](../10-GANs/README.md) and [Multi-modal networks](../../X-Extras/X1-MultiModal/README.md)

## Assignment

Do the [assignment](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->