# Deteksi Kepala menggunakan Dataset Hollywood Heads

Tugas Lab dari [Kurikulum AI untuk Pemula](https://github.com/microsoft/ai-for-beginners).

## Tugas

Menghitung jumlah orang pada rekaman aliran kamera pengawas merupakan tugas penting yang memungkinkan kita memperkirakan jumlah pengunjung di toko, jam sibuk di restoran, dan sebagainya. Untuk menyelesaikan tugas ini, kita perlu dapat mendeteksi kepala manusia dari berbagai sudut. Untuk melatih model deteksi objek agar dapat mendeteksi kepala manusia, kita dapat menggunakan [Dataset Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/).

## Dataset

[Dataset Hollywood Heads](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) berisi 369.846 kepala manusia yang dianotasi dalam 224.740 bingkai film dari film-film Hollywood. Dataset ini disediakan dalam format [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , dengan sebuah berkas deskripsi XML untuk setiap gambar yang tampilannya seperti ini:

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

Dalam dataset ini, hanya ada satu kelas objek `head`, dan untuk setiap kepala, Anda mendapatkan koordinat kotak pembatas. Anda dapat mengurai XML menggunakan pustaka Python, atau menggunakan [pustaka ini](https://pypi.org/project/pascal-voc/) untuk menangani format PASCAL VOC secara langsung.

## Melatih Deteksi Objek 

Anda dapat melatih model deteksi objek dengan salah satu cara berikut:

* Menggunakan contoh dari [tutorial Keras](https://keras.io/examples/vision/retinanet/) untuk melatih model RetinaNet.
* Menggunakan model [RetinaNet torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* Menyempurnakan detektor pralatih dari torchvision, seperti yang dijelaskan dalam [tutorial Penyempurnaan Deteksi Objek TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Notebook [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) menunjukkan cara memuat dan menjalankan detektor pralatih.

Azure Custom Vision juga merupakan opsi cloud, tetapi Microsoft akan menghentikannya pada 25 September 2028. Lihat [panduan migrasi](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) jika Anda sudah menggunakannya. Pendekatan lokal di atas tidak memerlukan langganan cloud.

## Kesimpulan

Deteksi objek sering kali diperlukan di industri. Memahami cara kerjanya membantu Anda mengevaluasi dan melatih model untuk data Anda sendiri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->