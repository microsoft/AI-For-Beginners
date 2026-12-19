# Classify Oxford Pets wit Transfer Learning

Lab Assignment from [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Task

Imagine say you need develop app for pet nursery to list all di pets. One big feature wey app like dis fit get na to automatically find di breed from photo. For dis assignment, we go use transfer learning to classify real-life pet pictures from [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) pets dataset.

## Di Dataset

We go use di original [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) pets dataset, wey get 37 different breeds of dogs and cats.

To download di dataset, use dis code snippet:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Notebook to Start

Start di lab by opening [OxfordPets.ipynb](OxfordPets.ipynb)

## Wetin You Go Learn

Transfer learning and pre-trained networks dey help us solve real-world image classification problems fairly easily. But pre-trained networks dey work well on similar kinds of images, and if we start to classify very different images (for example, medical images), e likely say we go get much worse results.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->