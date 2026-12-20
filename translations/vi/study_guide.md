# Hướng dẫn học tập

Hướng dẫn này giúp bạn lập kế hoạch học khóa học AI for Beginners. Hướng dẫn cho biết nên bắt đầu từ đâu, cần làm gì trong từng bài học, dự kiến dành bao lâu và làm thế nào để biết bạn đã sẵn sàng cho giai đoạn tiếp theo. Hướng dẫn không thay thế các bài học. Trang và sổ tay của từng bài học vẫn là nguồn thông tin chính xác nhất.

Kiểm tra liên kết: các liên kết trong hướng dẫn này đã được kiểm tra vào ngày 11 tháng 12 năm 2026.

Các trang liên quan: [README của khóa học](./README.md), [hướng dẫn khắc phục sự cố](./troubleshoot.md)và [hướng dẫn thiết lập](./lessons/0-course-setup/setup.md).

## Mục lục

- [Chọn lộ trình](#choose-your-path)
- [Trước khi bắt đầu](#before-you-begin)
- [Lộ trình học tập](#learning-path)
- [Mẹo học tập](#study-tips)
- [Tiếp tục học](#keep-learning)
- [Các vấn đề thường gặp](#common-problems)

## Chọn lộ trình

Chọn hàng mô tả đúng nhất về bạn. Bạn có thể đổi lộ trình bất cứ lúc nào.

| Nếu bạn... | Bắt đầu tại | Sau đó |
| -- | -- | -- |
| Chưa biết về AI | [Bài học 1](./lessons/1-Intro/README.md), rồi theo [Lộ trình học tập](#learning-path) theo thứ tự | Mỗi lần học một bài. Làm các bài trắc nghiệm và một sổ tay cho mỗi bài học. |
| Không có nhiều thời gian | Lộ trình [học nhanh](#fast-track) bên dưới | Quay lại sau để học những bài bạn đã bỏ qua. |
| Đã quen với học máy | [Đã biết ML?](#already-know-ml) bên dưới | Lướt qua những bài bạn đã biết. Dừng lại để làm các sổ tay còn mới với bạn. |
| Không có GPU hoặc tài khoản đám mây | [Không có GPU, không có tài khoản đám mây](#no-gpu-no-cloud-account) bên dưới | Bắt đầu trên máy tính cá nhân. Bạn không cần tài khoản để bắt đầu. |
| Chọn giữa TensorFlow và PyTorch | [TensorFlow hay PyTorch?](#tensorflow-or-pytorch) bên dưới | Chọn một framework và tiếp tục dùng framework đó. |
| Tò mò về các mô hình ngôn ngữ được lưu trữ | [Mô hình cục bộ hay được lưu trữ](#local-or-hosted-ai-models) bên dưới | Trước tiên, hoàn thành các bài học cốt lõi. Các mô hình được lưu trữ là tùy chọn. |

### Chưa biết về AI

1. Đọc phần [Trước khi bắt đầu](#before-you-begin) trong hướng dẫn này.
2. Phần khởi động tùy chọn: [các ví dụ dành cho người mới bắt đầu](./examples/README.md) là những chương trình ngắn, độc lập. Hãy xem trang đó để biết phiên bản Python cần dùng. Sổ tay của khóa học cần Python 3.11 hoặc 3.12.
3. Theo [Lộ trình học tập](#learning-path) bắt đầu từ Bài học 1. Khóa học được thiết kế kéo dài 12 tuần, với khoảng hai bài học mỗi tuần, nhưng bạn có thể học chậm hơn.

### Học nhanh

Lộ trình này giữ một mạch xuyên suốt khóa học: kiến thức cơ bản về mạng nơ-ron, thị giác, văn bản, mô hình ngôn ngữ và đạo đức. Lộ trình bỏ qua bài học về phương pháp ký hiệu, bài học tự xây dựng framework và các bài học thị giác về sau.

| Thứ tự | Bài học | Vì sao có trong lộ trình học nhanh |
| -- | -- | -- |
| 1 | [Bài học 1: Giới thiệu và lịch sử AI](./lessons/1-Intro/README.md) | Cung cấp thuật ngữ cho tất cả nội dung tiếp theo. |
| 2 | [Bài học 3: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Mô hình đầu tiên bạn có thể huấn luyện. |
| 3 | [Bài học 5: Giới thiệu về framework và hiện tượng quá khớp](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Giới thiệu framework bạn chọn và hiện tượng quá khớp. |
| 4 | [Bài học 7: Mạng nơ-ron tích chập](./lessons/4-ComputerVision/07-ConvNets/README.md) | Ý tưởng cốt lõi đằng sau các mô hình hình ảnh hiện đại. |
| 5 | [Bài học 8: Mạng được huấn luyện trước và học chuyển giao](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Tái sử dụng mô hình có sẵn là cách hầu hết các dự án bắt đầu. |
| 6 | [Bài học 13: Biểu diễn văn bản](./lessons/5-NLP/13-TextRep/README.md) | Cách chuyển văn bản thành số. |
| 7 | [Bài học 14: Embedding](./lessons/5-NLP/14-Embeddings/README.md) | Từ ngữ dưới dạng vectơ. |
| 8 | [Bài học 16: Mạng nơ-ron hồi tiếp](./lessons/5-NLP/16-RNN/README.md) | Mô hình dành cho dữ liệu chuỗi. |
| 9 | [Bài học 18: Transformer](./lessons/5-NLP/18-Transformers/README.md) | Kiến trúc đứng sau các mô hình ngôn ngữ hiện nay. |
| 10 | [Bài học 20: Mô hình ngôn ngữ lớn được huấn luyện trước](./lessons/5-NLP/20-LangModels/README.md) | Sử dụng mô hình ngôn ngữ được huấn luyện trước. |
| 11 | [Bài học 24: Đạo đức AI và AI có trách nhiệm](./lessons/7-Ethics/README.md) | Đừng bỏ qua bài này. |

Ước tính thời gian cho toàn bộ lộ trình: khoảng 12 đến 21 giờ, không tính các bài thực hành. Phần giải thích các ước tính nằm trong [Trước khi bắt đầu](#before-you-begin).

### Đã biết ML?

Bạn có thể bắt đầu khóa học từ giữa chừng. Các bài học dựa trên những ý tưởng trong Phần III (mạng nơ-ron), vì vậy hãy lướt qua Bài học 3 đến 5 trước. Bài học 5 giới thiệu các sổ tay framework, nhờ đó bạn có thể nhanh chóng làm quen với cách dùng TensorFlow hoặc PyTorch trong khóa học.

| Mục tiêu của bạn | Bắt đầu từ | Ghi chú |
| -- | -- | -- |
| Thị giác máy tính | [Bài học 7: Mạng nơ-ron tích chập](./lessons/4-ComputerVision/07-ConvNets/README.md) | Bài học 6 trình bày xử lý ảnh bằng OpenCV. Hãy học bài này nếu bạn chưa từng dùng OpenCV. |
| Xử lý ngôn ngữ tự nhiên | [Bài học 13: Biểu diễn văn bản](./lessons/5-NLP/13-TextRep/README.md) | Trước tiên, hãy đọc [README của phần NLP](./lessons/5-NLP/README.md) để xem các lưu ý về thư viện. |
| Mô hình ngôn ngữ | [Bài học 18: Transformer](./lessons/5-NLP/18-Transformers/README.md), rồi đến [Bài học 20](./lessons/5-NLP/20-LangModels/README.md) | Bài học 14 và Bài học 16 cung cấp kiến thức nền hữu ích. |
| Học tăng cường, thuật toán di truyền hoặc tác tử | [Phần VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Các bài học này phần lớn độc lập với những bài khác. |

### Không có GPU, không có tài khoản đám mây

Bạn có thể học toàn bộ khóa học trên máy tính của mình. Trang [Cách chạy mã](./lessons/0-course-setup/how-to-run.md) cho biết bạn có thể làm theo hướng dẫn mà không cần tài khoản Azure, gói đăng ký hay khóa API mô hình.

- Bắt đầu với các bài học đầu tiên. Chúng sử dụng những ví dụ nhỏ.
- Các bài học về thị giác và NLP về sau huấn luyện những mô hình lớn hơn. Nội dung bài học cho biết một số tác vụ "không thể dễ dàng giải quyết bằng CPU" (Bài học 8), và README của phần NLP khuyến nghị dùng GPU cho các mô hình lớn. Khi quá trình huấn luyện chậm, hãy dùng tùy chọn nhỏ hơn (xem [Mẹo học tập](#study-tips)) hoặc đọc kết quả đã lưu trong sổ tay thay vì chạy lại.
- Trên Windows gốc, TensorFlow 2.11 trở lên không hỗ trợ GPU CUDA. Trang hướng dẫn chạy mã gợi ý dùng WSL2, Linux hoặc chạy trên CPU.
- Binder chặn một số truy cập web, vì vậy các sổ tay tải tập dữ liệu hoặc mô hình có thể không chạy được ở đó.
- Có các tùy chọn GPU miễn phí, chẳng hạn như Google Colab, nhưng bạn không cần đến chúng để bắt đầu.

### TensorFlow hay PyTorch?

Hầu hết các bài học đều có phiên bản sổ tay cho cả hai framework. Bài học 5 cho biết bạn có thể chọn framework mình thích và chỉ làm theo các sổ tay tương ứng. Tuy vậy, hãy đọc kỹ ít nhất một phiên bản, vì sổ tay cũng trình bày lý thuyết.

| Bài học | Có những gì |
| -- | -- |
| 2, 3, 4, 6, 21 | Không có phân chia giữa PyTorch và TensorFlow. Các sổ tay này không nhập cả hai framework. |
| 5 | PyTorch, TensorFlow với Keras (cấp thấp)và Keras (cấp cao). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Một sổ tay PyTorch và một sổ tay TensorFlow. |
| 8 | Học chuyển giao với PyTorch và TensorFlow. Sổ tay "Adversarial Cat" chỉ dùng TensorFlow. |
| 11 | Hai sổ tay dạy những nội dung khác nhau. Sổ tay TensorFlow trình bày cách tiếp cận ngây thơ dựa trên ô lưới và hồi quy hộp giới hạn bằng Keras. Sổ tay PyTorch xây dựng IoU, triệt tiêu không cực đại và Average Precision, đồng thời chạy một bộ phát hiện được huấn luyện trước. Hãy đọc cả hai. |
| 19 | Chỉ dùng TensorFlow. |
| 20 | Chỉ dùng PyTorch. |
| 23, 24 | Không dùng framework. Bài học 23 sử dụng NetLogo. Bài học 24 là bài đọc. |

Hãy xem trang bài học trước khi cài đặt bất cứ thứ gì. Ví dụ, các bài học NLP có một tệp requirements cho sổ tay PyTorch và một tệp khác cho sổ tay TensorFlow; sổ tay nhận dạng thực thể có tên của TensorFlow cần tập dữ liệu được tải xuống từ Kaggle trước.

### Mô hình AI cục bộ hay được lưu trữ

Phần này tương ứng với mục "Chọn lộ trình của bạn" trong [README của khóa học](./README.md).

| | Lộ trình cục bộ (bắt đầu tại đây) | Lộ trình được lưu trữ (tùy chọn) |
| -- | -- | -- |
| Nơi mô hình chạy | Trên máy tính của bạn | Trong dự án Microsoft Foundry của riêng bạn |
| Bạn cần gì | Không cần tài khoản Azure, gói đăng ký hay khóa API | Gói đăng ký Azure và đăng nhập bằng Microsoft Entra ID |
| Chi phí | Phần cứng của bạn | Có thể phát sinh phí sử dụng |
| Ai quản lý mô hình | Bạn | Dịch vụ. Dịch vụ ngừng cung cấp mô hình theo lịch đã công bố. |

Các bài học cốt lõi không cần lộ trình được lưu trữ. Sổ tay ví dụ trong Bài học 20 chạy mô hình cục bộ. Các bài học về mô hình được lưu trữ là tùy chọn: [bài thực hành về mô hình hình ảnh MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) cần tài khoản Azure, tính phí theo từng hình ảnh và chưa được kiểm thử với dịch vụ đang hoạt động. Nếu thử mô hình được lưu trữ, trước tiên hãy kiểm tra [lịch ngừng cung cấp](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) và xem bài học để biết mô hình hiện tại.

## Trước khi bắt đầu

### Những điều bạn cần biết

- **Kiến thức cơ bản về Python.** Bạn cần có khả năng đọc các tập lệnh ngắn: biến, vòng lặp, hàm, danh sách. Bạn không cần phải là chuyên gia.
- **Toán học ở cấp phổ thông.** Chỉ cần biết số trung bình, xác suất đơn giản và khái niệm đồ thị là đủ để bắt đầu. Các bài học sẽ giải thích những nội dung còn lại trong quá trình học, bao gồm cả gradient descent.
- **Ham tìm hiểu.** Bạn sẽ thay đổi mã và xem điều gì xảy ra.

Khóa học không dạy toán nâng cao. README có gợi ý sách giáo khoa về nội dung đó.

### Thiết lập máy tính

1. Đọc [Bắt đầu với chương trình học này](./lessons/0-course-setup/setup.md).
2. Làm theo hướng dẫn [Cách chạy mã](./lessons/0-course-setup/how-to-run.md). Lộ trình cục bộ dùng miniconda và một môi trường có tên `ai4beg`.
3. Dùng Python 3.11 hoặc 3.12. Theo [hướng dẫn khắc phục sự cố](./troubleshoot.md) , các phiên bản Keras, TensorFlow và Gensim được ghim không cài đặt được trên các bản Python cũ hơn hoặc mới hơn.
4. Hãy để các phần phụ thuộc không tương thích của bài học trong những môi trường riêng, như trang hướng dẫn chạy mã khuyến nghị.

Nếu chưa muốn cài đặt gì, bạn có thể đọc các bài học trên GitHub và xem kết quả đã lưu trong sổ tay.

### Ý nghĩa của các cấp độ trong hướng dẫn này

Các bài học không tự gắn nhãn cấp độ. Hướng dẫn này dùng ba nhãn để hỗ trợ lập kế hoạch:

| Nhãn | Ý nghĩa |
| -- | -- |
| Mới bắt đầu | Chủ yếu là đọc và chỉnh sửa những đoạn mã nhỏ. Chạy nhanh trên máy tính xách tay. |
| Trung cấp | Bạn huấn luyện mô hình hoặc làm việc với tập dữ liệu lớn hơn. Dự kiến sẽ phải chờ. |
| Nâng cao | Cần thêm thư viện, tải xuống lượng dữ liệu lớn hoặc dùng GPU sẽ rất hữu ích. |

### Về ước tính thời gian

Tất cả thời gian trong hướng dẫn này đều là ước tính để lập kế hoạch, không phải cam kết. Đây là các khoảng thời gian dựa trên lượng bài đọc và số sổ tay của mỗi bài học. Ước tính giả định rằng bạn:

- Đọc trang bài học và làm các bài trắc nghiệm: 20 đến 40 phút.
- Thực hành với một sổ tay: 45 đến 90 phút.
- Bài thực hành: cộng thêm 1 đến 3 giờ.

Không tính thời gian thiết lập, tải tập dữ liệu và mô hình xuống, cũng như các lượt huấn luyện kéo dài. Thời gian của bạn phụ thuộc vào phần cứng.

### Bài trắc nghiệm

Mỗi bài học có một bài trắc nghiệm trước bài giảng và một bài sau bài giảng. Đây là những bài ít áp lực. Bài trắc nghiệm đầu giúp bạn chuẩn bị cho chủ đề, còn bài thứ hai giúp bạn ghi nhớ. Tất cả bài trắc nghiệm đều có trong [ứng dụng trắc nghiệm trực tuyến](https://ff-quizzes.netlify.app/)và mỗi bài học đều liên kết đến ứng dụng riêng. Bạn cũng có thể chạy ứng dụng trắc nghiệm cục bộ từ `etc/quiz-app` thư mục, như [README của khóa học](./README.md#quizzes) giải thích.

### Những khoản có thể tốn tiền

- Khóa học cốt lõi trên máy tính của bạn không cần dịch vụ trả phí.
- Các lộ trình dùng mô hình được lưu trữ là tùy chọn và có thể tính phí vào gói đăng ký Azure của bạn. Bài thực hành hình ảnh MAI tính phí theo từng hình ảnh.
- Máy GPU trên đám mây (ví dụ: máy ảo Azure) cũng có thể tính phí. Hãy kiểm tra giá và tắt máy khi hoàn tất.

## Lộ trình học tập

Lộ trình đi theo các phần của khóa học. Trong mỗi bảng, mục "Thực hiện" liệt kê các hoạt động trong thư mục bài học. Các mục được đánh dấu **Tùy chọn** hoặc **Nâng cao** có thể bỏ qua.

Với mỗi bài học, quy trình trong [các bước tự học](./lessons/0-course-setup/setup.md) đều rất hữu ích:

1. Làm bài kiểm tra trước bài học.
2. Đọc trang bài học.
3. Chạy notebook và thử thử thách trong đó.
4. Làm bài kiểm tra sau bài học.
5. Thực hiện bài thực hành hoặc bài tập, nếu có.

### Giai đoạn 1: Nền tảng (Bài học 1 và 2)

**Mục tiêu:** Hiểu AI là gì, quá trình phát triển của AI và cách AI ký hiệu biểu diễn tri thức.

**Điều kiện cần:** Không cần thiết lập gì để đọc Bài học 1. Bài học 2 có notebook, vì vậy hãy hoàn tất [khâu thiết lập](#set-up-your-computer) trước.

| Thứ tự | Bài học | Nội dung cần thực hiện | Framework | Thời gian ước tính |
| -- | -- | -- | -- | -- |
| 1 | [Giới thiệu và lịch sử AI](./lessons/1-Intro/README.md) | Bài kiểm tra, đọc bài, thử thách. Bài tập (không bắt buộc): [Game Jam](./lessons/1-Intro/assignment.md), một bài luận ngắn. | Không có | 20 đến 40 phút, cộng khoảng 1 giờ cho bài luận |
| 2 | [Biểu diễn tri thức và hệ chuyên gia](./lessons/2-Symbolic/README.md) | Bài kiểm tra, đọc bài. Notebook: [Động vật](./lessons/2-Symbolic/Animals.ipynb) (hệ chuyên gia), [Bản thể luận gia đình](./lessons/2-Symbolic/FamilyOntology.ipynb), [Đồ thị khái niệm](./lessons/2-Symbolic/MSConceptGraph.ipynb). Bài tập (không bắt buộc): [Xây dựng một bản thể luận](./lessons/2-Symbolic/assignment.md). | Không có | 2 đến 4 giờ cho cả ba notebook |

**Điểm kiểm tra.** Bạn đã sẵn sàng học tiếp khi có thể:

- Giải thích sự khác nhau giữa AI yếu và AI mạnh, đồng thời mô tả Phép thử Turing.
- Phân biệt cách tiếp cận từ trên xuống với cách tiếp cận từ dưới lên trong AI.
- Giải thích sự khác nhau giữa suy luận tiến và suy luận lùi trong hệ chuyên gia.
- Mô tả bản thể luận là gì và đưa ra một ví dụ nhỏ.

### Giai đoạn 2: Mạng nơ-ron (Bài học 3 đến 5)

**Mục tiêu:** Tự xây dựng một mạng nơ-ron, sau đó tìm hiểu cách framework giúp việc này dễ dàng hơn. Học cách nhận biết hiện tượng quá khớp.

**Điều kiện cần:** Python và Jupyter hoạt động trên máy tính của bạn. Hãy chọn TensorFlow hoặc PyTorch ngay bây giờ.

| Thứ tự | Bài học | Nội dung cần thực hiện | Framework | Thời gian ước tính |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Bài kiểm tra, đọc bài, [notebook Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Bài thực hành: [phân loại đa lớp](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Một notebook | 1 đến 2 giờ, bài thực hành thêm 1 đến 3 giờ |
| 4 | [Perceptron nhiều lớp và tạo framework của riêng chúng ta](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Bài kiểm tra, đọc bài, [notebook OwnFramework](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Bài thực hành: [MNIST với framework của riêng bạn](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Một notebook | 1 đến 2 giờ, bài thực hành thêm 1 đến 3 giờ |
| 5 | [Giới thiệu về framework và hiện tượng quá khớp](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Bài kiểm tra, đọc bài. Chọn một trong số: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow với Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), hoặc [Keras (cấp cao)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Bài thực hành: [phân loại bằng PyTorch hoặc TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5 đến 3 giờ, bài thực hành thêm 1 đến 3 giờ |

Phần [tổng quan](./lessons/3-NeuralNetworks/README.md) giới thiệu mô hình nơ-ron. Nếu muốn học nhanh, Bài học 5 cho biết bạn có thể bỏ qua các notebook cấp thấp và chuyển thẳng đến notebook cấp cao.

**Điểm kiểm tra.** Bạn đã sẵn sàng học tiếp khi có thể:

- Mô tả một nơ-ron nhân tạo gồm đầu vào, trọng số và hàm kích hoạt.
- Giải thích bằng lời của bạn cách hoạt động của phương pháp giảm độ dốc và lan truyền ngược.
- Huấn luyện một mô hình trên các chữ số MNIST và báo cáo độ chính xác của mô hình.
- Nêu cách phát hiện hiện tượng quá khớp và kể tên một cách giảm thiểu hiện tượng này.

### Giai đoạn 3: Thị giác máy tính (Bài học 6 đến 12, cùng nội dung bổ sung)

**Mục tiêu:** Làm việc với hình ảnh: xử lý, phân loại, tạo ảnh, tìm đối tượng và gán nhãn điểm ảnh.

**Điều kiện cần:** Nắm vững các nội dung trong điểm kiểm tra Giai đoạn 2. Một số notebook ở đây tải xuống tập dữ liệu hoặc mô hình đã huấn luyện trước.

| Thứ tự | Bài học | Nội dung cần thực hiện | Framework | Thời gian ước tính |
| -- | -- | -- | -- | -- |
| 6 | [Giới thiệu về thị giác máy tính. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [Notebook OpenCV](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Bài thực hành: [phát hiện chuyển động bằng luồng quang học](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 đến 2 giờ, bài thực hành thêm 1 đến 3 giờ |
| 7 | [Mạng nơ-ron tích chập](./lessons/4-ComputerVision/07-ConvNets/README.md) | Một notebook: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) hoặc [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Bài đọc: [các kiến trúc CNN](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Bài thực hành: [khuôn mặt thú cưng](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 đến 2 giờ, bài thực hành thêm 1 đến 3 giờ |
| 8 | [Mạng đã huấn luyện trước và học chuyển giao](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Một notebook: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) hoặc [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Bài đọc: [Thủ thuật huấn luyện](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Nội dung bổ sung: [Mèo đối kháng](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Bài thực hành: [thú cưng Oxford](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5 đến 3 giờ, bài thực hành thêm 1 đến 3 giờ |
| 9 | [Bộ tự mã hóa và VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Một notebook: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) hoặc [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Bài tập là nhiệm vụ ở cuối notebook TensorFlow. | PyTorch, TensorFlow | 1 đến 2 giờ |
| 10 | [Mạng đối sinh tạo và chuyển đổi phong cách](./lessons/4-ComputerVision/10-GANs/README.md) | Một notebook: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) hoặc [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Không bắt buộc: [Chuyển đổi phong cách](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5 đến 3 giờ |
| 11 | [Phát hiện đối tượng](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Hai notebook hướng dẫn những nội dung khác nhau: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) và [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Bài thực hành: [phát hiện đầu](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 đến 2 giờ cho mỗi notebook, bài thực hành thêm 1 đến 3 giờ |
| 12 | [Phân đoạn ngữ nghĩa. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Một notebook: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) hoặc [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Bài thực hành: [phân đoạn cơ thể](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), cần tải tập dữ liệu thủ công từ Kaggle. | PyTorch, TensorFlow | 1 đến 2 giờ, bài thực hành thêm 1 đến 3 giờ |
| Không bắt buộc | [Tạo và chỉnh sửa hình ảnh bằng mô hình hình ảnh MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [Notebook MAI](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Được lưu trữ, cần tài khoản Azure, tính phí cho mỗi hình ảnh, chưa được xác thực trực tiếp. Xem bài học để biết mô hình hiện tại. | Mô hình được lưu trữ | 1 đến 2 giờ, cộng thời gian thiết lập Azure |
| Bổ sung | [Mạng đa phương thức, CLIP và VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [Notebook CLIP](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Xem bài học | 1 đến 2 giờ |

Lưu ý cho giai đoạn này:

- Bài học 15 cũng hướng dẫn [huấn luyện Word2Vec và FastText bằng Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Bài học này huấn luyện các vector của riêng bạn và so sánh chúng trong một bộ phân loại tin tức. Hãy sử dụng [các tệp yêu cầu riêng](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) với Python 3.11 hoặc 3.12.
- Tệp [README của Bài học 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) cho biết phần VAE trong notebook TensorFlow sử dụng các API cũ mà Keras 3 không hỗ trợ, đồng thời giới thiệu một ví dụ Keras thay thế.
- Tệp [README của Bài học 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) đánh dấu các bài viết về YOLO là tài liệu lịch sử. Hãy đọc để tìm hiểu các ý tưởng.
- Bài thực hành MAI tạo và chỉnh sửa hình ảnh. Bài này không phân loại hay phát hiện đối tượng, vì vậy không thay thế các Bài học 7 đến 12.

**Điểm kiểm tra.** Bạn đã sẵn sàng học tiếp khi có thể:

- Tải một hình ảnh bằng OpenCV và áp dụng một bộ lọc hoặc phép xử lý đơn giản.
- Giải thích tác dụng của các bộ lọc trong mạng tích chập và kiến trúc kim tự tháp là gì.
- Mô tả học chuyển giao và sử dụng mạng đã huấn luyện trước làm bộ trích xuất đặc trưng.
- Giải thích cách bộ sinh và bộ phân biệt được huấn luyện đối kháng với nhau.
- Định nghĩa IoU và loại bỏ phi cực đại, đồng thời nêu phần phân đoạn bổ sung điều gì cho việc phát hiện.

### Giai đoạn 4: Xử lý ngôn ngữ tự nhiên (Bài học 13 đến 20)

**Mục tiêu:** Chuyển văn bản thành số, tìm hiểu các embedding từ, rồi chuyển từ mạng hồi quy sang transformer và mô hình ngôn ngữ.

**Điều kiện cần:** Đọc [tệp README của phần NLP](./lessons/5-NLP/README.md) trước khi cài đặt bất cứ thứ gì. Tệp này giải thích các lưu ý về thư viện và mẹo sử dụng bộ nhớ GPU. Tệp cũng cho biết các tệp yêu cầu của bài học đã lỗi thời và không nên cài đặt nguyên trạng.

| Thứ tự | Bài học | Nội dung cần thực hiện | Framework | Thời gian ước tính |
| -- | -- | -- | -- | -- |
| 13 | [Biểu diễn văn bản. BoW và TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Một notebook: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) hoặc [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Bài tập: [notebook](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 đến 2 giờ |
| 14 | [Embedding. Word2Vec và GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Một notebook: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) hoặc [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Bài tập: [notebook](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 đến 2 giờ |
| 15 | [Mô hình hóa ngôn ngữ](./lessons/5-NLP/15-LanguageModeling/README.md) | Một notebook CBoW: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) hoặc [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Bài thực hành: [huấn luyện mô hình skip-gram](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 đến 2 giờ, bài thực hành thêm 1 đến 3 giờ |
| 16 | [Mạng nơ-ron hồi quy](./lessons/5-NLP/16-RNN/README.md) | Một notebook: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) hoặc [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Bài tập: [notebook](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 đến 2 giờ |
| 17 | [Mạng hồi quy sinh](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Một notebook: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) hoặc [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Bài thực hành: [tạo văn bản ở cấp độ từ](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 đến 2 giờ, bài thực hành thêm 1 đến 3 giờ |
| 18 | [Transformer và BERT](./lessons/5-NLP/18-Transformers/README.md) | Một notebook: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) hoặc [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Bài tập: [xem bài học](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 đến 2 giờ |
| 19 | [Nhận dạng thực thể có tên](./lessons/5-NLP/19-NER/README.md) | [Notebook NER](./lessons/5-NLP/19-NER/NER-TF.ipynb). Bài thực hành: [thực thể y khoa](./lessons/5-NLP/19-NER/lab/README.md), cần tải tập dữ liệu sau khi đăng ký. | Chỉ TensorFlow | 1 đến 2 giờ, bài thực hành thêm 1 đến 3 giờ |
| 20 | [Mô hình ngôn ngữ lớn đã huấn luyện trước](./lessons/5-NLP/20-LangModels/README.md) | [Notebook GPT](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Notebook chạy mô hình cục bộ. Cách dùng dịch vụ lưu trữ trong bài học là không bắt buộc. | Chỉ PyTorch | 1 đến 2 giờ |

Lưu ý cho giai đoạn này:

- Bài học 20 nêu tên một số mô hình như những dấu mốc lịch sử. Chúng cho thấy lĩnh vực này đã phát triển ra sao. Để tìm hiểu một mô hình hiện được lưu trữ, hãy xem bài học và lịch ngừng hỗ trợ được liên kết trong đó.
- README của phần NLP khuyến nghị dùng GPU cho các mô hình lớn và đưa ra mẹo xử lý vấn đề bộ nhớ GPU.

**Tổng kết.** Bạn đã sẵn sàng tiếp tục khi có thể:

- Chuyển một câu thành vector túi từ hoặc TF-IDF và giải thích vì sao TF-IDF giảm trọng số của những từ phổ biến.
- Giải thích embedding từ là gì và sử dụng embedding được huấn luyện trước.
- Mô tả cách một ô hồi quy và LSTM ghi nhớ các từ xuất hiện trước đó.
- Giải thích khái quát self-attention và nêu điểm khác nhau giữa BERT với mạng hồi quy.
- Nêu perplexity đo lường điều gì và sự khác biệt giữa mô hình chạy cục bộ với mô hình được lưu trữ.

### Giai đoạn 5: Các kỹ thuật khác (Bài học 21 đến 23)

**Mục tiêu:** Tìm hiểu các phương pháp nằm ngoài xu hướng chính của mạng nơ-ron: tiến hóa, học dựa trên phần thưởng và nhóm tác tử.

**Kiến thức nền:** Bài học 21 và 23 cần rất ít kiến thức từ các giai đoạn trước. Bài học 22 dựa trên các bài học về mạng nơ-ron.

| Thứ tự | Bài học | Thực hành | Framework | Thời gian ước tính |
| -- | -- | -- | -- | -- |
| 21 | [Thuật toán di truyền](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Notebook về di truyền](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Bài tập: [Phương trình Diophantine](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Một notebook | 1 đến 2 giờ |
| 22 | [Học tăng cường sâu](./lessons/6-Other/22-DeepRL/README.md) | Một notebook CartPole: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) hoặc [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Thực hành: [huấn luyện Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5 đến 3 giờ, phần thực hành thêm 1 đến 3 giờ |
| 23 | [Hệ thống đa tác tử](./lessons/6-Other/23-MultiagentSystems/README.md) | Đọc tài liệu và các mô hình NetLogo. Bài tập: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Không có | 1 đến 2 giờ |

Bài học 22 sử dụng Gymnasium. Sau khi thử một notebook về policy gradient hoặc actor-critic, hãy so sánh với [Deep Q-Networks trong PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), phương pháp học giá trị của từng hành động. Hãy dành thêm thời gian cho 400 lượt huấn luyện. Việc hiển thị môi trường trên màn hình cần thêm thư viện và màn hình. Kết quả từ một lần chạy với seed cố định không chứng minh được độ tin cậy qua nhiều lần chạy.

**Tổng kết.** Bạn đã sẵn sàng tiếp tục khi có thể:

- Mô tả các bước của thuật toán di truyền: quần thể, chọn lọc, lai ghép và đột biến.
- Giải thích bằng lời của bạn policy và reward trong học tăng cường là gì.
- Chạy một môi trường Gymnasium và mô tả tác tử quan sát và hành động như thế nào.
- Mô tả mô hình NetLogo mô phỏng điều gì và các giới hạn của nó.

### Giai đoạn 6: Đạo đức (Bài học 24)

**Mục tiêu:** Tìm hiểu các nguyên tắc AI có trách nhiệm và lý do chúng quan trọng đối với những gì bạn xây dựng.

**Kiến thức nền:** Nội dung bài học cho biết đến thời điểm này bạn gần hoàn thành khóa học, vì vậy bài học này phù hợp nhất để học sau cùng. Bạn có thể đọc sớm hơn nếu muốn.

| Thứ tự | Bài học | Thực hành | Framework | Thời gian ước tính |
| -- | -- | -- | -- | -- |
| 24 | [Đạo đức AI và AI có trách nhiệm](./lessons/7-Ethics/README.md) | Các bài trắc nghiệm, nội dung đọc và lộ trình Microsoft Learn được liên kết để tự học. | Không có | 20 đến 40 phút |

**Tổng kết.** Bạn đã sẵn sàng hoàn thành khóa học khi có thể:

- Kể tên sáu nguyên tắc AI có trách nhiệm trong bài học và đưa ra ví dụ cho từng nguyên tắc.
- Giải thích vì sao chỉ cân bằng dữ liệu không đảm bảo tính công bằng.
- Kể tên hai công cụ trong Responsible AI Toolbox.

## Mẹo học tập

1. **Khởi động lại và chạy tất cả.** Trước khi tin tưởng vào một notebook, hãy khởi động lại kernel và chạy mọi ô từ đầu. Trang hướng dẫn cách chạy khuyến nghị làm vậy, vì kết quả cũ không cho biết mã hiện tại có hoạt động hay không.
2. **Mỗi lần chỉ thay đổi một thứ.** Nhiều notebook có bài tập yêu cầu bạn điều chỉnh mã. Hãy thay đổi một thiết lập, chạy lại và ghi chú điều gì đã thay đổi.
3. **Ghi nhật ký học tập.** Sau mỗi bài học, hãy viết ba dòng: bạn đã học được gì, điều gì khiến bạn bối rối, bạn muốn thử gì tiếp theo.
4. **Làm các bài trắc nghiệm.** Bài trắc nghiệm đầu tiên cho bạn biết cần chú ý điều gì. Bài thứ hai cho thấy bạn đã ghi nhớ được những gì.
5. **Chọn một framework.** Các bài học cho biết bạn có thể theo học với một framework. Chuyển đổi giữa chừng khiến việc so sánh trở nên khó khăn.
6. **Dùng tùy chọn nhỏ hơn khi huấn luyện chậm.** Hướng dẫn khắc phục sự cố gợi ý dùng dữ liệu mẫu, còn README của NLP gợi ý giảm kích thước minibatch khi hết bộ nhớ. Nếu không thể chờ, hãy đọc các kết quả đã lưu trong notebook.
7. **Đọc trước khi chạy.** Xem lại mã trước khi chạy và không tải notebook hay tệp mô hình từ những nguồn bạn không tin tưởng.
8. **Tách riêng các môi trường.** Nếu bài học cần phiên bản thư viện khác, hãy tạo môi trường mới. Đừng nâng cấp mọi thứ trong môi trường của khóa học.

## Tiếp tục học

### Microsoft Learn

README của khóa học liên kết đến các mô-đun và bộ sưu tập sau:

- [Bộ sưu tập Microsoft Learn dành cho khóa học này](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Giới thiệu về thị giác máy tính với TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Giới thiệu về xử lý ngôn ngữ tự nhiên với TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Áp dụng các nguyên tắc và thực hành AI có trách nhiệm](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Bắt đầu với các ứng dụng và tác tử AI trên Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Phát triển ứng dụng AI tạo sinh trong Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Các chương trình học khác

README của khóa học liệt kê các khóa học liên quan của cùng nhóm. Đây là những bước tiếp theo phù hợp:

| Nếu bạn muốn tìm hiểu về... | Hãy thử |
| -- | -- |
| Học máy cổ điển | [Học máy cho người mới bắt đầu](https://aka.ms/ml-beginners) |
| Làm việc với dữ liệu | [Khoa học dữ liệu cho người mới bắt đầu](https://aka.ms/datascience-beginners) |
| Ứng dụng AI tạo sinh | [AI tạo sinh cho người mới bắt đầu](https://github.com/microsoft/generative-ai-for-beginners) |
| Tác tử | [Tác tử AI cho người mới bắt đầu](https://github.com/microsoft/ai-agents-for-beginners) |
| Model Context Protocol | [MCP cho người mới bắt đầu](https://github.com/microsoft/mcp-for-beginners) |

Xem phần "Các chương trình học khác" trong [README của khóa học](./README.md) để xem danh sách đầy đủ.

### Cộng đồng

- Tham gia [máy chủ Discord Microsoft Foundry](https://discord.gg/nTYy5BXMWG) để gặp gỡ những người học khác.
- Đặt câu hỏi về sản phẩm trong [Diễn đàn nhà phát triển Microsoft Foundry](https://aka.ms/foundry/forum).
- Tham gia [các cuộc thảo luận về khóa học](https://github.com/microsoft/AI-For-Beginners/discussions) hoặc [tạo một issue](https://github.com/microsoft/AI-For-Beginners/issues) nếu bạn phát hiện lỗi.

## Sự cố thường gặp

Các mục này có trong [hướng dẫn khắc phục sự cố](./troubleshoot.md). Hãy bắt đầu từ đó để xem các bước xử lý.

| Nếu bạn gặp... | Hãy đọc |
| -- | -- |
| `ModuleNotFoundError` lỗi hoặc lỗi import, hoặc phiên bản Python không đúng | Sự cố môi trường Python (mục 2) |
| `jupyter: command not found` | Chưa cài đặt Jupyter (mục 3) |
| Xung đột phiên bản hoặc cảnh báo về các gói không tương thích | Xung đột phiên bản dependency (mục 4) |
| Thiếu cấu hình hoặc `KeyError` cho một thiết lập | Chưa thiết lập biến môi trường (mục 5) |
| Notebook không mở được | Notebook không mở hoặc chạy được (mục 6) |
| Kernel gặp sự cố hoặc khởi động lại, hoặc bạn hết bộ nhớ | Kernel gặp sự cố hoặc bị treo (mục 7) |
| Notebook chạy chậm | Notebook chạy chậm (mục 8) |
| Không thể clone | Kho lưu trữ không clone đúng cách (mục 1) |

Vẫn chưa giải quyết được? Trước tiên, hãy tìm trong [các issue hiện có](https://github.com/microsoft/AI-For-Beginners/issues) rồi tạo issue mới kèm tên bài học và toàn bộ thông báo lỗi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->