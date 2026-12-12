# Deteção de cabeças com o conjunto de dados Hollywood Heads

Trabalho prático do [Currículo AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Tarefa

Contar o número de pessoas nas imagens de vídeo de uma câmara de vigilância é uma tarefa importante, que nos permitirá estimar o número de visitantes numa loja, as horas de maior movimento num restaurante, etc. Para resolver esta tarefa, precisamos de conseguir detetar cabeças humanas de diferentes ângulos. Para treinar um modelo de deteção de objetos capaz de detetar cabeças humanas, podemos utilizar o [conjunto de dados Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## O conjunto de dados

[O conjunto de dados Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) contém 369 846 cabeças humanas anotadas em 224 740 fotogramas de filmes de Hollywood. É fornecido no formato [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , em que, para cada imagem, existe também um ficheiro de descrição XML semelhante a este:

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

Neste conjunto de dados, existe apenas uma classe de objetos `head`, e, para cada cabeça, obtém-se as coordenadas da caixa delimitadora. Pode analisar XML com bibliotecas Python ou utilizar [esta biblioteca](https://pypi.org/project/pascal-voc/) para trabalhar diretamente com o formato PASCAL VOC.

## Treinar a deteção de objetos 

Pode treinar um modelo de deteção de objetos de uma das seguintes formas:

* Utilizando [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) e a sua API Python para treinar o modelo programaticamente na cloud. O Custom Vision não conseguirá utilizar mais do que algumas centenas de imagens para treinar o modelo, pelo que poderá ter de limitar o conjunto de dados.
* Utilizando o exemplo do [tutorial do Keras](https://keras.io/examples/vision/retinanet/) para treinar um modelo RetinaNet.
* Utilizando o módulo incorporado [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) do torchvision.
* Ajustando um detetor pré-treinado do torchvision, conforme descrito no [tutorial de ajuste fino da deteção de objetos do TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Esta é a forma mais rápida de obter um bom resultado num subconjunto pequeno do conjunto de dados; o bloco de notas [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) mostra como carregar e executar esse detetor.

## Conclusão

A deteção de objetos é uma tarefa frequentemente necessária na indústria. Embora existam alguns serviços que podem ser utilizados para efetuar a deteção de objetos (como o [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), é importante compreender como funciona a deteção de objetos e conseguir treinar os seus próprios modelos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->