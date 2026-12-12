# Phát hiện đầu người bằng Bộ dữ liệu Hollywood Heads

Bài tập thực hành từ [Chương trình học AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Nhiệm vụ

Đếm số người trong luồng video từ camera giám sát là một nhiệm vụ quan trọng, giúp chúng ta ước tính số lượng khách ghé thăm cửa hàng, giờ cao điểm ở nhà hàng, v.v. Để giải quyết nhiệm vụ này, chúng ta cần có khả năng phát hiện đầu người từ nhiều góc độ khác nhau. Để huấn luyện mô hình phát hiện đối tượng nhận diện đầu người, chúng ta có thể sử dụng [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Bộ dữ liệu

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) chứa 369.846 đầu người được gán nhãn trong 224.740 khung hình phim Hollywood. Bộ dữ liệu được cung cấp ở định dạng [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , trong đó mỗi ảnh cũng có một tệp mô tả XML trông như sau:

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

Trong bộ dữ liệu này, chỉ có một lớp đối tượng `head`, và với mỗi đầu người, bạn nhận được tọa độ của hộp giới hạn. Bạn có thể phân tích cú pháp XML bằng các thư viện Python hoặc sử dụng [thư viện này](https://pypi.org/project/pascal-voc/) để làm việc trực tiếp với định dạng PASCAL VOC.

## Huấn luyện mô hình phát hiện đối tượng 

Bạn có thể huấn luyện mô hình phát hiện đối tượng bằng một trong các cách sau:

* Sử dụng [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) và API Python của dịch vụ này để huấn luyện mô hình trên đám mây theo cách lập trình. Custom Vision chỉ có thể sử dụng vài trăm ảnh để huấn luyện mô hình, vì vậy bạn có thể cần giới hạn bộ dữ liệu.
* Sử dụng ví dụ trong [hướng dẫn Keras](https://keras.io/examples/vision/retinanet/) để huấn luyện mô hình RetinaNet.
* Sử dụng [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) mô-đun tích hợp sẵn trong torchvision.
* Tinh chỉnh một bộ phát hiện đã được huấn luyện trước từ torchvision, như mô tả trong [hướng dẫn Tinh chỉnh phát hiện đối tượng của TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Đây là cách nhanh nhất để có kết quả tốt trên một tập con nhỏ của bộ dữ liệu; sổ tay [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) cho biết cách tải và chạy bộ phát hiện như vậy.

## Điểm chính

Phát hiện đối tượng là một nhiệm vụ thường xuyên cần đến trong ngành công nghiệp. Mặc dù có một số dịch vụ có thể được sử dụng để thực hiện phát hiện đối tượng (chẳng hạn như [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), điều quan trọng là phải hiểu cách thức hoạt động của phát hiện đối tượng và có khả năng tự huấn luyện các mô hình của mình.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->