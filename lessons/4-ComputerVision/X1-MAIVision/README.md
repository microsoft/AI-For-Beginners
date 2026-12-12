# Optional: Generating and editing images with an MAI image model

> **Status: tested live on one model, with limits.** On 2026-12-11 the `generate` and `edit` operations, Microsoft Entra ID sign-in, size checks, the image budget and the error messages for a wrong deployment name and for too many requests (429) were run against a private test deployment of one MAI image model. API-key sign-in, content-filter errors, redirects, JPEG and multi-image edits, and sizes above 1,048,576 pixels were **not** run live (only some were tested against a local fake server). That test model retires on 2027-05-01, so it does not meet this course's six-month rule; this lab names no default model and does not recommend one. See [Before you start](#before-you-start).

This is an **optional** hosted lab. The rest of the vision lessons run on your own computer. This one calls a model that lives in the cloud, so it needs an Azure account, a deployed model, and it costs money per image.

## What you will learn

- How to ask an image model to **generate** a picture from text.
- How to ask it to **edit** a picture you give it.
- How to keep a lab small and cheap with a built-in image budget.
- How to use generated images responsibly.

## What MAI image models can and cannot do

MAI image models take **text and images in, and produce an image out**. They create and edit pictures.

They do **not** look at a picture and tell you what is in it. As far as the Microsoft Learn pages we checked on 2026-12-11 go, no MAI model does image classification, object detection or segmentation. That is why the classification, detection and segmentation lessons in this section stay as they are. Learning how those models work is the point of those lessons.

## Before you start

### Check the model lifecycle first

Model availability changes quickly. On **2026-12-11** we found this:

| Model family | What Microsoft Learn said |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Preview, **retired 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Listed as GA on the [retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) with retirement on **2027-05-01**. The [models page](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) calls them Preview. Learn disagrees with itself here. |
| MAI-Image-2.7, 2.7-Flash | Preview. No row on the retirement schedule yet. |

So **no MAI image model was both generally available and safely far from retirement** when this lesson was written. Open the retirement schedule, pick a model that is still available, and use its deployment name where this lesson says `<your-deployment-name>`. The schedule is the source of truth, not this table.

### Cost

Each image costs money. We could not read the current price (the Azure pricing page loads its numbers with scripts). Check the [Azure pricing page](https://azure.microsoft.com/pricing/) before you start. A sample from Microsoft listed $0.05 per image for MAI-Image-2.5, which is retired, so do not rely on it.

The notebook uses **5 images** and stops at **10**. Change the budget only if you understand the cost.

### Rate limits

New accounts can hit low limits. Learn lists tier 1 at 6 requests per minute for 2.6 models and 2 per minute for 2.5 models, and tier 0 (free) at 0. If you get a "too many requests" error (HTTP 429, code `RateLimitReached`), wait for the time the service sends in the `retry-after-ms` header (the message shows it in seconds) and try again. A deployment with a very small capacity returns this error often, even for back-to-back single requests. The code does not retry for you, on purpose, so you never pay for a hidden retry. A 429 produced no image, so it does not count against your image budget.

Two other things seen in the live test: a wrong deployment name gives HTTP 404 with code `DeploymentNotFound`, and an edit returns a PNG whose size is not always the size of the input (a 768 x 768 input came back as 1024 x 1024), so read the size of the result instead of assuming it.

### What you need

- An Azure subscription and a Microsoft Foundry resource.
- A deployed MAI image model. Deploying needs a role such as Cognitive Services Contributor.
- Permission to call the model. We could not find which data-plane role Entra ID needs, so ask the resource owner.
- Python 3 (the offline tests were run on 3.13).

## Setup

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Set these environment variables. The notebook reads them and never prints them.

| Variable | Meaning |
|---|---|
| `MAI_ENDPOINT` | Your resource address, like `https://<resource>.services.ai.azure.com` (no path at the end) |
| `MAI_IMAGE_DEPLOYMENT` | The name you gave your deployment. There is no default. |
| `MAI_API_KEY` | Optional. If it is not set, the code signs in with Microsoft Entra ID instead. |

**Prefer Entra ID.** It uses your own sign-in (for example after `az login`) and there is no secret to leak. Use a key only if you must, keep it in an environment variable, and never paste it into a notebook or commit it.

## Run the lab

Open [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) and run it cell by cell. It will:

1. Connect, and check your settings before sending anything.
2. Generate an image of a mug.
3. Edit that image.
4. Draw a rough sketch with Pillow and turn it into a picture.
5. Compare a vague prompt with a specific one.
6. Show how much of your budget is left.

[mai_image_client.py](mai_image_client.py) is a small client you can read. It checks image sizes **before** sending: each side at least 768 pixels, and at most 1,048,576 pixels in total by default (the strictest documented limit, so it works everywhere). Some models allow more; the MAI Image 2.7 model card gives 4,194,304. You can pass larger `Limits` if your model allows it.

To run the offline tests (no Azure needed):

```bash
python -m unittest discover -s tests -v
```

## Use images responsibly

Image models can still produce harmful or unfair pictures even with Microsoft's safety filters. Learn names violence, sexual content, public figures and trademarks as risk areas.

- **Do not** generate or edit pictures of real people without their consent, or to imitate someone.
- **Do not** edit photos of children. Photorealistic edits of minors are blocked by default.
- **Do not** use sensitive personal data as prompts or input images.
- Generated people can reflect bias in the training data. Look at the whole set, not one picture.
- **Say it is AI-generated** when you share an image. We found no description of built-in provenance or watermark metadata in the article we read, so do not assume the file says so itself.

If a request is blocked by a filter, the code raises `MAIContentFilterError`. The real error format is not documented, so the code detects it by looking at the message. Treat that as a best guess.

## Further reading

- [Deploy and use MAI image models in Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Microsoft AI samples](https://github.com/microsoft-foundry/microsoft-ai-samples) (look for the `mai-image` folders)
- Related lessons: [GANs](../10-GANs/README.md) and [Multi-modal networks](../../X-Extras/X1-MultiModal/README.md)

## Assignment

Do the [assignment](assignment.md).
