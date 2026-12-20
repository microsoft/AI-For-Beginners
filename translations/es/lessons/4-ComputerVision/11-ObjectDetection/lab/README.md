# Detección de cabezas con el conjunto de datos Hollywood Heads

Práctica de laboratorio de [Plan de estudios de IA para principiantes](https://github.com/microsoft/ai-for-beginners).

## Tarea

Contar el número de personas en la transmisión de video de una cámara de vigilancia es una tarea importante que nos permitirá estimar el número de visitantes de una tienda, las horas de mayor afluencia en un restaurante, etc. Para resolver esta tarea, debemos poder detectar cabezas humanas desde distintos ángulos. Para entrenar un modelo de detección de objetos que detecte cabezas humanas, podemos usar [el conjunto de datos Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## El conjunto de datos

[El conjunto de datos Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) contiene 369 846 cabezas humanas anotadas en 224 740 fotogramas de películas de Hollywood. Se proporciona en formato [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , donde para cada imagen también hay un archivo de descripción XML como este:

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

En este conjunto de datos, solo hay una clase de objetos `head`, y para cada cabeza se obtienen las coordenadas del cuadro delimitador. Puedes analizar XML con bibliotecas de Python, o usar [esta biblioteca](https://pypi.org/project/pascal-voc/) para trabajar directamente con el formato PASCAL VOC.

## Entrenamiento de detección de objetos 

Puedes entrenar un modelo de detección de objetos de una de las siguientes maneras:

* Usar el ejemplo del [tutorial de Keras](https://keras.io/examples/vision/retinanet/) para entrenar un modelo RetinaNet.
* Usar el modelo [RetinaNet de torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* Ajustar un detector preentrenado de torchvision, como se describe en el [tutorial de ajuste fino de detección de objetos de TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). El cuaderno [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) muestra cómo cargar y ejecutar un detector preentrenado.

Azure Custom Vision era otra opción en la nube, pero Microsoft la retirará el 25 de septiembre de 2028. Consulta las [instrucciones para la migración](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) si ya la usas. Los métodos locales anteriores no requieren una suscripción a la nube.

## Conclusión

La detección de objetos suele ser necesaria en la industria. Comprender cómo funciona te ayuda a evaluar y entrenar modelos con tus propios datos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->