# Mạng nơ-ron tích chập

Như đã thấy trước đây, mạng nơ-ron xử lý hình ảnh khá tốt, và ngay cả perceptron một lớp cũng có thể nhận dạng chữ số viết tay từ bộ dữ liệu MNIST với độ chính xác khá cao. Tuy nhiên, bộ dữ liệu MNIST rất đặc biệt: tất cả chữ số đều nằm ở giữa hình ảnh, khiến nhiệm vụ trở nên đơn giản hơn.

## [Câu đố trước bài giảng](https://ff-quizzes.netlify.app/en/ai/quiz/13)

Trong thực tế, chúng ta muốn có thể nhận dạng các đối tượng trong ảnh bất kể vị trí chính xác của chúng. Thị giác máy tính khác với bài toán phân loại thông thường, bởi khi cố gắng tìm một đối tượng nhất định trong ảnh, chúng ta quét ảnh để tìm kiếm một số **mẫu** cụ thể và sự kết hợp của chúng. Ví dụ, khi tìm một con mèo, trước tiên chúng ta có thể tìm các đường ngang tạo thành ria mép, rồi một tổ hợp ria mép nhất định có thể cho biết đó thực sự là ảnh một con mèo. Vị trí tương đối và sự hiện diện của một số mẫu nhất định rất quan trọng, chứ không phải vị trí chính xác của chúng trong ảnh.

Để trích xuất các mẫu, chúng ta sẽ sử dụng khái niệm **bộ lọc tích chập**. Như bạn đã biết, hình ảnh được biểu diễn bằng một ma trận 2D hoặc tensor 3D có chiều sâu màu. Áp dụng bộ lọc nghĩa là chúng ta lấy một **ma trận kernel bộ lọc** tương đối nhỏ, rồi tính trung bình có trọng số với các điểm lân cận cho từng pixel trong ảnh gốc. Có thể hình dung bộ lọc như một cửa sổ nhỏ trượt qua toàn bộ ảnh và tính trung bình tất cả pixel theo các trọng số trong ma trận kernel bộ lọc.

![Bộ lọc cạnh dọc](../../../../../translated_images/vi/filter-vert.b7148390ca0bc356.webp) | ![Bộ lọc cạnh ngang](../../../../../translated_images/vi/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Ảnh của Dmitry Soshnikov

Ví dụ, nếu áp dụng các bộ lọc cạnh dọc và cạnh ngang 3x3 cho các chữ số MNIST, chúng ta có thể làm nổi bật (ví dụ: các giá trị cao) ở những nơi có cạnh dọc và cạnh ngang trong ảnh gốc. Vì vậy, hai bộ lọc này có thể được dùng để “tìm” các cạnh. Tương tự, chúng ta có thể thiết kế các bộ lọc khác nhau để tìm những mẫu cấp thấp khác:

<img src="../../../../../translated_images/vi/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Hình ảnh từ [Ngân hàng bộ lọc Leung-Malik](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Tuy nhiên, dù có thể tự thiết kế bộ lọc để trích xuất một số mẫu, chúng ta cũng có thể thiết kế mạng theo cách để mạng tự động học các mẫu. Đây là một trong những ý tưởng chính đằng sau CNN.

## Các ý tưởng chính đằng sau CNN

Cách CNN hoạt động dựa trên những ý tưởng quan trọng sau:

* Bộ lọc tích chập có thể trích xuất các mẫu
* Chúng ta có thể thiết kế mạng theo cách để các bộ lọc được huấn luyện tự động
* Chúng ta có thể dùng cùng cách tiếp cận để tìm mẫu trong các đặc trưng cấp cao, không chỉ trong ảnh gốc. Vì vậy, quá trình trích xuất đặc trưng của CNN hoạt động theo một hệ phân cấp đặc trưng, bắt đầu từ các tổ hợp pixel cấp thấp và tiến tới những tổ hợp bộ phận của ảnh ở cấp cao hơn.

![Trích xuất đặc trưng theo hệ phân cấp](../../../../../translated_images/vi/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Hình ảnh từ [một bài báo của Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), dựa trên [nghiên cứu của họ](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Bài tập: Mạng nơ-ron tích chập

Hãy tiếp tục tìm hiểu cách mạng nơ-ron tích chập hoạt động và cách tạo ra các bộ lọc có thể huấn luyện bằng cách thực hành với các notebook tương ứng:

* [Mạng nơ-ron tích chập - PyTorch](ConvNetsPyTorch.ipynb)
* [Mạng nơ-ron tích chập - TensorFlow](ConvNetsTF.ipynb)

## Kiến trúc hình chóp

Phần lớn CNN dùng để xử lý ảnh tuân theo kiến trúc gọi là hình chóp. Lớp tích chập đầu tiên áp dụng lên ảnh gốc thường có số lượng bộ lọc tương đối thấp (8-16), tương ứng với các tổ hợp pixel khác nhau, chẳng hạn như các nét ngang/và dọc. Ở cấp tiếp theo, chúng ta giảm kích thước không gian của mạng và tăng số lượng bộ lọc, tương ứng với nhiều tổ hợp đặc trưng đơn giản hơn. Qua mỗi lớp, khi tiến gần đến bộ phân loại cuối cùng, kích thước không gian của ảnh giảm xuống còn số lượng bộ lọc tăng lên.

Ví dụ, hãy xem kiến trúc của VGG-16, một mạng đạt độ chính xác 92.7% trong phân loại top-5 của ImageNet vào năm 2014:

![Các lớp ImageNet](../../../../../translated_images/vi/vgg-16-arch1.d901a5583b3a51ba.webp)

![Hình chóp ImageNet](../../../../../translated_images/vi/vgg-16-arch.64ff2137f50dd49f.webp)

> Hình ảnh từ [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Các kiến trúc CNN nổi tiếng nhất

[Tiếp tục tìm hiểu về những kiến trúc CNN nổi tiếng nhất](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->