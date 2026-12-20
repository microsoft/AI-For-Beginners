# Mạng đã được huấn luyện trước và học chuyển giao

Việc huấn luyện CNN có thể mất rất nhiều thời gian và cần nhiều dữ liệu. Tuy nhiên, phần lớn thời gian được dành để học các bộ lọc mức thấp tối ưu mà mạng có thể dùng để trích xuất mẫu từ ảnh. Một câu hỏi tự nhiên được đặt ra: liệu ta có thể dùng mạng nơ-ron được huấn luyện trên một tập dữ liệu rồi điều chỉnh mạng đó để phân loại các ảnh khác mà không cần huấn luyện lại toàn bộ hay không?

## [Câu hỏi trắc nghiệm trước bài học](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Cách tiếp cận này được gọi là **học chuyển giao**, vì chúng ta chuyển một phần kiến thức từ mô hình mạng nơ-ron này sang mô hình khác. Trong học chuyển giao, thông thường chúng ta bắt đầu với một mô hình được huấn luyện trước trên một tập dữ liệu ảnh lớn, chẳng hạn như **ImageNet**. Các mô hình đó đã có thể trích xuất tốt nhiều đặc trưng khác nhau từ ảnh tổng quát, và trong nhiều trường hợp, chỉ cần xây dựng một bộ phân loại dựa trên các đặc trưng đã trích xuất cũng có thể cho kết quả tốt.

> ✅ Học chuyển giao là thuật ngữ xuất hiện trong các lĩnh vực học thuật khác, chẳng hạn như giáo dục. Thuật ngữ này chỉ quá trình tiếp nhận kiến thức từ một lĩnh vực và áp dụng kiến thức đó vào một lĩnh vực khác.

## Mô hình được huấn luyện trước làm bộ trích xuất đặc trưng

Các mạng tích chập mà chúng ta đã đề cập trong phần trước có một số lớp, mỗi lớp được cho là sẽ trích xuất một số đặc trưng từ ảnh, bắt đầu từ các tổ hợp điểm ảnh mức thấp (chẳng hạn như đường ngang/đường thẳng đứng hoặc nét vẽ), cho đến các tổ hợp đặc trưng mức cao hơn, tương ứng với những thứ như mắt hoặc ngọn lửa. Nếu huấn luyện CNN trên một tập dữ liệu đủ lớn gồm các ảnh tổng quát và đa dạng, mạng sẽ học cách trích xuất những đặc trưng phổ biến đó.

Cả Keras và PyTorch đều có các hàm giúp dễ dàng tải trọng số mạng nơ-ron được huấn luyện trước cho một số kiến trúc phổ biến, trong đó phần lớn được huấn luyện trên ảnh ImageNet. Những kiến trúc thường được dùng nhất được mô tả trên trang [Các kiến trúc CNN](../07-ConvNets/CNN_Architectures.md) của bài học trước. Cụ thể, bạn có thể cân nhắc dùng một trong những kiến trúc sau:

* **VGG-16/VGG-19** là những mô hình tương đối đơn giản nhưng vẫn đạt độ chính xác tốt, vì vậy chúng là lựa chọn đầu tiên phù hợp để tìm hiểu cách hoạt động của học chuyển giao. Tuy nhiên, chúng có kích thước lớn (trọng số VGG-16 có dung lượng khoảng 500 MB), vì vậy trong các dự án thực tế, bạn thường có thể đạt độ chính xác cao hơn với kích thước tương đương bằng các mô hình mới hơn như ResNet.
* **ResNet** là một họ mô hình do Microsoft Research đề xuất vào năm 2015. Chúng có nhiều lớp hơn VGG nhưng thường chính xác hơn và cần ít tham số hơn.
* **MobileNet** là một họ mô hình có kích thước nhỏ hơn, phù hợp với thiết bị di động. Hãy dùng chúng nếu tài nguyên của bạn hạn chế và bạn có thể chấp nhận độ chính xác giảm đi đôi chút.

Dưới đây là các đặc trưng mà mạng VGG-16 trích xuất từ ảnh một con mèo:

![Các đặc trưng được VGG-16 trích xuất](../../../../../translated_images/vi/features.6291f9c7ba3a0b95.webp)

## Tập dữ liệu Mèo và Chó

Trong ví dụ này, chúng ta sẽ dùng một tập dữ liệu về [Mèo và Chó](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), rất gần với một tình huống phân loại ảnh thực tế.

## ✍️ Bài tập: Học chuyển giao

Hãy xem học chuyển giao hoạt động như thế nào trong các sổ tay tương ứng:

* [Học chuyển giao - PyTorch](TransferLearningPyTorch.ipynb)
* [Học chuyển giao - TensorFlow](TransferLearningTF.ipynb)

## Trực quan hóa mèo đối kháng

Mạng nơ-ron được huấn luyện trước chứa nhiều mẫu khác nhau bên trong *bộ não*, của nó, bao gồm khái niệm về **mèo lý tưởng** (cũng như chó lý tưởng, ngựa vằn lý tưởng, v.v.). Sẽ rất thú vị nếu có thể bằng cách nào đó **trực quan hóa hình ảnh này**. Tuy nhiên, việc này không đơn giản vì các mẫu được phân tán khắp các trọng số của mạng và còn được sắp xếp theo cấu trúc phân cấp.

Một cách tiếp cận là bắt đầu với một ảnh ngẫu nhiên, rồi thử dùng kỹ thuật **tối ưu hóa bằng giảm độ dốc** để điều chỉnh ảnh sao cho mạng bắt đầu cho rằng đó là ảnh một con mèo. 

![Vòng lặp tối ưu hóa ảnh](../../../../../translated_images/vi/ideal-cat-loop.999fbb8ff306e044.webp)

Tuy nhiên, nếu làm vậy, chúng ta sẽ thu được thứ rất giống nhiễu ngẫu nhiên. Điều này là do *có nhiều cách khiến mạng cho rằng ảnh đầu vào là một con mèo*, trong đó có những cách không có ý nghĩa về mặt thị giác. Mặc dù các ảnh đó chứa nhiều mẫu thường thấy ở mèo, nhưng không có gì buộc chúng phải có vẻ ngoài đặc trưng về mặt thị giác.

Để cải thiện kết quả, chúng ta có thể thêm một thành phần khác vào hàm mất mát, gọi là **mất mát biến thiên**. Đây là một thước đo cho biết các điểm ảnh lân cận trong ảnh giống nhau đến mức nào. Việc giảm mất mát biến thiên giúp ảnh mượt hơn và loại bỏ nhiễu, qua đó làm lộ ra những mẫu có vẻ ngoài hấp dẫn hơn. Dưới đây là ví dụ về những ảnh “lý tưởng” được phân loại là mèo và ngựa vằn với xác suất cao:

![Mèo lý tưởng](../../../../../translated_images/vi/ideal-cat.203dd4597643d6b0.webp) | ![Ngựa vằn lý tưởng](../../../../../translated_images/vi/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Mèo lý tưởng* | *Ngựa vằn lý tưởng*

Cách tiếp cận tương tự có thể được dùng để thực hiện cái gọi là **tấn công đối kháng** trên mạng nơ-ron. Giả sử chúng ta muốn đánh lừa mạng nơ-ron để khiến nó nhận nhầm chó thành mèo. Nếu lấy ảnh một con chó mà mạng nhận diện là chó, ta có thể điều chỉnh ảnh đó một chút bằng cách dùng tối ưu hóa giảm độ dốc, cho đến khi mạng bắt đầu phân loại ảnh đó là mèo:

![Ảnh một con chó](../../../../../translated_images/vi/original-dog.8f68a67d2fe0911f.webp) | ![Ảnh chó được phân loại là mèo](../../../../../translated_images/vi/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Ảnh gốc của một con chó* | *Ảnh chó được phân loại là mèo*

Xem mã để tái tạo các kết quả trên trong sổ tay sau:

* [Mèo lý tưởng và mèo đối kháng - TensorFlow](AdversarialCat_TF.ipynb)
## Kết luận

Với học chuyển giao, bạn có thể nhanh chóng xây dựng một bộ phân loại cho tác vụ phân loại đối tượng tùy chỉnh và đạt độ chính xác cao. Có thể thấy rằng các tác vụ phức tạp hơn mà chúng ta đang giải quyết đòi hỏi năng lực tính toán cao hơn và không thể dễ dàng xử lý bằng CPU. Trong bài tiếp theo, chúng ta sẽ thử dùng một cách triển khai nhẹ hơn để huấn luyện cùng mô hình với ít tài nguyên tính toán hơn, đổi lại độ chính xác chỉ giảm đôi chút.

## 🚀 Thử thách

Trong các sổ tay đi kèm, có ghi chú ở cuối về việc học chuyển giao hoạt động hiệu quả nhất với dữ liệu huấn luyện tương đối giống nhau (chẳng hạn như một loài động vật mới). Hãy thử nghiệm với những loại ảnh hoàn toàn mới để xem các mô hình học chuyển giao của bạn hoạt động tốt hay kém như thế nào.

## [Câu hỏi trắc nghiệm sau bài học](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Ôn tập và tự học

Đọc [TrainingTricks.md](TrainingTricks.md) để tìm hiểu sâu hơn về một số cách khác để huấn luyện mô hình.

## [Bài tập](lab/README.md)

Trong bài thực hành này, chúng ta sẽ dùng bộ dữ liệu thực tế [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) về thú cưng, gồm 37 giống mèo và chó, rồi xây dựng một bộ phân loại bằng học chuyển giao.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->