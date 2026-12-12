# Detecção de cabeças usando o conjunto de dados Hollywood Heads

Trabalho prático do [Currículo AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Tarefa

Contar o número de pessoas em imagens de câmeras de vigilância é uma tarefa importante que nos permite estimar o número de visitantes em lojas, os horários de maior movimento em um restaurante etc. Para resolver essa tarefa, precisamos ser capazes de detectar cabeças humanas de diferentes ângulos. Para treinar um modelo de detecção de objetos para detectar cabeças humanas, podemos usar [Conjunto de dados Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## O conjunto de dados

[Conjunto de dados Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) contém 369.846 cabeças humanas anotadas em 224.740 quadros de filmes de Hollywood. Ele é fornecido no formato [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) em que, para cada imagem, também há um arquivo de descrição XML parecido com este:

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

Neste conjunto de dados, há apenas uma classe de objetos `head`, e para cada cabeça, você obtém as coordenadas da caixa delimitadora. Você pode analisar XML usando bibliotecas Python ou usar [esta biblioteca](https://pypi.org/project/pascal-voc/) para trabalhar diretamente com o formato PASCAL VOC.

## Treinamento de detecção de objetos 

Você pode treinar um modelo de detecção de objetos de uma das seguintes maneiras:

* Usando [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) e sua API Python para treinar o modelo programaticamente na nuvem. O Custom Vision não consegue usar mais do que algumas centenas de imagens para treinar o modelo, então talvez seja necessário limitar o conjunto de dados.
* Usando o exemplo do [tutorial do Keras](https://keras.io/examples/vision/retinanet/) para treinar um modelo RetinaNet.
* Usando o módulo integrado [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) do torchvision.
* Ajustando um detector pré-treinado do torchvision, conforme descrito no [tutorial de ajuste fino de detecção de objetos do TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Esta é a maneira mais rápida de obter um bom resultado com um subconjunto pequeno do conjunto de dados; o notebook [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) mostra como carregar e executar esse detector.

## Conclusão

A detecção de objetos é uma tarefa frequentemente necessária na indústria. Embora existam alguns serviços que podem ser usados para realizar a detecção de objetos (como [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), é importante entender como a detecção de objetos funciona e ser capaz de treinar seus próprios modelos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->