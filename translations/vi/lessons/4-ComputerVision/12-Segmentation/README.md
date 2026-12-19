# Phân đoạn

Trước đây, chúng ta đã tìm hiểu về Phát hiện đối tượng, cho phép xác định vị trí các đối tượng trong ảnh bằng cách dự đoán *các hộp giới hạn*. Tuy nhiên, với một số tác vụ, chúng ta không chỉ cần hộp giới hạn mà còn cần xác định vị trí đối tượng chính xác hơn. Tác vụ này được gọi là  **phân đoạn**.

## [Câu đố trước bài học](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Có thể xem phân đoạn là **phân loại điểm ảnh**, trong đó, với **mỗi** điểm ảnh của hình ảnh, chúng ta phải dự đoán lớp của nó (*nền* là một trong các lớp). Có hai thuật toán phân đoạn chính:

* **Phân đoạn ngữ nghĩa** chỉ cho biết lớp của điểm ảnh và không phân biệt các đối tượng khác nhau thuộc cùng một lớp
* **Phân đoạn đối tượng** chia các lớp thành những đối tượng riêng biệt.

Chẳng hạn, trong phân đoạn đối tượng, những con cừu này là các đối tượng khác nhau, nhưng trong phân đoạn ngữ nghĩa, tất cả cừu đều được biểu diễn bằng một lớp.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/vi/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Hình ảnh từ [bài đăng blog này](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Có nhiều kiến trúc mạng nơ-ron khác nhau cho phân đoạn, nhưng tất cả đều có cùng cấu trúc. Theo một cách nào đó, chúng tương tự như bộ tự mã hóa mà bạn đã tìm hiểu trước đây, nhưng thay vì tái tạo hình ảnh ban đầu, mục tiêu của chúng ta là tái tạo một **mặt nạ**. Vì vậy, mạng phân đoạn có các thành phần sau:

* **Bộ mã hóa** trích xuất đặc trưng từ hình ảnh đầu vào
* **Bộ giải mã** chuyển đổi những đặc trưng đó thành **hình ảnh mặt nạ**, có cùng kích thước và số kênh tương ứng với số lớp.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/vi/segm.92442f2cb42ff4fa.webp" width="80%">

> Hình ảnh từ [ấn phẩm này](https://arxiv.org/pdf/2001.05566.pdf)

Chúng ta cần đặc biệt đề cập đến hàm mất mát được dùng cho phân đoạn. Khi sử dụng các bộ tự mã hóa cổ điển, chúng ta cần đo độ tương đồng giữa hai hình ảnh và có thể dùng sai số bình phương trung bình (MSE) để thực hiện việc đó. Trong phân đoạn, mỗi điểm ảnh trong hình ảnh mặt nạ mục tiêu biểu thị số lớp (được mã hóa one-hot theo chiều thứ ba), vì vậy chúng ta cần dùng các hàm mất mát dành riêng cho phân loại — hàm mất mát entropy chéo, tính trung bình trên tất cả các điểm ảnh. Nếu mặt nạ là nhị phân — **hàm mất mát entropy chéo nhị phân** (BCE) được sử dụng.

> ✅ Mã hóa one-hot là cách mã hóa nhãn lớp thành một vectơ có độ dài bằng số lớp. Hãy xem [bài viết này](https://datagy.io/sklearn-one-hot-encode/) về kỹ thuật này.

## Phân đoạn cho hình ảnh y tế

Trong bài học này, chúng ta sẽ tìm hiểu cách phân đoạn hoạt động bằng cách huấn luyện mạng nhận diện nốt ruồi ở người (còn được gọi là nevi) trên hình ảnh y tế. Nguồn ảnh là cơ sở dữ liệu ảnh soi da PH², được mô tả trong [bài báo năm 2013 của Mendonça và các cộng sự](https://doi.org/10.1109/EMBC.2013.6610779). Liên kết lưu trữ trước đây không còn khả dụng; nguồn tải xuống được cấp phép hiện tại và các điều khoản của nguồn này chưa được xác minh. Hãy xem ghi chú thiết lập bộ dữ liệu trong một trong hai notebook trước khi tiếp tục. Bộ dữ liệu này chứa 200 hình ảnh thuộc ba lớp: nốt ruồi điển hình, nốt ruồi không điển hình và u hắc tố. Tất cả hình ảnh cũng có mặt nạ tương ứng **mặt nạ** khoanh vùng nốt ruồi.

> ✅ Kỹ thuật này đặc biệt phù hợp với loại hình ảnh y tế này, nhưng bạn có thể hình dung ra những ứng dụng thực tế nào khác?

<img alt="navi" src="../../../../../translated_images/vi/navi.2f20b727910110ea.webp"/>

> Hình ảnh từ cơ sở dữ liệu PH<sup>2</sup> Database

Chúng ta sẽ huấn luyện một mô hình để phân đoạn mọi nốt ruồi khỏi nền.

## ✍️ Bài tập: Phân đoạn ngữ nghĩa

Mở các notebook bên dưới để tìm hiểu thêm về những kiến trúc phân đoạn ngữ nghĩa khác nhau, thực hành sử dụng chúng và xem chúng hoạt động.

* [Phân đoạn ngữ nghĩa bằng Pytorch](SemanticSegmentationPytorch.ipynb)
* [Phân đoạn ngữ nghĩa bằng TensorFlow](SemanticSegmentationTF.ipynb)

## [Câu đố sau bài học](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Kết luận

Phân đoạn là một kỹ thuật rất mạnh mẽ để phân loại hình ảnh, vượt ra ngoài hộp giới hạn để phân loại ở cấp độ điểm ảnh. Đây là kỹ thuật được sử dụng trong chẩn đoán hình ảnh y tế và nhiều ứng dụng khác.

## 🚀 Thử thách

Phân đoạn cơ thể chỉ là một trong những tác vụ phổ biến có thể thực hiện với hình ảnh người. Những tác vụ quan trọng khác bao gồm **phát hiện bộ xương** và **phát hiện tư thế**. Hãy thử [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) để xem cách thư viện này có thể được sử dụng cho việc phát hiện tư thế.

## Ôn tập & Tự học

Bài viết [trên Wikipedia này](https://wikipedia.org/wiki/Image_segmentation) cung cấp cái nhìn tổng quan hữu ích về các ứng dụng khác nhau của kỹ thuật này. Hãy tự tìm hiểu thêm về các nhánh con của phân đoạn đối tượng và phân đoạn toàn cảnh trong lĩnh vực nghiên cứu này.

## [Bài tập](lab/README.md)

Trong bài thực hành này, hãy thử **phân đoạn cơ thể người** bằng [Bộ dữ liệu Segmentation Full Body MADS](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) trên Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->