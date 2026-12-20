# Các khung mạng nơ-ron

Như chúng ta đã tìm hiểu, để có thể huấn luyện mạng nơ-ron hiệu quả, ta cần làm hai việc:

* Thực hiện các phép toán trên tensor, chẳng hạn như nhân, cộng và tính một số hàm như sigmoid hoặc softmax
* Tính gradient của mọi biểu thức để thực hiện tối ưu hóa bằng phương pháp gradient descent

## [Bài kiểm tra trước buổi học](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Mặc dù `numpy` thư viện có thể đảm nhiệm phần thứ nhất, chúng ta cần một cơ chế để tính gradient. Trong [khung của chúng ta](../04-OwnFramework/OwnFramework.ipynb) mà chúng ta đã phát triển ở phần trước, ta phải lập trình thủ công tất cả các hàm đạo hàm bên trong `backward` phương thức, thực hiện lan truyền ngược. Lý tưởng nhất là một khung sẽ cho phép chúng ta tính gradient của *bất kỳ biểu thức nào* mà chúng ta có thể định nghĩa.

Một điều quan trọng khác là có thể thực hiện phép tính trên GPU hoặc các đơn vị tính toán chuyên dụng khác, chẳng hạn như [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Việc huấn luyện mạng nơ-ron sâu đòi hỏi *rất nhiều* phép tính, và khả năng song song hóa chúng trên GPU là vô cùng quan trọng.

> ✅ **Song song hóa** một phép tính là thực hiện đồng thời các phần độc lập, chẳng hạn trên nhiều đơn vị xử lý bên trong GPU hoặc trên nhiều thiết bị.

Hai khung mạng nơ-ron được sử dụng rộng rãi là [TensorFlow](https://www.tensorflow.org/) và [PyTorch](https://pytorch.org/). Cả hai đều cung cấp các phép toán tensor và khả năng tự động tính vi phân. [Keras](https://keras.io/keras_3/) cung cấp các API cấp cao hơn để xây dựng và huấn luyện mô hình; Keras 3 có thể sử dụng TensorFlow, PyTorch hoặc JAX làm backend. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) cung cấp các công cụ huấn luyện cấp cao hơn cho PyTorch.

API cấp thấp | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API cấp cao| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 cũng có thể chạy trên PyTorch hoặc JAX, vì vậy bảng này thể hiện cách kết hợp thường dùng, chứ không phải lựa chọn duy nhất.

**Các API cấp thấp** trong cả hai khung cho phép bạn xây dựng cái gọi là **đồ thị tính toán**. Đồ thị này xác định cách tính đầu ra (thường là hàm mất mát) với các tham số đầu vào đã cho, và có thể được chuyển sang GPU để tính toán nếu có. Có các hàm để lấy đạo hàm của đồ thị tính toán này và tính gradient, sau đó dùng gradient để tối ưu hóa các tham số của mô hình.

**Các API cấp cao** giúp việc xây dựng và huấn luyện mạng nơ-ron dễ dàng hơn. Một mô hình đơn giản có thể là một chuỗi các lớp, trong khi những mô hình phức tạp hơn có thể có nhánh hoặc lớp dùng chung. Keras cung cấp một `fit` phương thức; các thư viện khác có thể tổ chức giao diện huấn luyện theo cách khác.

API cấp cao cho phép bạn xây dựng các mạng nơ-ron phổ biến rất nhanh mà không phải bận tâm đến nhiều chi tiết. Đồng thời, API cấp thấp cho phép kiểm soát quá trình huấn luyện nhiều hơn, vì vậy chúng được sử dụng rộng rãi trong nghiên cứu, khi làm việc với các kiến trúc mạng nơ-ron mới.

Điều quan trọng là bạn có thể kết hợp cả hai API. Chẳng hạn, bạn có thể phát triển kiến trúc lớp mạng riêng bằng API cấp thấp, rồi sử dụng nó trong mạng lớn hơn được xây dựng và huấn luyện bằng API cấp cao. Hoặc bạn có thể định nghĩa mạng bằng API cấp cao dưới dạng một chuỗi các lớp, rồi dùng vòng lặp huấn luyện cấp thấp của riêng mình để tối ưu hóa. Cả hai API đều sử dụng những khái niệm cơ bản giống nhau và được thiết kế để phối hợp tốt với nhau.

## Học tập

Trong khóa học này, phần lớn nội dung được cung cấp cho cả PyTorch và TensorFlow. Bạn có thể chọn khung mình yêu thích và chỉ học các notebook tương ứng. Nếu chưa biết nên chọn khung nào, hãy đọc một số thảo luận trên Internet về **PyTorch so với TensorFlow**. Bạn cũng có thể xem qua cả hai khung để hiểu rõ hơn.

Khi có thể, chúng tôi sẽ sử dụng API cấp cao để đơn giản hóa. Tuy nhiên, chúng tôi tin rằng việc hiểu cách mạng nơ-ron hoạt động từ những nguyên lý cơ bản là rất quan trọng, vì vậy ban đầu chúng ta sẽ làm việc với API cấp thấp và tensor. Nếu muốn bắt đầu nhanh và không muốn dành nhiều thời gian tìm hiểu các chi tiết này, bạn có thể bỏ qua chúng và chuyển thẳng đến các notebook về API cấp cao.

## ✍️ Bài tập: Các khung

Tiếp tục học qua các notebook sau:

API cấp thấp | [Notebook TensorFlow+Keras](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API cấp cao| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Sau khi nắm vững các khung, hãy cùng ôn lại khái niệm overfitting.

# Overfitting

Overfitting là một khái niệm cực kỳ quan trọng trong học máy, và điều rất quan trọng là phải hiểu đúng về nó!

Xét bài toán xấp xỉ 5 điểm sau đây (được biểu diễn bằng `x` trên các đồ thị bên dưới):

![tuyến tính](../../../../../translated_images/vi/overfit1.f24b71c6f652e59e.webp) | ![overfit](../../../../../translated_images/vi/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Mô hình tuyến tính, 2 tham số** | **Mô hình phi tuyến, 7 tham số**
Sai số huấn luyện = 5.3 | Sai số huấn luyện = 0
Sai số kiểm định = 5.1 | Sai số kiểm định = 20

* Ở bên trái, ta thấy một đường thẳng xấp xỉ tốt. Vì số lượng tham số phù hợp, mô hình nắm bắt đúng quy luật phân bố của các điểm.
* Ở bên phải, mô hình quá mạnh. Vì chỉ có 5 điểm nhưng mô hình có 7 tham số, nó có thể điều chỉnh sao cho đi qua tất cả các điểm, khiến sai số huấn luyện bằng 0. Tuy nhiên, điều này khiến mô hình không thể nắm bắt đúng quy luật tiềm ẩn trong dữ liệu, do đó sai số kiểm định rất cao.

Điều rất quan trọng là phải tạo được sự cân bằng phù hợp giữa độ phức tạp của mô hình (số lượng tham số) và số lượng mẫu huấn luyện.

## Vì sao xảy ra overfitting

  * Không đủ dữ liệu huấn luyện
  * Mô hình quá mạnh
  * Quá nhiều nhiễu trong dữ liệu đầu vào

## Cách phát hiện overfitting

Như bạn có thể thấy từ đồ thị phía trên, có thể phát hiện overfitting khi sai số huấn luyện rất thấp nhưng sai số kiểm định cao. Thông thường, trong quá trình huấn luyện, ta sẽ thấy cả sai số huấn luyện lẫn sai số kiểm định bắt đầu giảm; rồi đến một thời điểm nào đó, sai số kiểm định có thể ngừng giảm và bắt đầu tăng. Đây là dấu hiệu của overfitting, cho biết có lẽ ta nên dừng huấn luyện tại thời điểm này (hoặc ít nhất lưu lại một bản chụp của mô hình).

![overfitting](../../../../../translated_images/vi/Overfitting.408ad91cd90b4371.webp)

## Cách ngăn ngừa overfitting

Nếu nhận thấy overfitting đang xảy ra, bạn có thể làm một trong những việc sau:

 * Tăng lượng dữ liệu huấn luyện
 * Giảm độ phức tạp của mô hình
 * Sử dụng một số [kỹ thuật điều chuẩn](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), chẳng hạn như [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), sẽ được tìm hiểu sau.

## Overfitting và sự đánh đổi Bias-Variance

Overfitting thực chất là một trường hợp của vấn đề tổng quát hơn trong thống kê, được gọi là [sự đánh đổi Bias-Variance](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Nếu xét các nguồn sai số có thể có trong mô hình, ta có thể thấy hai loại sai số:

* **Sai số thiên lệch** xảy ra khi thuật toán không thể nắm bắt chính xác mối quan hệ giữa các dữ liệu huấn luyện. Nguyên nhân có thể là do mô hình chưa đủ mạnh (**underfitting**).
* **Sai số phương sai**, xảy ra khi mô hình xấp xỉ nhiễu trong dữ liệu đầu vào thay vì các mối quan hệ có ý nghĩa (**overfitting**).

Theo cách phân loại bias-variance, mô hình có phương sai cao sẽ khớp với nhiễu trong dữ liệu huấn luyện, nên sai số huấn luyện có thể tiếp tục giảm trong khi sai số kiểm định bắt đầu tăng. **Dừng sớm** là kết thúc quá trình huấn luyện khi sai số kiểm định không còn được cải thiện. Điều chuẩn là một cách khác để giảm overfitting. Không phương pháp nào đảm bảo mô hình sẽ khái quát hóa tốt.

## Kết luận

Trong bài học này, bạn đã tìm hiểu sự khác biệt giữa các API của hai khung AI phổ biến nhất là TensorFlow và PyTorch. Ngoài ra, bạn cũng đã tìm hiểu một chủ đề rất quan trọng: overfitting.

## 🚀 Thử thách

Trong các notebook đi kèm, bạn sẽ thấy các “nhiệm vụ” ở cuối; hãy làm lần lượt các notebook và hoàn thành các nhiệm vụ đó.

## [Bài kiểm tra sau buổi học](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Ôn tập & Tự học

Tìm hiểu thêm về các chủ đề sau:

- TensorFlow
- PyTorch
- Overfitting

Hãy tự trả lời các câu hỏi sau:

- TensorFlow và PyTorch khác nhau như thế nào?
- Overfitting và underfitting khác nhau như thế nào?

## [Bài tập](lab/README.md)

Trong bài thực hành này, bạn sẽ giải hai bài toán phân loại bằng mạng kết nối đầy đủ một lớp và nhiều lớp, sử dụng PyTorch hoặc TensorFlow.

* [Hướng dẫn](lab/README.md)
* [Notebook](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->