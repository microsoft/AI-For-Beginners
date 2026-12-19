# Classify Pet Faces

Lab assignment from [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Task

Imagine say you need develop application for pet nursery wey go catalog all pets. One fine feature wey such application fit get na to automatically discover the breed from photograph. Neural networks fit do this well.

You need train convolutional neural network to classify different breeds of cats and dogs using **Pet Faces** dataset.

## The Dataset

We go use the [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), wey get images of 37 different breeds of dogs and cats.

![Dataset wey we go work with](../../../../../../translated_images/pcm/data.50b2a9d5484bdbf0.webp)

To download the dataset, use this code snippet:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Note:** The Oxford-IIIT Pet Dataset images dey arranged by filename (for example, `Abyssinian_1.jpg`, `Bengal_2.jpg`). The notebook get code to arrange these images into subdirectories for each breed, so classification go easier.

## Starting Notebook

Start the lab by opening [PetFaces.ipynb](PetFaces.ipynb)

## Wetin You Learn

You don solve fairly complex problem of classifying images from scratch! Classes plenty well well, but you still fit get accuracy wey make sense! E still make sense to measure top-k accuracy, because e easy to confuse some classes wey no clearly different, even to human beings.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->