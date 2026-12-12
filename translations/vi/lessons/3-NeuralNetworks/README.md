# Giới thiệu về mạng nơ-ron

![Tóm tắt nội dung Giới thiệu về mạng nơ-ron bằng hình vẽ](../../../../translated_images/vi/ai-neuralnetworks.1c687ae40bc86e83.webp)

Như đã thảo luận trong phần giới thiệu, một trong những cách để đạt được trí tuệ là huấn luyện một **mô hình máy tính** hoặc một **bộ não nhân tạo**. Từ giữa thế kỷ 20, các nhà nghiên cứu đã thử nhiều mô hình toán học khác nhau, cho đến những năm gần đây, hướng tiếp cận này chứng minh được hiệu quả vượt trội. Những mô hình toán học mô phỏng bộ não này được gọi là **mạng nơ-ron**.

> Đôi khi mạng nơ-ron được gọi là *Mạng nơ-ron nhân tạo*, (ANN) để chỉ rõ rằng chúng ta đang nói về các mô hình, chứ không phải mạng nơ-ron sinh học thực sự.

## Học máy

Mạng nơ-ron là một phần của lĩnh vực rộng hơn có tên là **Học máy**, với mục tiêu sử dụng dữ liệu để huấn luyện các mô hình máy tính có khả năng giải quyết vấn đề. Học máy chiếm một phần lớn trong Trí tuệ nhân tạo, tuy nhiên, chương trình học này không đề cập đến học máy cổ điển.

> Hãy xem **[Học máy cho người mới bắt đầu](http://github.com/microsoft/ml-for-beginners)** trong chương trình học riêng của chúng tôi để tìm hiểu thêm về học máy cổ điển.

Trong Học máy, chúng ta giả định rằng mình có một tập dữ liệu gồm các ví dụ **X**, và các giá trị đầu ra tương ứng **Y**. Các ví dụ thường là những vectơ N chiều gồm các **đặc trưng**, và đầu ra được gọi là **nhãn**.

Chúng ta sẽ xem xét hai bài toán học máy phổ biến nhất:

* **Phân loại**, trong đó ta cần phân loại một đối tượng đầu vào thành một hoặc nhiều lớp.
* **Hồi quy**, trong đó ta cần dự đoán một giá trị số cho mỗi mẫu đầu vào.

> Khi biểu diễn đầu vào và đầu ra dưới dạng tensor, tập dữ liệu đầu vào là một ma trận có kích thước M&times;× N, trong đó M là số lượng mẫu và N là số lượng đặc trưng. Nhãn đầu ra Y là vectơ có kích thước M.

Trong chương trình học này, chúng ta sẽ chỉ tập trung vào các mô hình mạng nơ-ron.

## Mô hình nơ-ron

Từ sinh học, chúng ta biết rằng bộ não gồm các tế bào thần kinh (nơ-ron), mỗi tế bào có nhiều “đầu vào” (đuôi gai) và một “đầu ra” duy nhất (sợi trục). Cả đuôi gai lẫn sợi trục đều có thể dẫn truyền tín hiệu điện, còn các kết nối giữa chúng — được gọi là khớp thần kinh — có thể có mức độ dẫn truyền khác nhau, do các chất dẫn truyền thần kinh điều hòa.

![Mô hình nơ-ron](../../../../translated_images/vi/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Mô hình nơ-ron](../../../../translated_images/vi/artneuron.1a5daa88d20ebe6f.webp)
----|----
Nơ-ron thực *([Ảnh](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) từ Wikipedia)* | Nơ-ron nhân tạo *(Ảnh của tác giả)*

Do đó, mô hình toán học đơn giản nhất của một nơ-ron gồm một số đầu vào X<sub>1</sub>, ..., X<sub>N</sub> và một đầu ra Y, cùng một dãy trọng số W<sub>1</sub>, ..., W<sub>N</sub>. Đầu ra được tính như sau:

<img src="../../../../translated_images/vi/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

trong đó f là một **hàm kích hoạt**.

> Các mô hình nơ-ron đầu tiên được mô tả trong bài báo kinh điển [A logical calculus of the ideas immanent in nervous activity](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) của Warren McCullock và Walter Pitts năm 1943. Donald Hebb, trong cuốn sách “[The Organization of Behavior: A Neuropsychological Theory](https://books.google.com/books?id=VNetYrB8EBoC)”, đã đề xuất cách huấn luyện các mạng này.

## Trong phần này

Trong phần này, chúng ta sẽ tìm hiểu về:
* [Perceptron](03-Perceptron/README.md), một trong những mô hình mạng nơ-ron đầu tiên dùng cho bài toán phân loại hai lớp
* [Mạng nhiều lớp](04-OwnFramework/README.md) cùng với sổ tay thực hành tương ứng [cách xây dựng khung làm việc của riêng mình](04-OwnFramework/OwnFramework.ipynb)
* [Các khung làm việc mạng nơ-ron](05-Frameworks/README.md), cùng các sổ tay thực hành sau: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) và [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Quá khớp](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->