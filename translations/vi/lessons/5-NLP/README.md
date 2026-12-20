# Xử lý ngôn ngữ tự nhiên

![Tóm tắt các tác vụ NLP trong hình vẽ nguệch ngoạc](../../../../translated_images/vi/ai-nlp.b22dcb8ca4707cea.webp)

Trong phần này, chúng ta sẽ tập trung vào việc sử dụng Mạng nơ-ron để xử lý các tác vụ liên quan đến **Xử lý ngôn ngữ tự nhiên (NLP)**. Có nhiều bài toán NLP mà chúng ta muốn máy tính có thể giải quyết:

* **Phân loại văn bản** là một bài toán phân loại điển hình áp dụng cho các chuỗi văn bản. Ví dụ gồm phân loại email thành thư rác và không phải thư rác, hoặc phân loại bài viết theo các chủ đề như thể thao, kinh doanh, chính trị, v.v. Ngoài ra, khi phát triển chatbot, chúng ta thường cần hiểu người dùng muốn nói gì — trong trường hợp này, chúng ta đang xử lý bài toán **phân loại ý định**. Thông thường, bài toán phân loại ý định cần xử lý nhiều danh mục.
* **Phân tích cảm xúc** xác định cảm xúc trong văn bản. Đây có thể là một bài toán phân loại (ví dụ như tích cực hoặc tiêu cực) hoặc một bài toán hồi quy (dự đoán điểm số liên tục). Trong **phân tích cảm xúc dựa trên khía cạnh** (ABSA), chúng ta gán cảm xúc cho các khía cạnh khác nhau, ví dụ: *Ở nhà hàng này, tôi thích món ăn, nhưng bầu không khí thì thật tệ*.
* **Nhận dạng thực thể có tên** (NER) là bài toán trích xuất một số thực thể nhất định từ văn bản. Ví dụ, chúng ta có thể cần hiểu rằng trong cụm từ *Ngày mai tôi cần bay đến Paris* từ *ngày mai* chỉ NGÀY, còn *Paris* là ĐỊA ĐIỂM.  
* **Trích xuất từ khóa** tương tự như NER, nhưng chúng ta cần tự động trích xuất những từ quan trọng đối với ý nghĩa của câu mà không cần huấn luyện trước cho các loại thực thể cụ thể.
* **Phân cụm văn bản** có thể hữu ích khi muốn nhóm các câu tương tự lại với nhau, chẳng hạn như các yêu cầu giống nhau trong những cuộc trò chuyện với bộ phận hỗ trợ kỹ thuật.
* **Trả lời câu hỏi** là khả năng của một mô hình trả lời một câu hỏi cụ thể. Mô hình nhận một đoạn văn bản và một câu hỏi làm đầu vào, rồi cần đưa ra vị trí trong văn bản có chứa câu trả lời (hoặc đôi khi tạo ra nội dung câu trả lời).
* **Sinh văn bản** là khả năng của mô hình tạo ra văn bản mới. Có thể xem đây là bài toán phân loại dự đoán chữ cái tiếp theo/hoặc từ tiếp theo dựa trên một *đoạn văn bản gợi ý*. Các mô hình sinh văn bản tiên tiến, được gọi là mô hình ngôn ngữ lớn (họ GPT là một ví dụ, xem [bài học 20](./20-LangModels/README.md)), có thể giải quyết các tác vụ NLP khác như phân loại bằng một kỹ thuật gọi là [lập trình bằng lời nhắc](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) hoặc [thiết kế lời nhắc](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Tóm tắt văn bản** là kỹ thuật dùng khi muốn máy tính “đọc” một văn bản dài rồi tóm tắt thành vài câu.
* **Dịch máy** có thể được xem là sự kết hợp giữa việc hiểu văn bản bằng một ngôn ngữ và tạo văn bản bằng một ngôn ngữ khác.

Ban đầu, hầu hết các tác vụ NLP được giải quyết bằng những phương pháp truyền thống như ngữ pháp. Ví dụ, trong dịch máy, bộ phân tích cú pháp được dùng để chuyển câu ban đầu thành cây cú pháp, sau đó trích xuất các cấu trúc ngữ nghĩa cấp cao hơn để biểu diễn ý nghĩa của câu. Dựa trên ý nghĩa này và ngữ pháp của ngôn ngữ đích, hệ thống tạo ra kết quả. Ngày nay, mạng nơ-ron giải quyết nhiều tác vụ NLP hiệu quả hơn.

> Nhiều phương pháp NLP cổ điển được triển khai trong [Bộ công cụ xử lý ngôn ngữ tự nhiên (NLTK)](https://www.nltk.org) một thư viện Python. Có một [Sách NLTK](https://www.nltk.org/book/) tuyệt vời có sẵn trên mạng, hướng dẫn cách giải quyết các tác vụ NLP khác nhau bằng NLTK.

Trong khóa học này, chúng ta chủ yếu tập trung vào việc sử dụng Mạng nơ-ron cho NLP và sẽ dùng NLTK khi cần.

Chúng ta đã tìm hiểu cách dùng mạng nơ-ron để xử lý dữ liệu dạng bảng và hình ảnh. Điểm khác biệt chính giữa những loại dữ liệu đó với văn bản là văn bản là một chuỗi có độ dài thay đổi, trong khi kích thước đầu vào của hình ảnh được xác định trước. Mạng tích chập có thể trích xuất các mẫu từ dữ liệu đầu vào, nhưng các mẫu trong văn bản phức tạp hơn. Chẳng hạn, từ phủ định có thể cách chủ thể một số lượng từ bất kỳ (ví dụ *Tôi không thích cam*, so với *Tôi không thích những quả cam to, sặc sỡ và ngon lành đó*), và dù vậy, câu vẫn cần được hiểu như một mẫu duy nhất. Vì thế, để xử lý ngôn ngữ, chúng ta cần giới thiệu các loại mạng nơ-ron mới, chẳng hạn như *mạng hồi quy* và *transformer*.

## Cài đặt thư viện

Các yêu cầu của PyTorch (`requirements-pytorch.txt`) và các yêu cầu của TensorFlow (`requirements-tf.txt`) đã được cập nhật cho các notebook hiện tại. Cụ thể:

* Các notebook PyTorch không còn sử dụng `torchtext`, vốn có [quá trình phát triển đã dừng lại](https://docs.pytorch.org/text/stable/). Chúng tải dữ liệu và xây dựng từ vựng bằng `nlpdata.py` trợ giúp nhỏ trong thư mục của từng bài học, còn các vector GloVe trong notebook embedding được lấy từ `gensim.downloader`.
* Các notebook TensorFlow sử dụng Keras 3 với các phiên bản được ghim trong [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Tệp này không liệt kê Hugging Face Transformers: [Transformers v5 loại bỏ phần phụ trợ TensorFlow](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), vì vậy notebook transformer của TensorFlow tự xây dựng khối transformer và không tinh chỉnh các mô hình BERT của Hugging Face; hãy dùng notebook PyTorch cho việc đó.
* `tensorflow_text` không có gói cài đặt sẵn cho Windows, nên chỉ được cài đặt trên Linux và macOS. Không notebook TensorFlow nào cần đến nó.
* `tensorflow-datasets` nhập `importlib_resources` nhưng chỉ khai báo thư viện này cho Python phiên bản thấp hơn 3.9, vì vậy cả tệp này lẫn danh sách yêu cầu của khóa học đều liệt kê thư viện đó. Chúng cũng ghim PyArrow ở phiên bản 25.0.0 để duy trì khả năng tương thích với môi trường NumPy 1.26 của khóa học. Các yêu cầu ở thư mục gốc hiện sử dụng cùng dòng TensorFlow 2.21; các môi trường TensorFlow 2.17 cũ hơn có thể gặp xung đột protobuf (xem [troubleshoot.md](../../troubleshoot.md)).
* Notebook nhận dạng thực thể có tên bằng TensorFlow cần `ner_dataset.csv` tệp từ [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), bạn cần tải tệp này xuống thư mục notebook.

Hãy dùng một môi trường biệt lập và kiểm tra các phần phụ thuộc cho notebook bạn chọn. Hai framework có các yêu cầu riêng.

**ĐÃ KIỂM TRA ĐẦY ĐỦ:** Các yêu cầu TensorFlow hiện tại đã được cài đặt cùng với các yêu cầu của khóa học và Binder trong Docker Linux, trên Python 3.11.18 và 3.12.16, với NumPy 1.26.4 và SciPy 1.13.1. Từ thư mục gốc của kho mã, `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` đã vượt qua cả tám bước kiểm tra ngoại tuyến, bao gồm chuẩn bị tập dữ liệu, token hóa, huấn luyện và lưu mô hình.

**ĐÃ KIỂM TRA SƠ BỘ:** Các phiên bản trước của những yêu cầu này đã được cài đặt trên Python 3.13; sáu notebook TensorFlow Datasets và bảy notebook PyTorch đã chạy qua sáu ô mã đầu tiên.

**CHƯA CHẠY:** Các notebook NLP chưa được chạy lại đầy đủ trên ngăn xếp đã cập nhật. Một số notebook tải tập dữ liệu hoặc mô hình đã huấn luyện trước (notebook embedding tải xuống khoảng 1,7 GB), nên có thể cần nhiều dung lượng đĩa và kết nối mạng.

> Bạn có thể thử NLP với TensorFlow trên [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Ghi chú về mã trợ giúp PyTorch

Các hàm trợ giúp PyTorch dành chỉ mục 0 cho phần đệm và chỉ mục 1 cho các từ không xác định trong từ vựng của tập dữ liệu. Khi sử dụng từ vựng bên ngoài mà không có `<unk>`, hãy cung cấp một `unk` chỉ mục cho `encode` và đảm bảo mô hình có hàng embedding tương ứng. Loss của mỗi epoch được báo cáo dưới dạng trung bình có trọng số theo số mẫu của các loss vô hướng theo batch; các loss được cộng gộp được chia cho số lượng ví dụ.

## Cảnh báo về GPU

Trong phần này, ở một số ví dụ, chúng ta sẽ huấn luyện các mô hình khá lớn.
* **Sử dụng máy tính có GPU**: Bạn nên chạy notebook trên máy tính có GPU để giảm thời gian chờ khi làm việc với các mô hình lớn.
* **Giới hạn bộ nhớ GPU**: Chạy trên GPU có thể khiến bạn hết bộ nhớ GPU, đặc biệt là khi huấn luyện các mô hình lớn.
* **Mức sử dụng bộ nhớ GPU**: Lượng bộ nhớ GPU tiêu thụ trong quá trình huấn luyện phụ thuộc vào nhiều yếu tố, bao gồm kích thước minibatch.
* **Giảm kích thước minibatch**: Nếu gặp vấn đề về bộ nhớ GPU, hãy cân nhắc giảm kích thước minibatch trong mã để khắc phục.
* **Giải phóng bộ nhớ GPU của TensorFlow**: Các phiên bản TensorFlow cũ có thể không giải phóng bộ nhớ GPU đúng cách khi huấn luyện nhiều mô hình trong cùng một kernel Python. Để quản lý hiệu quả việc sử dụng bộ nhớ GPU, bạn có thể cấu hình TensorFlow chỉ cấp phát bộ nhớ GPU khi cần.
* **Thêm mã**: Để thiết lập TensorFlow chỉ tăng lượng bộ nhớ GPU được cấp phát khi cần, hãy thêm đoạn mã sau vào notebook:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Nếu bạn muốn tìm hiểu NLP theo góc nhìn của học máy cổ điển, hãy truy cập [bộ bài học này](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## Trong phần này
Trong phần này, chúng ta sẽ tìm hiểu về:

* [Biểu diễn văn bản dưới dạng tensor](13-TextRep/README.md)
* [Embedding từ](14-Embeddings/README.md)
* [Mô hình hóa ngôn ngữ](15-LanguageModeling/README.md)
* [Mạng nơ-ron hồi quy](16-RNN/README.md)
* [Mạng sinh](17-GenerativeNetworks/README.md)
* [Transformers](18-Transformers/README.md)
* [Nhận dạng thực thể có tên](19-NER/README.md)
* [Mô hình ngôn ngữ lớn được huấn luyện trước](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->