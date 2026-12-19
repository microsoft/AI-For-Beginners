# Phát hiện đầu người bằng bộ dữ liệu Hollywood Heads

Bài tập thực hành từ [Giáo trình AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Nhiệm vụ

Đếm số người trong luồng video từ camera giám sát là một nhiệm vụ quan trọng, giúp chúng ta ước tính số khách ghé thăm cửa hàng, giờ cao điểm tại nhà hàng, v.v. Để giải quyết nhiệm vụ này, chúng ta cần có khả năng phát hiện đầu người từ nhiều góc độ khác nhau. Để huấn luyện mô hình phát hiện đối tượng nhận diện đầu người, chúng ta có thể sử dụng [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Bộ dữ liệu

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) gồm 369.846 đầu người được gán nhãn trong 224.740 khung hình phim Hollywood. Bộ dữ liệu được cung cấp ở định dạng [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , trong đó mỗi hình ảnh cũng có một tệp mô tả XML trông như sau:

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

Trong bộ dữ liệu này, chỉ có một lớp đối tượng `head`, và với mỗi đầu người, bạn nhận được tọa độ của hộp giới hạn. Bạn có thể phân tích cú pháp XML bằng các thư viện Python hoặc dùng [thư viện này](https://pypi.org/project/pascal-voc/) để xử lý trực tiếp định dạng PASCAL VOC.

## Huấn luyện mô hình phát hiện đối tượng 

Bạn có thể huấn luyện mô hình phát hiện đối tượng theo một trong các cách sau:

* Sử dụng ví dụ trong [hướng dẫn Keras](https://keras.io/examples/vision/retinanet/) để huấn luyện mô hình RetinaNet.
* Sử dụng mô hình [RetinaNet của torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* Tinh chỉnh một mô hình phát hiện được huấn luyện trước từ torchvision, như mô tả trong [hướng dẫn Tinh chỉnh mô hình phát hiện đối tượng của TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Sổ tay [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) cho thấy cách tải và chạy một mô hình phát hiện được huấn luyện trước.

Azure Custom Vision từng là một lựa chọn đám mây khác, nhưng Microsoft sẽ ngừng cung cấp dịch vụ này vào ngày 25 tháng 9 năm 2028. Xem [hướng dẫn di chuyển](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) nếu bạn đang sử dụng dịch vụ này. Các phương pháp cục bộ ở trên không yêu cầu đăng ký dịch vụ đám mây.

## Điều cần ghi nhớ

Phát hiện đối tượng là một nhu cầu phổ biến trong ngành công nghiệp. Hiểu cách hoạt động của phương pháp này giúp bạn đánh giá và huấn luyện mô hình cho dữ liệu của riêng mình.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->