# Các kiến trúc CNN nổi tiếng

### VGG-16

VGG-16 là một mạng đạt độ chính xác 92,7% trong phân loại top-5 trên ImageNet vào năm 2014. Mạng có cấu trúc lớp như sau:

![Các lớp trên ImageNet](../../../../../translated_images/vi/vgg-16-arch1.d901a5583b3a51ba.webp)

Như bạn có thể thấy, VGG tuân theo kiến trúc kim tự tháp truyền thống, gồm một chuỗi các lớp tích chập và gộp.

![Kim tự tháp ImageNet](../../../../../translated_images/vi/vgg-16-arch.64ff2137f50dd49f.webp)

> Hình ảnh từ [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet là một họ mô hình do Microsoft Research đề xuất vào năm 2015. Ý tưởng chính của ResNet là sử dụng **các khối dư**:

<img src="../../../../../translated_images/vi/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Hình ảnh từ [bài báo này](https://arxiv.org/pdf/1512.03385.pdf)

Lý do sử dụng đường truyền tắt đồng nhất là để lớp của chúng ta dự đoán **độ chênh lệch** giữa kết quả của lớp trước đó và đầu ra của khối dư — vì vậy mới có tên gọi *dư*. Các khối này dễ huấn luyện hơn nhiều, và ta có thể xây dựng các mạng rất sâu bằng cách xếp chồng nhiều khối như vậy (các biến thể phổ biến nhất là ResNet-50, ResNet-101 và ResNet-152, trong đó con số biểu thị số lớp).

Bạn cũng có thể xem mạng này như một mạng có khả năng điều chỉnh độ phức tạp cho phù hợp với tập dữ liệu. Ban đầu, khi mới bắt đầu huấn luyện mạng, các giá trị trọng số nhỏ và phần lớn tín hiệu đi qua các lớp đồng nhất truyền thẳng. Khi quá trình huấn luyện tiến triển và trọng số lớn dần, tầm quan trọng của các tham số mạng tăng lên, và mạng điều chỉnh để đáp ứng mức độ biểu đạt cần thiết nhằm phân loại chính xác các ảnh huấn luyện.

### Google Inception

Kiến trúc Google Inception tiến thêm một bước với ý tưởng này, xây dựng mỗi lớp mạng như một tổ hợp gồm nhiều nhánh khác nhau:

<img src="../../../../../translated_images/vi/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Hình ảnh từ [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Ở đây, chúng ta cần nhấn mạnh vai trò của các phép tích chập 1x1, vì thoạt nhìn chúng có vẻ không hợp lý. Tại sao lại cần quét ảnh bằng bộ lọc 1x1? Tuy nhiên, bạn cần nhớ rằng các bộ lọc tích chập cũng hoạt động trên nhiều kênh chiều sâu (ban đầu là các màu RGB, còn ở các lớp tiếp theo là các kênh ứng với các bộ lọc khác nhau), và phép tích chập 1x1 được dùng để trộn các kênh đầu vào này với nhau bằng các trọng số có thể huấn luyện khác nhau. Nó cũng có thể được xem là thao tác giảm mẫu (gộp) theo chiều kênh.

Đây là [một bài đăng blog hữu ích](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) về chủ đề này, và [bài báo gốc](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet là một họ mô hình có kích thước nhỏ gọn, phù hợp với các thiết bị di động. Hãy dùng chúng nếu tài nguyên của bạn hạn chế và bạn có thể chấp nhận giảm một chút độ chính xác. Ý tưởng chính của các mô hình này được gọi là **tích chập tách biệt theo chiều sâu**, cho phép biểu diễn các bộ lọc tích chập bằng sự kết hợp giữa các phép tích chập không gian và phép tích chập 1x1 trên các kênh chiều sâu. Điều này giúp giảm đáng kể số lượng tham số, khiến mạng có kích thước nhỏ hơn và cũng dễ huấn luyện hơn với ít dữ liệu hơn.

Đây là [một bài đăng blog hữu ích về MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Kết luận

Trong bài học này, bạn đã tìm hiểu khái niệm chính đằng sau các mạng nơ-ron thị giác máy tính — mạng tích chập. Các kiến trúc thực tế hỗ trợ phân loại ảnh, phát hiện đối tượng và thậm chí cả các mạng tạo ảnh đều dựa trên CNN, chỉ khác ở chỗ có nhiều lớp hơn và một số thủ thuật huấn luyện bổ sung.

## 🚀 Thử thách

Trong các sổ tay đi kèm, ở cuối có ghi chú về cách đạt độ chính xác cao hơn. Hãy thử nghiệm để xem bạn có thể đạt độ chính xác cao hơn hay không.

## [Bài kiểm tra sau bài giảng](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Ôn tập và tự học

CNN thường được sử dụng nhất cho các tác vụ Thị giác máy tính, nhưng nhìn chung chúng rất phù hợp để trích xuất các mẫu có kích thước cố định. Ví dụ, nếu xử lý âm thanh, ta cũng có thể muốn dùng CNN để tìm một số mẫu cụ thể trong tín hiệu âm thanh — khi đó các bộ lọc sẽ là một chiều (và CNN này được gọi là 1D-CNN). Ngoài ra, đôi khi người ta dùng 3D-CNN để trích xuất đặc trưng trong không gian đa chiều, chẳng hạn như các sự kiện nhất định xảy ra trong video — CNN có thể nắm bắt một số mẫu đặc trưng thay đổi theo thời gian. Hãy ôn tập và tự tìm hiểu thêm về những tác vụ khác có thể thực hiện bằng CNN.

## [Bài tập](lab/README.md)

Trong bài thực hành này, bạn cần phân loại các giống mèo và chó khác nhau. Những hình ảnh này phức tạp hơn và có kích thước lớn hơn tập dữ liệu MNIST, đồng thời có hơn 10 lớp.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->