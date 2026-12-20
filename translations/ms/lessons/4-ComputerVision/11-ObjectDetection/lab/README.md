# Pengesanan Kepala menggunakan Set Data Hollywood Heads

Tugasan Makmal daripada [Kurikulum AI untuk Pemula](https://github.com/microsoft/ai-for-beginners).

## Tugasan

Mengira bilangan orang dalam strim kamera pengawasan video ialah tugas penting yang membolehkan kita menganggarkan bilangan pengunjung di kedai, waktu sibuk di restoran dan sebagainya. Untuk menyelesaikan tugas ini, kita perlu dapat mengesan kepala manusia dari pelbagai sudut. Untuk melatih model pengesanan objek bagi mengesan kepala manusia, kita boleh menggunakan [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Set Data

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) mengandungi 369,846 kepala manusia yang dianotasi dalam 224,740 bingkai filem Hollywood. Set data ini disediakan dalam format [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , yang setiap imej turut mempunyai fail penerangan XML seperti berikut:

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

Dalam set data ini, hanya terdapat satu kelas objek `head`, dan bagi setiap kepala, anda mendapat koordinat kotak pembatas. Anda boleh menghuraikan XML menggunakan pustaka Python atau menggunakan [pustaka ini](https://pypi.org/project/pascal-voc/) untuk mengendalikan format PASCAL VOC secara terus.

## Melatih Pengesanan Objek 

Anda boleh melatih model pengesanan objek menggunakan salah satu cara berikut:

* Menggunakan contoh daripada [tutorial Keras](https://keras.io/examples/vision/retinanet/) untuk melatih model RetinaNet.
* Menggunakan model [torchvision RetinaNet](https://pytorch.org/vision/stable/models/retinanet.html).
* Penalaan halus pengesan pralatih daripada torchvision, seperti yang diterangkan dalam [tutorial Penalaan Halus Pengesanan Objek TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Buku nota [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) menunjukkan cara memuatkan dan menjalankan pengesan pralatih.

Azure Custom Vision ialah satu lagi pilihan awan, tetapi Microsoft akan menamatkannya pada 25 September 2028. Lihat [panduan migrasi](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) jika anda sudah menggunakannya. Pendekatan setempat di atas tidak memerlukan langganan awan.

## Kesimpulan

Pengesanan objek sering diperlukan dalam industri. Memahami cara ia berfungsi membantu anda menilai dan melatih model untuk data anda sendiri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->