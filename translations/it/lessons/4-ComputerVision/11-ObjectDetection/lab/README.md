# Rilevamento delle teste usando Hollywood Heads Dataset

Esercitazione di laboratorio dal [Programma AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Attività

Contare il numero di persone riprese dal flusso video di una telecamera di sorveglianza è un’attività importante, che ci permette di stimare il numero di visitatori nei negozi, gli orari di punta in un ristorante e così via. Per svolgere questa attività, dobbiamo essere in grado di rilevare le teste umane da diverse angolazioni. Per addestrare un modello di rilevamento degli oggetti a rilevare le teste umane, possiamo usare [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Il dataset

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) contiene 369.846 teste umane annotate in 224.740 fotogrammi di film hollywoodiani. È fornito nel formato [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) in cui per ogni immagine è presente anche un file di descrizione XML simile a questo:

```xml
<annotation>
	<folder>HollywoodHeads</folder>
	<filename>mov_021_149390.jpeg</filename>
	<source>
		<database>HollywoodHeads 2015 Database</database>
		<annotation>HollywoodHeads 2015</annotation>
		<image>WILLOW</image>
	</source>
	<size>
		<width>608</width>
		<height>320</height>
		<depth>3</depth>
	</size>
	<segmented>0</segmented>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>201</xmin>
			<ymin>1</ymin>
			<xmax>480</xmax>
			<ymax>263</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>3</xmin>
			<ymin>4</ymin>
			<xmax>241</xmax>
			<ymax>285</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
</annotation>
```

In questo dataset esiste una sola classe di oggetti `head`, e per ogni testa si ottengono le coordinate del riquadro di delimitazione. È possibile analizzare l’XML usando librerie Python oppure usare [questa libreria](https://pypi.org/project/pascal-voc/) per lavorare direttamente con il formato PASCAL VOC.

## Addestramento del rilevatore di oggetti 

È possibile addestrare un modello di rilevamento degli oggetti in uno dei seguenti modi:

* Usando l’esempio tratto dal [tutorial di Keras](https://keras.io/examples/vision/retinanet/) per addestrare un modello RetinaNet.
* Usando il modello RetinaNet di [torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* Ottimizzando un rilevatore preaddestrato di torchvision, come descritto nel [tutorial di TorchVision sull’ottimizzazione del rilevamento degli oggetti](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Il notebook [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) mostra come caricare ed eseguire un rilevatore preaddestrato.

Azure Custom Vision era un’altra opzione cloud, ma Microsoft la ritirerà il 25 settembre 2028. Consulta le [istruzioni per la migrazione](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) se la usi già. Gli approcci locali descritti sopra non richiedono un abbonamento cloud.

## Conclusione

Il rilevamento degli oggetti è spesso necessario nel settore industriale. Capire come funziona aiuta a valutare e addestrare modelli sui propri dati.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->