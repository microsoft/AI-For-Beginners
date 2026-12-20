# Nhận dạng thực thể có tên

Cho đến nay, chúng ta chủ yếu tập trung vào một tác vụ NLP — phân loại. Tuy nhiên, còn có những tác vụ NLP khác có thể được thực hiện bằng mạng nơ-ron. Một trong số đó là **[Nhận dạng thực thể có tên](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), tác vụ nhận diện các thực thể cụ thể trong văn bản, chẳng hạn như địa điểm, tên người, khoảng thời gian ngày giờ, công thức hóa học, v.v.

## [Câu đố trước bài học](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Ví dụ về cách sử dụng NER

Giả sử bạn muốn phát triển một chatbot xử lý ngôn ngữ tự nhiên, tương tự như trợ lý giọng nói Amazon Alexa. Các chatbot thông minh hoạt động bằng cách *hiểu* người dùng muốn gì thông qua việc phân loại văn bản của câu đầu vào. Kết quả của phép phân loại này được gọi là **ý định**, để xác định chatbot nên làm gì.

<img alt="Bot NER" src="../../../../../translated_images/vi/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Hình ảnh do tác giả tạo

Tuy nhiên, người dùng có thể cung cấp một số tham số trong câu nói. Ví dụ, khi hỏi về thời tiết, họ có thể nêu địa điểm hoặc ngày tháng. Bot cần hiểu được những thực thể đó và điền các giá trị tham số tương ứng trước khi thực hiện hành động. Đây chính là lúc NER phát huy tác dụng.

> ✅ Một ví dụ khác là [phân tích các bài báo y học khoa học](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Một trong những điều chính chúng ta cần tìm là các thuật ngữ y khoa cụ thể, chẳng hạn như bệnh tật và dược chất. Có thể trích xuất một số ít bệnh bằng cách tìm chuỗi con, nhưng các thực thể phức tạp hơn, chẳng hạn như hợp chất hóa học và tên thuốc, đòi hỏi một cách tiếp cận phức tạp hơn.

## NER dưới dạng phân loại token

Các mô hình NER về bản chất là **mô hình phân loại token**, vì với mỗi token đầu vào, chúng ta cần xác định nó có thuộc về một thực thể hay không; nếu có thì thuộc lớp thực thể nào.

Xét tiêu đề bài báo sau:

**Tricuspid valve regurgitation** và **lithium carbonate** **toxicity** ở trẻ sơ sinh.

Các thực thể ở đây là:

* Tricuspid valve regurgitation là một bệnh (`DIS`)
* Lithium carbonate là một chất hóa học (`CHEM`)
* Toxicity cũng là một bệnh (`DIS`)

Lưu ý rằng một thực thể có thể trải dài qua nhiều token. Và như trong trường hợp này, chúng ta cần phân biệt hai thực thể liền kề nhau. Vì vậy, thường dùng hai lớp cho mỗi thực thể — một lớp chỉ token đầu tiên của thực thể (thường dùng `B-` tiền tố để chỉ, chẳng hạn như **b**ắt đầu), và lớp còn lại chỉ phần tiếp nối của thực thể (`I-`, chẳng hạn như **i**token bên trong). Chúng ta cũng dùng `O` làm lớp đại diện cho tất cả **c**ác token khác. Cách gán nhãn token này được gọi là [gán nhãn BIO](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (hoặc IOB). Sau khi gán nhãn, tiêu đề của chúng ta sẽ trông như sau:

Token | Nhãn
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### Đọc và ghi các nhãn BIO

Tiền tố `B-` giúp chúng ta tách hai thực thể cùng loại nằm cạnh nhau, vì một `B-` nhãn luôn bắt đầu một thực thể mới. Hãy xem ví dụ tổng quát với các thực thể người (`PER`), tổ chức (`ORG`) và địa điểm (`LOC`) :

Token | Nhãn | Chú thích
------|-----|--------
Angela | B-PER | một thực thể người mới bắt đầu tại đây
Merkel | I-PER | ...và tiếp tục
visited | O | không thuộc thực thể nào
the | O |
United | B-ORG | một tổ chức mới bắt đầu tại đây
Nations | I-ORG | ...và tiếp tục
in | O |
New | B-LOC | một địa điểm mới bắt đầu tại đây
York | I-LOC | ...và tiếp tục
. | O |

Chuyển từ nhãn trở lại thành thực thể là một vòng lặp đơn giản: bắt đầu một thực thể mới tại mỗi `B-X`, mở rộng thực thể đó tại mỗi `I-X` cùng loại, và kết thúc nó tại `O` (hoặc tại thực thể tiếp theo). Mô hình có thể tạo ra nhãn mồ côi `I-X`: một nhãn bên trong nhưng không có thực thể cùng loại nào đứng trước. Tương tự cách đánh giá mặc định của `seqeval`, chúng ta xem nhãn đó là phần bắt đầu của một thực thể mới, kể cả khi loại thực thể thay đổi:

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

Gọi hàm này trên bảng phía trên sẽ trả về `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Với `["met", "Angela", "Merkel", "."]` các nhãn `O I-PER I-PER O`, bộ giải mã trả về `[("PER", "Angela Merkel")]`. So sánh với nhãn chuẩn `O B-PER I-PER O`, `seqeval` cho F1 = 1.0: thực thể được trả về và thực thể được chấm điểm trùng khớp. Nếu `I-ORG` xuất hiện tiếp theo `I-PER`, nó bắt đầu một tổ chức thay vì mở rộng thực thể người.

Lược đồ mô tả ở trên đôi khi được gọi là IOB2. Bạn cũng có thể gặp *IOB1* (trong đó `B-` chỉ được dùng để tách hai thực thể cùng loại nằm liền kề nhau) và *BIOES* (bổ sung `E-` cho **e**kết thúc một thực thể và `S-` cho **s**các thực thể chỉ có một token). Các ý tưởng đều giống nhau; chỉ cần đảm bảo bạn dùng nhất quán một lược đồ trong quá trình huấn luyện và đánh giá.

Vì cần xây dựng mối tương ứng một-một giữa các token và lớp, chúng ta có thể huấn luyện một mô hình mạng nơ-ron **nhiều-với-nhiều** từ hình này:

![Hình minh họa các dạng mạng nơ-ron hồi quy phổ biến.](../../../../../translated_images/vi/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Hình từ [bài đăng blog này](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) của [Andrej Karpathy](http://karpathy.github.io/). Các mô hình phân loại token NER tương ứng với kiến trúc mạng ngoài cùng bên phải trong hình này.*

## Huấn luyện mô hình NER

Vì mô hình NER về cơ bản là mô hình phân loại token, chúng ta có thể sử dụng RNN vốn đã quen thuộc cho tác vụ này. Trong trường hợp này, mỗi khối của mạng hồi quy trả về một ID nhãn. Cuốn [notebook TensorFlow](NER-TF.ipynb) cho thấy cách huấn luyện LSTM để phân loại token.

### Tinh chỉnh transformer đã được huấn luyện trước

LSTM là điểm khởi đầu tốt, nhưng trên thực tế, hầu hết các hệ thống NER hiện đại đều tinh chỉnh một transformer đã được huấn luyện trước, chẳng hạn như [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (xem [các bài học trước](../18-Transformers/README.md)). Mô hình đã được huấn luyện trước vốn đã “biết” nhiều về ngôn ngữ, vì vậy chỉ cần một tập dữ liệu có nhãn tương đối nhỏ và lượng huấn luyện vừa phải. Quy trình như sau:

1. Lấy một mô hình đã được huấn luyện trước và đặt một lớp phân loại nhỏ lên trên đầu ra của **từng** vector đầu ra của token (trong thư viện [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) là `AutoModelForTokenClassification`). Số lớp đầu ra là `2 * (number of entity types) + 1`: một lớp `B-` và một lớp `I-` cho mỗi loại thực thể, cộng thêm `O`.
2. Chuyển đổi tập dữ liệu thành các từ có nhãn BIO và token hóa bằng bộ token hóa của mô hình đã được huấn luyện trước (xem thêm về điều này trong phần tiếp theo).
3. Huấn luyện bằng hàm mất mát cross-entropy thông thường, được tính cho từng token, với tốc độ học nhỏ (khoảng `2e-5` đến `5e-5`) trong vài epoch.
4. Đánh giá mô hình bằng các chỉ số ở cấp thực thể (xem bên dưới) trên tập dữ liệu giữ lại, rồi chạy mô hình trên các câu của riêng bạn.

### Token dưới từ và căn chỉnh nhãn

Có một vấn đề thực tế cần lưu ý. Các mô hình transformer không xử lý toàn bộ từ mà xử lý **các token dưới từ**: một từ hiếm được tách thành nhiều phần, đồng thời các token đặc biệt như `[CLS]` và `[SEP]` được thêm vào câu. Do đó, số lượng token không còn khớp với số nhãn ở cấp độ từ! Ví dụ, bộ token hóa BERT đa dụng sẽ tách từ `Tricuspid` thành `Tri`, `##cus` và `##pid` (tiền tố `##` đánh dấu phần tiếp nối của một từ), vì vậy chúng ta phải quyết định sẽ xử lý nhãn duy nhất `B-DIS` thuộc về từ đó như thế nào.

Bộ token hóa hỗ trợ chúng ta việc này: nó có thể cho biết mỗi token bắt nguồn từ từ gốc nào (`word_ids()` trong bộ token hóa Hugging Face). Chiến lược phổ biến nhất là:

* gán nhãn của từ cho **token dưới từ đầu tiên** ;
* gán giá trị đặc biệt `-100` cho tất cả các token còn lại (token đặc biệt và các phần tiếp nối). Đây là giá trị mà hàm mất mát cross-entropy của PyTorch mặc định bỏ qua, vì vậy các vị trí này không đóng góp vào hàm mất mát huấn luyện và bị bỏ qua khi đánh giá.

Token | Từ | Nhãn dùng để huấn luyện
------|------|------------------------
[CLS] | *(đặc biệt)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(đặc biệt)* | -100

Một lựa chọn khác là gán nhãn cho tất cả các phần của từ, đổi `B-DIS` thành `I-DIS` cho các phần tiếp nối. Dù chọn cách nào, khi dự đoán, bạn đọc nhãn của token dưới từ đầu tiên làm nhãn cho toàn bộ từ. Cuốn [notebook ví dụ](NER-PyTorch.ipynb) cho thấy cách triển khai việc căn chỉnh này trong thực tế.

## Đánh giá mô hình NER

Làm thế nào để biết một mô hình NER có tốt hay không? Ý tưởng đầu tiên là đo **độ chính xác token**: tức tỷ lệ token có nhãn chính xác. Đáng tiếc, con số này rất dễ gây hiểu lầm, vì trong hầu hết văn bản, phần lớn token đều là `O` (trong bộ dữ liệu CoNLL-2003 phổ biến, tỷ lệ này vượt quá 80%). Một “mô hình” luôn dự đoán `O` vẫn đạt độ chính xác cao mà không tìm được một thực thể nào!

Điều chúng ta thực sự quan tâm là liệu có tìm được toàn bộ **thực thể**. Trong phép **đánh giá cấp thực thể** , một thực thể được dự đoán chỉ được tính là chính xác khi cả ranh giới *lẫn* loại của nó đều khớp chính xác với một thực thể (chuẩn) . Sau đó, chúng ta có thể đếm:

* **Dương tính thật (TP)**: các thực thể được dự đoán khớp chính xác với một thực thể chuẩn;
* **Dương tính giả (FP)**: các thực thể được dự đoán không khớp với bất kỳ thực thể chuẩn nào;
* **Âm tính giả (FN)**: các thực thể chuẩn mà mô hình bỏ sót.

Từ đó, chúng ta tính **độ chính xác** = TP / (TP + FP) (trong số các thực thể tìm được, có bao nhiêu thực thể đúng), **độ bao phủ** = TP / (TP + FN) (trong số các thực thể thực tế, có bao nhiêu thực thể được tìm thấy), và **F1**, là trung bình điều hòa của chúng: 2 * độ chính xác * độ bao phủ / (độ chính xác + độ bao phủ).

Hãy xem cách tính này hoạt động trên một câu ngắn:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Chuẩn | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Dự đoán | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Mô hình dự đoán đúng 7 trong số 9 token (độ chính xác token 78%). Các thực thể chuẩn là `Barack Obama` (PER), `Honolulu` (LOC) và `Hawaii` (LOC). Mô hình tìm được `Obama` (PER), `Honolulu` và `Hawaii`. Chỉ hai thực thể cuối khớp chính xác, vì vậy TP = 2, FP = 1 (`Obama`, sai ranh giới), FN = 1 (`Barack Obama`), và độ chính xác = độ bao phủ = F1 = 2/3 ≈ 0,67. Sai lệch một chút về ranh giới vẫn được tính là bỏ sót hoàn toàn, đó là lý do điểm cấp thực thể thường thấp hơn độ chính xác token — và phản ánh thực tế hơn nhiều.

Bạn không cần tự triển khai việc này: thư viện [`seqeval`](https://github.com/chakki-works/seqeval) tính độ chính xác, độ bao phủ và F1 cấp thực thể từ các danh sách nhãn BIO, cho từng loại thực thể cũng như tổng thể:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Nếu có nhiều loại thực thể, bạn có thể lấy trung bình điểm của từng loại theo nhiều cách khác nhau (*micro* trung bình micro gộp tất cả thực thể lại với nhau; *macro* trung bình macro cho mỗi loại trọng số như nhau). Nếu một loại thực thể hiếm đặc biệt quan trọng đối với ứng dụng của bạn, bạn sẽ xem xét cách tính nào?

## ✍️ Notebook ví dụ: NER

Tiếp tục tìm hiểu qua các notebook sau:

* [NER với TensorFlow](NER-TF.ipynb)
* [NER với PyTorch và Transformers](NER-PyTorch.ipynb) - tinh chỉnh một transformer nhỏ đã được tiền huấn luyện (DistilBERT) trên một tập con của CoNLL-2003

Đối với notebook PyTorch, hãy dùng Python 3.11 hoặc 3.12 trong một môi trường riêng, tách biệt với các bài học TensorFlow. Từ thư mục này, hãy tạo một môi trường bằng `python -m venv .venv` (kiểm tra `python --version` trước). Cài đặt các gói của bài học bằng lệnh dành cho hệ điều hành của bạn:

| Hệ điều hành | Lệnh cài đặt |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS hoặc Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Mở notebook trong VS Code hoặc bản cài Jupyter hiện có của bạn và chọn kernel của `.venv` môi trường này. Giữ thư mục làm việc của notebook trong thư mục bài học này. Ô notebook đầu tiên cũng chạy `%pip install -r requirements.txt`; không có gói cài đặt ẩn nào chưa được ghim phiên bản. Cần có kết nối Internet để tải các gói, tập dữ liệu và mô hình lần đầu. Thí nghiệm mặc định sử dụng 2.000 câu để huấn luyện trong 3 epoch, cùng 500 câu cho mỗi tập xác thực và kiểm tra.

Bài học này ghim NumPy 2 và PyArrow cùng nhau vì các wheel PyArrow hiện tại cần NumPy 2. Đừng cài đặt bộ gói này lên môi trường Gensim của khóa học, vốn cần NumPy 1.

**ĐÃ CHẠY TOÀN BỘ, 2026-12-12:** cả 17 ô mã đều chạy với cài đặt mặc định trong Linux Docker trên CPU, sử dụng Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 và PyArrow 26.0.1. Notebook mất 630.29 giây (khoảng 10,5 phút), với hai luồng tính toán và giới hạn bốn CPU cho container. Độ chính xác thực thể trên tập xác thực/độ thu hồi/F1 lần lượt là 0.860/0.868/0.864; F1 thực thể trên tập kiểm tra là 0.829. Độ chính xác token trên tập xác thực là 97,7%, so với 83,6% khi luôn dự đoán `O`. Đây là kết quả từ một lần chạy có đặt seed, không phải điểm số được đảm bảo hay phép đo hiệu năng phần cứng. Ví dụ câu tùy chỉnh vẫn phân loại nhầm `Eiffel Tower` thành một tổ chức.

Từ thư mục gốc của kho lưu trữ, chạy các bài kiểm tra hồi quy bộ giải mã bằng lệnh `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **ĐÃ CHẠY TOÀN BỘ:** cả bốn bài kiểm tra đều vượt qua trong cùng môi trường, kiểm tra cả đoạn mã của bài học này lẫn notebook đối chiếu với `seqeval`. Để chạy lại toàn bộ notebook với bản sao đã chạy và báo cáo JSON, hãy dùng [bộ công cụ kiểm thử notebook](../../../etc/notebook-tests/README.md); các phần phụ thuộc để chạy notebook tách biệt với các yêu cầu của bài học này. Việc huấn luyện trên Windows, macOS và GPU gốc **CHƯA CHẠY**: lần kiểm tra này chỉ sử dụng Linux Docker trên CPU. Notebook TensorFlow và các biến thể thử thách tùy chọn không được chỉnh sửa hay chạy lại.

**Kiểm tra mô hình có trọng số mở, 2026-12-12.** Mô hình và tokenizer đều tải được `distilbert/distilbert-base-cased` tại bản sửa đổi `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, sử dụng trọng số safetensors. Tài liệu [mô hình do nhà phát hành ghim phiên bản](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) và [tài liệu Transformers hiện tại](https://huggingface.co/docs/transformers/model_doc/distilbert) đề cập đến hỗ trợ phân loại token. Nhà phát hành không đưa ra ngày ngừng hỗ trợ hay ngừng phát hành, vì vậy các mốc thời gian vòng đời và khả năng sử dụng trong sáu tháng **CHƯA ĐƯỢC XÁC MINH**. Đây là bài thực hành cục bộ, không phải phê duyệt vòng đời cho mô hình được lưu trữ. Tập dữ liệu cũng được ghim ở bản sửa đổi `3a0c0677d3177b6122fceed3239dda7a5de6a514`; hãy xem lại [thẻ tập dữ liệu và giấy phép](https://huggingface.co/datasets/tomaarsen/conll2003) trước khi sử dụng vào mục đích khác.

> **Tập dữ liệu.** `NER-TF.ipynb` được dùng để huấn luyện là Kaggle [Annotated Corpus for Named Entity Recognition](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Tệp `ner_dataset.csv` không có trong kho lưu trữ này: hãy tải xuống từ Kaggle và đặt cạnh notebook trước khi chạy.

## Kết luận

Mô hình NER là một **mô hình phân loại token**, nghĩa là mô hình này có thể được dùng để thực hiện phân loại token. Đây là một tác vụ rất phổ biến trong NLP, giúp nhận diện các thực thể cụ thể trong văn bản, bao gồm địa điểm, tên người, ngày tháng và nhiều loại khác.

## 🚀 Thử thách

Hoàn thành bài tập được liên kết bên dưới để huấn luyện một mô hình nhận dạng thực thể có tên cho các thuật ngữ y khoa, sau đó thử mô hình trên một tập dữ liệu khác.

## [Bài kiểm tra sau bài giảng](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Ôn tập và tự học

Đọc bài viết trên blog [The Unreasonable Effectiveness of Recurrent Neural Networks](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) và làm theo phần Đọc thêm trong bài viết đó để mở rộng kiến thức của bạn.

## [Bài tập](lab/README.md)

Trong bài tập của bài học này, bạn sẽ huấn luyện một mô hình nhận dạng thực thể y khoa. Bạn có thể bắt đầu bằng cách huấn luyện mô hình LSTM như mô tả trong bài học này, rồi tiếp tục sử dụng mô hình transformer BERT. Hãy đọc [hướng dẫn](lab/README.md) để xem toàn bộ chi tiết.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->