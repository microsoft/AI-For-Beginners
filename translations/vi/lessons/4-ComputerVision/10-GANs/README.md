# Mạng đối sinh tạo sinh

Trong phần trước, chúng ta đã tìm hiểu về **các mô hình tạo sinh**: là những mô hình có thể tạo ra hình ảnh mới tương tự như hình ảnh trong tập dữ liệu huấn luyện. VAE là một ví dụ điển hình về mô hình tạo sinh.

## [Câu đố trước bài học](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Tuy nhiên, nếu thử tạo ra thứ gì đó thực sự có ý nghĩa, chẳng hạn như một bức tranh có độ phân giải hợp lý, bằng VAE, chúng ta sẽ thấy quá trình huấn luyện không hội tụ tốt. Với trường hợp sử dụng này, chúng ta nên tìm hiểu một kiến trúc khác được thiết kế riêng cho các mô hình tạo sinh — **Mạng đối sinh tạo sinh**, hay GAN.

Ý tưởng chính của GAN là huấn luyện hai mạng nơ-ron đối kháng với nhau:

<img src="../../../../../translated_images/vi/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Ảnh của [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Một chút thuật ngữ:
> * **Bộ sinh** là một mạng nhận vào một vectơ ngẫu nhiên và tạo ra hình ảnh
> * **Bộ phân biệt** là một mạng nhận vào hình ảnh và cần xác định xem đó có phải là hình ảnh thật hay không (từ tập dữ liệu huấn luyện), hay được tạo ra bởi bộ sinh. Về bản chất, đây là một bộ phân loại hình ảnh.

### Bộ phân biệt

Kiến trúc của bộ phân biệt không khác gì một mạng phân loại hình ảnh thông thường. Trong trường hợp đơn giản nhất, nó có thể là một bộ phân loại kết nối đầy đủ, nhưng nhiều khả năng nó sẽ là một [mạng tích chập](../07-ConvNets/README.md).

> ✅ GAN dựa trên mạng tích chập được gọi là [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Bộ phân biệt CNN gồm các lớp sau: một số lớp tích chập + gộp (với kích thước không gian giảm dần) và một hoặc nhiều lớp kết nối đầy đủ để tạo ra "vectơ đặc trưng", cùng bộ phân loại nhị phân cuối cùng.

> ✅ Trong ngữ cảnh này, 'gộp' là kỹ thuật làm giảm kích thước hình ảnh. "Các lớp gộp giảm kích thước dữ liệu bằng cách kết hợp đầu ra của các cụm nơ-ron ở một lớp thành một nơ-ron duy nhất ở lớp tiếp theo." - [nguồn](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Bộ sinh

Bộ sinh phức tạp hơn một chút. Có thể xem nó như một bộ phân biệt đảo ngược. Bắt đầu từ một vectơ tiềm ẩn (thay cho vectơ đặc trưng), nó có một lớp kết nối đầy đủ để chuyển vectơ này thành kích thước cần thiết/và hình dạng cần thiết, tiếp theo là các lớp tích chập ngược + phóng to. Điều này tương tự như phần *bộ giải mã* của [bộ tự mã hóa](../09-Autoencoders/README.md).

> ✅ Vì lớp tích chập được triển khai dưới dạng bộ lọc tuyến tính quét qua hình ảnh, phép tích chập ngược về cơ bản tương tự phép tích chập và có thể được triển khai bằng cùng logic của lớp.

<img src="../../../../../translated_images/vi/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Ảnh của [Dmitry Soshnikov](http://soshnikov.com)

### Huấn luyện GAN

GAN được gọi là **đối kháng** vì giữa bộ sinh và bộ phân biệt luôn có sự cạnh tranh. Trong quá trình cạnh tranh này, cả bộ sinh lẫn bộ phân biệt đều được cải thiện, nhờ đó mạng học cách tạo ra những hình ảnh ngày càng đẹp hơn.

Quá trình huấn luyện diễn ra qua hai giai đoạn:

* **Huấn luyện bộ phân biệt**. Nhiệm vụ này khá đơn giản: chúng ta tạo một lô hình ảnh bằng bộ sinh, gán nhãn 0 cho chúng để biểu thị ảnh giả, rồi lấy một lô hình ảnh từ tập dữ liệu đầu vào (với nhãn 1, ảnh thật). Ta thu được một giá trị *tổn thất của bộ phân biệt*, và thực hiện lan truyền ngược.
* **Huấn luyện bộ sinh**. Việc này phức tạp hơn một chút, vì chúng ta không biết trực tiếp đầu ra mong đợi của bộ sinh. Ta lấy toàn bộ mạng GAN gồm bộ sinh nối tiếp với bộ phân biệt, đưa vào một số vectơ ngẫu nhiên và kỳ vọng kết quả là 1 (tương ứng với ảnh thật). Sau đó, ta đóng băng các tham số của bộ phân biệt (vì không muốn huấn luyện bộ phân biệt ở bước này)và thực hiện lan truyền ngược.

Trong quá trình này, tổn thất của cả bộ sinh lẫn bộ phân biệt đều không giảm đáng kể. Trong tình huống lý tưởng, chúng sẽ dao động, phản ánh việc cả hai mạng đều cải thiện hiệu suất.

## ✍️ Bài tập: GAN

* [Sổ tay GAN bằng TensorFlow/Keras](GANTF.ipynb)
* [Sổ tay GAN bằng PyTorch](GANPyTorch.ipynb)

### Các vấn đề khi huấn luyện GAN

GAN nổi tiếng là đặc biệt khó huấn luyện. Dưới đây là một số vấn đề:

* **Sụp đổ chế độ**. Bộ sinh tạo ra một tập hợp hình ảnh rất hạn chế nhưng vẫn đánh lừa được bộ phân biệt, thay vì nắm bắt được sự đa dạng của dữ liệu huấn luyện.
* **Độ nhạy với siêu tham số**. Bạn thường có thể thấy GAN hoàn toàn không hội tụ, rồi đột nhiên hội tụ khi tốc độ học giảm xuống.
* Duy trì **cân bằng** giữa bộ sinh và bộ phân biệt. Trong nhiều trường hợp, tổn thất của bộ phân biệt có thể nhanh chóng giảm về 0, khiến bộ sinh không thể tiếp tục được huấn luyện. Để khắc phục, ta có thể thử đặt tốc độ học khác nhau cho bộ sinh và bộ phân biệt, hoặc bỏ qua bước huấn luyện bộ phân biệt nếu tổn thất đã quá thấp.
* Huấn luyện ở **độ phân giải cao**. Phản ánh vấn đề tương tự như ở bộ tự mã hóa, vấn đề này xuất hiện do việc tái tạo qua quá nhiều lớp của mạng tích chập dẫn đến các hiện tượng nhiễu giả. Vấn đề này thường được giải quyết bằng phương pháp gọi là **tăng trưởng lũy tiến**, trong đó ban đầu một vài lớp được huấn luyện trên ảnh độ phân giải thấp, sau đó các lớp được "mở khóa" hoặc bổ sung. Một giải pháp khác là thêm các kết nối bổ sung giữa các lớp và huấn luyện nhiều độ phân giải cùng lúc — xem bài báo này về [GAN với gradient đa tỷ lệ](https://arxiv.org/abs/1903.06048) để biết thêm chi tiết.

## Chuyển đổi phong cách

GAN là một cách tuyệt vời để tạo ra hình ảnh nghệ thuật. Một kỹ thuật thú vị khác được gọi là **chuyển đổi phong cách**, lấy một **hình ảnh nội dung**, và vẽ lại nó theo một phong cách khác bằng cách áp dụng các bộ lọc từ **hình ảnh phong cách**. 

Cách thức hoạt động như sau:
* Ta bắt đầu với một hình ảnh nhiễu ngẫu nhiên (hoặc một hình ảnh nội dung, nhưng để dễ hiểu, ta sẽ bắt đầu với nhiễu ngẫu nhiên)
* Mục tiêu của chúng ta là tạo ra một hình ảnh gần với cả hình ảnh nội dung lẫn hình ảnh phong cách. Điều này được xác định bằng hai hàm tổn thất:
   - **Tổn thất nội dung** được tính dựa trên các đặc trưng do CNN trích xuất ở một số lớp từ hình ảnh hiện tại và hình ảnh nội dung
   - **Tổn thất phong cách** được tính giữa hình ảnh hiện tại và hình ảnh phong cách theo một cách khéo léo bằng ma trận Gram (xem thêm chi tiết trong [sổ tay ví dụ](StyleTransfer.ipynb))
* Để làm hình ảnh mượt hơn và loại bỏ nhiễu, ta cũng đưa vào **Tổn thất biến thiên**, để tính khoảng cách trung bình giữa các điểm ảnh lân cận
* Vòng lặp tối ưu hóa chính điều chỉnh hình ảnh hiện tại bằng phương pháp giảm độ dốc (hoặc một thuật toán tối ưu hóa khác) để giảm thiểu tổng tổn thất, là tổng có trọng số của cả ba loại tổn thất. 

## ✍️ Ví dụ: [Chuyển đổi phong cách](StyleTransfer.ipynb)

## Một hướng tiếp cận hiện đại: các mô hình hình ảnh lưu trữ trên dịch vụ

Ngày nay, nhiều công cụ tạo và chỉnh sửa hình ảnh được xây dựng dựa trên mô hình khuếch tán thay vì GAN. Mô hình khuếch tán bắt đầu từ nhiễu ngẫu nhiên rồi loại bỏ nhiễu từng bước, theo hướng dẫn của lời nhắc văn bản. Nếu muốn thử một mô hình loại này được lưu trữ trên dịch vụ, phòng thực hành tùy chọn [phòng thực hành mô hình hình ảnh MAI](../X1-MAIVision/README.md) hướng dẫn cách tạo và chỉnh sửa hình ảnh. Phòng thực hành này cần tài khoản Azure, tính phí theo từng hình ảnh và đã được kiểm thử trực tiếp trên một mô hình vào ngày 2026-12-11. Nội dung này không thay thế bài học: ở đây, bạn sẽ tìm hiểu cách bộ sinh và bộ phân biệt được huấn luyện đối kháng với nhau.

## [Câu đố sau bài học](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Kết luận

Trong bài học này, bạn đã tìm hiểu về GAN và cách huấn luyện chúng. Bạn cũng đã tìm hiểu về những thách thức đặc biệt mà loại mạng nơ-ron này có thể gặp phải và một số chiến lược để vượt qua chúng.

## 🚀 Thử thách

Thực hành với [sổ tay Chuyển đổi phong cách](StyleTransfer.ipynb) bằng hình ảnh của riêng bạn.

## Ôn tập & tự học

Để tham khảo, hãy tìm hiểu thêm về GAN qua các tài liệu sau:

* Marco Pasini, [10 bài học tôi rút ra sau một năm huấn luyện GAN](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), một kiến trúc GAN *trên thực tế* đáng để tìm hiểu
* [Tạo nghệ thuật sinh tạo bằng GAN trên Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Bài tập

Xem lại một trong hai sổ tay đi kèm bài học này và huấn luyện lại GAN bằng hình ảnh của riêng bạn. Bạn có thể tạo ra những gì?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->