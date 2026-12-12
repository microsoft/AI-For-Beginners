# Deteksi Kepala menggunakan Dataset Hollywood Heads

Tugas Laboratorium dari [Kurikulum AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Tugas

Menghitung jumlah orang pada aliran video dari kamera pengawas merupakan tugas penting yang memungkinkan kita memperkirakan jumlah pengunjung di toko, jam sibuk di restoran, dan sebagainya. Untuk menyelesaikan tugas ini, kita perlu dapat mendeteksi kepala manusia dari berbagai sudut. Untuk melatih model deteksi objek agar dapat mendeteksi kepala manusia, kita dapat menggunakan [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Dataset

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) berisi 369.846 kepala manusia yang dianotasi dalam 224.740 bingkai film Hollywood. Dataset ini disediakan dalam format [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , dengan setiap gambar disertai file deskripsi XML yang tampilannya seperti ini:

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

Anda dapat melatih model deteksi objek menggunakan salah satu cara berikut:

* Menggunakan [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) beserta API Python-nya untuk melatih model secara terprogram di cloud. Custom Vision tidak dapat menggunakan lebih dari beberapa ratus gambar untuk melatih model, jadi Anda mungkin perlu membatasi dataset.
* Menggunakan contoh dari [tutorial Keras](https://keras.io/examples/vision/retinanet/) untuk melatih model RetinaNet.
* Menggunakan [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) modul bawaan di torchvision.
* Melakukan fine-tuning pada detektor pralatih dari torchvision, seperti yang dijelaskan dalam [tutorial Fine-tuning Deteksi Objek TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Ini adalah cara tercepat untuk memperoleh hasil yang baik pada sebagian kecil dataset; notebook [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) menunjukkan cara memuat dan menjalankan detektor tersebut.

## Kesimpulan

Deteksi objek adalah tugas yang sering dibutuhkan di industri. Meskipun ada beberapa layanan yang dapat digunakan untuk melakukan deteksi objek (seperti [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), penting untuk memahami cara kerja deteksi objek dan mampu melatih model Anda sendiri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->