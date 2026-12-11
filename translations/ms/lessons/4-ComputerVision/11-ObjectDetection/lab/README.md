# Pengesanan Kepala menggunakan Set Data Hollywood Heads

Tugasan Makmal daripada [Kurikulum AI untuk Pemula](https://github.com/microsoft/ai-for-beginners).

## Tugas

Mengira bilangan orang dalam strim kamera pengawasan video ialah tugas penting yang membolehkan kita menganggarkan bilangan pengunjung di kedai, waktu sibuk di restoran dan sebagainya. Untuk menyelesaikan tugas ini, kita perlu dapat mengesan kepala manusia dari pelbagai sudut. Untuk melatih model pengesanan objek bagi mengesan kepala manusia, kita boleh menggunakan [Set Data Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## Set Data

[Set Data Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) mengandungi 369,846 kepala manusia yang dianotasi dalam 224,740 bingkai filem Hollywood. Set data ini disediakan dalam format [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , dengan setiap imej turut disertakan fail penerangan XML yang kelihatan seperti ini:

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

Dalam set data ini, hanya terdapat satu kelas objek `head`, dan bagi setiap kepala, anda mendapat koordinat kotak pembatas. Anda boleh menghurai XML menggunakan pustaka Python, atau menggunakan [pustaka ini](https://pypi.org/project/pascal-voc/) untuk mengendalikan format PASCAL VOC secara langsung.

## Melatih Pengesanan Objek 

Anda boleh melatih model pengesanan objek menggunakan salah satu cara berikut:

* Menggunakan [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) dan API Python-nya untuk melatih model secara terprogram dalam awan. Custom Vision tidak dapat menggunakan lebih daripada beberapa ratus imej untuk melatih model, jadi anda mungkin perlu mengehadkan set data.
* Menggunakan contoh daripada [tutorial Keras](https://keras.io/examples/vision/retinanet/) untuk melatih model RetinaNet.
* Menggunakan [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) modul terbina dalam torchvision.
* Memperhalus pengesan pralatih daripada torchvision, seperti yang diterangkan dalam [tutorial Penalaan Halus Pengesanan Objek TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Ini cara terpantas untuk mendapatkan hasil yang baik pada subset kecil set data; buku nota [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) menunjukkan cara memuatkan dan menjalankan pengesan sedemikian.

## Rumusan

Pengesanan objek ialah tugas yang kerap diperlukan dalam industri. Walaupun terdapat beberapa perkhidmatan yang boleh digunakan untuk melakukan pengesanan objek (seperti [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), penting untuk memahami cara pengesanan objek berfungsi dan dapat melatih model anda sendiri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->