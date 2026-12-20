# Segmentazione del corpo umano

Esercitazione di laboratorio dal [Curriculum AI per principianti](https://github.com/microsoft/ai-for-beginners).

## Attività

Nella produzione video, per esempio nei bollettini meteorologici, spesso è necessario ritagliare l’immagine di una persona ripresa dalla telecamera e sovrapporla ad altre riprese. Di solito si usano tecniche di **chroma key** , in cui una persona viene ripresa davanti a uno sfondo di colore uniforme, che viene poi rimosso. In questo laboratorio, addestreremo un modello di rete neurale per ritagliare la silhouette umana.

## Il dataset

Useremo il [Dataset MADS di segmentazione del corpo intero](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) disponibile su Kaggle. Scarica manualmente il dataset da Kaggle.

## Notebook iniziale

Inizia il laboratorio aprendo [BodySegmentation.ipynb](BodySegmentation.ipynb)

## Conclusioni

La segmentazione del corpo è solo una delle attività comuni che possiamo svolgere con immagini di persone. Tra le altre attività importanti **il rilevamento dello scheletro** e **il rilevamento della posa**. Consulta la libreria [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) per vedere come implementare queste attività.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->