# Classificazione dei volti degli animali domestici

Compito di laboratorio dal [Programma AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Attività

Immagina di dover sviluppare un'applicazione per un asilo per animali domestici che cataloghi tutti gli animali. Una delle funzionalità più interessanti di un'applicazione del genere sarebbe identificare automaticamente la razza a partire da una fotografia. È possibile farlo efficacemente usando le reti neurali.

Devi addestrare una rete neurale convoluzionale per classificare diverse razze di cani e gatti usando il dataset **Pet Faces** .

## Il dataset

Useremo il [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), che contiene immagini di 37 razze diverse di cani e gatti.

![Il dataset con cui lavoreremo](../../../../../../translated_images/it/data.50b2a9d5484bdbf0.webp)

Per scaricare il dataset, usa questo frammento di codice:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Nota:** Le immagini dell'Oxford-IIIT Pet Dataset sono organizzate in base al nome del file (ad es., `Abyssinian_1.jpg`, `Bengal_2.jpg`). Il notebook include codice per organizzare queste immagini in sottodirectory specifiche per razza, così da semplificarne la classificazione.

## Avvio del notebook

Inizia il laboratorio aprendo [PetFaces.ipynb](PetFaces.ipynb)

## Conclusioni

Hai risolto da zero un problema relativamente complesso di classificazione delle immagini! C'erano parecchie classi e sei comunque riuscito a ottenere un'accuratezza ragionevole! Ha senso anche misurare l'accuratezza top-k, perché è facile confondere alcune classi che non sono chiaramente distinguibili nemmeno per gli esseri umani.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->