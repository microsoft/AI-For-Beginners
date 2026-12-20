# Classificazione degli animali domestici di Oxford usando l'apprendimento per trasferimento

Esercitazione di laboratorio dal programma [AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Attività

Immagina di dover sviluppare un'applicazione per un asilo per animali che cataloghi tutti gli animali domestici. Una delle funzionalità più utili di un'applicazione del genere sarebbe il riconoscimento automatico della razza a partire da una fotografia. In questa attività useremo l'apprendimento per trasferimento per classificare immagini di animali domestici reali tratte dal [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) dataset di animali domestici.

## Il dataset

Utilizzeremo il dataset originale [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) di animali domestici, che contiene 37 razze diverse di cani e gatti.

Per scaricare il dataset, usa questo frammento di codice:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Avvio del notebook

Inizia il laboratorio aprendo [OxfordPets.ipynb](OxfordPets.ipynb)

## Conclusioni

L'apprendimento per trasferimento e le reti preaddestrate ci consentono di risolvere con relativa facilità problemi reali di classificazione delle immagini. Tuttavia, le reti preaddestrate funzionano bene con immagini di tipo simile e, se iniziamo a classificare immagini molto diverse (ad es. immagini mediche), è probabile che otteniamo risultati molto peggiori.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->