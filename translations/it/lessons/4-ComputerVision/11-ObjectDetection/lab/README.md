# Rilevamento delle teste con il dataset Hollywood Heads

Esercitazione di laboratorio del [Programma AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Attività

Contare il numero di persone riprese dal flusso video di una telecamera di sorveglianza è un’attività importante, che ci consente di stimare il numero di visitatori in un negozio, le ore di punta in un ristorante e così via. Per svolgere questa attività, dobbiamo essere in grado di rilevare le teste umane da diverse angolazioni. Per addestrare un modello di rilevamento degli oggetti a rilevare le teste umane, possiamo usare il [dataset Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## Il dataset

[Il dataset Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) contiene 369.846 teste umane annotate in 224.740 fotogrammi di film di Hollywood. È fornito nel formato [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , in cui per ogni immagine è presente anche un file di descrizione XML, simile a questo:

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

In questo dataset è presente una sola classe di oggetti `head`, e per ogni testa si ottengono le coordinate del riquadro di delimitazione. È possibile analizzare l’XML usando librerie Python oppure usare [questa libreria](https://pypi.org/project/pascal-voc/) per lavorare direttamente con il formato PASCAL VOC.

## Addestramento del rilevatore di oggetti 

È possibile addestrare un modello di rilevamento degli oggetti in uno dei seguenti modi:

* Usando [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) e la sua API Python per addestrare il modello nel cloud in modo programmatico. Custom Vision non può usare più di qualche centinaio di immagini per addestrare il modello, quindi potrebbe essere necessario limitare il dataset.
* Usando l’esempio del [tutorial di Keras](https://keras.io/examples/vision/retinanet/) per addestrare il modello RetinaNet.
* Usando il modulo integrato [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) in torchvision.
* Eseguendo il fine-tuning di un rilevatore preaddestrato di torchvision, come descritto nel [tutorial di fine-tuning per il rilevamento degli oggetti di TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Questo è il modo più rapido per ottenere un buon risultato su un sottoinsieme ridotto del dataset; il notebook [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) mostra come caricare ed eseguire un rilevatore di questo tipo.

## Conclusione

Il rilevamento degli oggetti è un’attività spesso richiesta nel settore industriale. Sebbene esistano alcuni servizi che possono essere usati per eseguire il rilevamento degli oggetti (come [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), è importante capire come funziona il rilevamento degli oggetti ed essere in grado di addestrare i propri modelli.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->