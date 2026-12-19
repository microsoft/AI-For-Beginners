# Nhận dạng thực thể có tên (NER)

Bài tập thực hành trong phòng thí nghiệm thuộc chương trình học [AI cho người mới bắt đầu](https://github.com/microsoft/ai-for-beginners).

## Nhiệm vụ

Trong bài thực hành này, bạn cần huấn luyện một mô hình nhận dạng thực thể có tên cho các thuật ngữ y khoa.

## Bộ dữ liệu

Để huấn luyện mô hình NER, chúng ta cần một bộ dữ liệu được gán nhãn phù hợp, chứa các thực thể y khoa. [bộ dữ liệu BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) chứa các thực thể bệnh và hóa chất đã được gán nhãn từ hơn 1500 bài báo. Bạn có thể tải bộ dữ liệu xuống sau khi đăng ký trên trang web của họ.

Bộ dữ liệu BC5CDR có dạng như sau:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

Trong bộ dữ liệu này, hai dòng đầu tiên là tiêu đề và phần tóm tắt của bài báo, sau đó là các thực thể riêng lẻ cùng vị trí bắt đầu và kết thúc trong khối tiêu đề+phần tóm tắt. Ngoài loại thực thể, bạn còn nhận được ID bản thể học của thực thể đó trong một bản thể y khoa nào đó.

Bạn sẽ cần viết một đoạn mã Python để chuyển đổi dữ liệu này sang mã hóa BIO.

## Mạng nơ-ron

Có thể thực hiện lần thử đầu tiên với NER bằng cách sử dụng mạng LSTM, như trong ví dụ bạn đã xem trong bài học. Tuy nhiên, trong các tác vụ NLP, [kiến trúc transformer](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), và cụ thể là [các mô hình ngôn ngữ BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) cho thấy kết quả tốt hơn nhiều. Các mô hình BERT được huấn luyện trước hiểu cấu trúc chung của ngôn ngữ và có thể được tinh chỉnh cho các tác vụ cụ thể với bộ dữ liệu và chi phí tính toán tương đối nhỏ.

Vì dự định áp dụng NER vào lĩnh vực y khoa, nên việc sử dụng mô hình BERT được huấn luyện trên các văn bản y khoa là hợp lý. Microsoft Research đã phát hành một mô hình được huấn luyện trước có tên là [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (trước đây có tên là *PubMedBERT*; xem [ấn phẩm](https://arxiv.org/abs/2007.15779)). Mô hình được huấn luyện trước từ đầu trên các phần tóm tắt từ kho lưu trữ [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

Tiêu chuẩn *trên thực tế* để huấn luyện các mô hình transformer là thư viện [Hugging Face Transformers](https://huggingface.co/) . Thư viện này cũng có kho lưu trữ các mô hình được huấn luyện trước do cộng đồng duy trì, trong đó có BiomedBERT. Để tải và sử dụng mô hình này, chúng ta chỉ cần vài dòng mã:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Điều này cung cấp cho chúng ta `model` chính mô hình đó, được xây dựng cho tác vụ phân loại token bằng cách sử dụng `classes` số lớp, cũng như `tokenizer` đối tượng có thể chia văn bản đầu vào thành các token. Bạn sẽ cần chuyển đổi bộ dữ liệu sang định dạng BIO, đồng thời lưu ý đến cách mã hóa token của BiomedBERT. Bạn có thể dùng [đoạn mã Python này](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) làm nguồn tham khảo.

## Điều cần ghi nhớ

Tác vụ này rất gần với một nhiệm vụ thực tế mà bạn có thể sẽ gặp phải nếu muốn khám phá sâu hơn những khối lượng lớn văn bản ngôn ngữ tự nhiên. Trong trường hợp của chúng ta, có thể áp dụng mô hình đã huấn luyện cho [bộ dữ liệu các bài báo liên quan đến COVID](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) và xem chúng ta có thể thu được những thông tin chuyên sâu nào. [Bài viết trên blog này](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) và [bài báo này](https://www.mdpi.com/2504-2289/6/1/4) mô tả nghiên cứu có thể thực hiện trên tập hợp bài báo này bằng cách sử dụng NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->