# Detecção de cabeças usando o conjunto de dados Hollywood Heads

Trabalho prático de laboratório do [Currículo AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Tarefa

Contar o número de pessoas em imagens de câmeras de vigilância por vídeo é uma tarefa importante que nos permite estimar o número de visitantes em uma loja, os horários de maior movimento em um restaurante etc. Para resolver essa tarefa, precisamos ser capazes de detectar cabeças humanas de diferentes ângulos. Para treinar um modelo de detecção de objetos para detectar cabeças humanas, podemos usar [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## O conjunto de dados

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) contém 369.846 cabeças humanas anotadas em 224.740 quadros de filmes de Hollywood. Ele é fornecido no formato [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , no qual cada imagem também tem um arquivo de descrição XML com esta aparência:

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

* Usando o exemplo do [tutorial do Keras](https://keras.io/examples/vision/retinanet/) para treinar o modelo RetinaNet.
* Usando o modelo [RetinaNet do torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* Ajustando um detector pré-treinado do torchvision, conforme descrito no [tutorial de ajuste fino de detecção de objetos do TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). O [notebook ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) mostra como carregar e executar um detector pré-treinado.

O Azure Custom Vision era outra opção na nuvem, mas a Microsoft vai desativá-lo em 25 de setembro de 2028. Consulte as [orientações de migração](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) se você já o usa. As abordagens locais acima não exigem uma assinatura de nuvem.

## Conclusão

A detecção de objetos é frequentemente necessária na indústria. Entender como ela funciona ajuda você a avaliar e treinar modelos para seus próprios dados.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->