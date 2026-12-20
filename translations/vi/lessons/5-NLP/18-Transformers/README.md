# Cơ chế chú ý và Transformer

## [Bài trắc nghiệm trước bài học](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Một trong những vấn đề quan trọng nhất trong lĩnh vực NLP là **dịch máy**, một nhiệm vụ thiết yếu làm nền tảng cho các công cụ như Google Translate. Trong phần này, chúng ta sẽ tập trung vào dịch máy, hay nói tổng quát hơn, vào bất kỳ *chuỗi-sang-chuỗi* nhiệm vụ nào (còn được gọi là **chuyển đổi câu**).

Với RNN, chuỗi-sang-chuỗi được triển khai bằng hai mạng hồi quy, trong đó một mạng là **bộ mã hóa**, nén chuỗi đầu vào thành một trạng thái ẩn, còn mạng kia là **bộ giải mã**, giải mã trạng thái ẩn này thành kết quả đã dịch. Cách tiếp cận này có một vài vấn đề:

* Trạng thái cuối cùng của mạng mã hóa khó ghi nhớ phần đầu câu, khiến chất lượng mô hình giảm đối với các câu dài
* Mọi từ trong một chuỗi đều có tác động như nhau đến kết quả. Tuy nhiên, trên thực tế, một số từ nhất định trong chuỗi đầu vào thường tác động đến đầu ra tuần tự nhiều hơn những từ khác.

**Cơ chế chú ý** cung cấp cách thức gán trọng số cho tác động theo ngữ cảnh của từng vectơ đầu vào lên mỗi dự đoán đầu ra của RNN. Cách triển khai là tạo các kết nối tắt giữa các trạng thái trung gian của RNN đầu vào và RNN đầu ra. Nhờ vậy, khi tạo ký hiệu đầu ra y<sub>t</sub>, ta sẽ tính đến tất cả các trạng thái ẩn đầu vào h<sub>i</sub>, với các hệ số trọng số khác nhau &alpha;<sub>t,i</sub>.

![Hình minh họa mô hình bộ mã hóa/bộ giải mã với một lớp chú ý cộng](../../../../../translated_images/vi/encoder-decoder-attention.7a726296894fb567.webp)

> Mô hình bộ mã hóa-bộ giải mã với cơ chế chú ý cộng trong bài báo của [Bahdanau và cộng sự, 2015](https://arxiv.org/pdf/1409.0473.pdf), được trích dẫn từ [bài đăng blog này](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Ma trận chú ý {&alpha;<sub>i,j</sub>} biểu thị mức độ mà một số từ đầu vào nhất định góp phần tạo ra một từ tương ứng trong chuỗi đầu ra. Dưới đây là ví dụ về một ma trận như vậy:

![Hình minh họa một căn chỉnh mẫu do RNNsearch-50 tìm được, trích từ Bahdanau - arviz.org](../../../../../translated_images/vi/bahdanau-fig3.09ba2d37f202a6af.webp)

> Hình từ [Bahdanau và cộng sự, 2015](https://arxiv.org/pdf/1409.0473.pdf) (Hình 3)

Cơ chế chú ý đóng vai trò quan trọng trong phần lớn các kết quả NLP tiên tiến hiện nay hoặc gần đây. Tuy nhiên, việc bổ sung cơ chế chú ý làm tăng đáng kể số lượng tham số của mô hình, dẫn đến các vấn đề về khả năng mở rộng với RNN. Một hạn chế chính khi mở rộng RNN là bản chất hồi quy của mô hình khiến việc gom nhóm và song song hóa quá trình huấn luyện trở nên khó khăn. Trong RNN, mỗi phần tử của chuỗi cần được xử lý theo thứ tự tuần tự, nghĩa là không thể dễ dàng song song hóa.

![Bộ mã hóa đọc các ký tự tiếng Trung trong khi bộ giải mã tạo ra cụm từ tiếng Anh "Knowledge is power".](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Hình từ [blog của Google](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Việc áp dụng cơ chế chú ý kết hợp với hạn chế này đã dẫn đến sự ra đời của các mô hình Transformer mà chúng ta biết và sử dụng ngày nay, từ BERT (2018) đến dòng mô hình ngôn ngữ lớn GPT.

## Các mô hình Transformer

Một trong những ý tưởng chính đằng sau Transformer là tránh tính tuần tự của RNN và tạo ra một mô hình có thể song song hóa trong quá trình huấn luyện. Điều này đạt được bằng cách triển khai hai ý tưởng:

* mã hóa vị trí
* sử dụng cơ chế tự chú ý để nắm bắt các mẫu thay vì dùng RNN (hoặc CNN) (đó là lý do bài báo giới thiệu Transformer có tên là *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Mã hóa vị trí/Nhúng

Ý tưởng về mã hóa vị trí như sau. 
1. Khi sử dụng RNN, vị trí tương đối của các token được biểu thị bằng số bước, do đó không cần biểu diễn tường minh. 
2. Tuy nhiên, khi chuyển sang cơ chế chú ý, ta cần biết vị trí tương đối của các token trong một chuỗi. 
3. Để tạo mã hóa vị trí, ta bổ sung vào chuỗi token một chuỗi vị trí của các token trong chuỗi (tức là một chuỗi số 0, 1, 2, ...; hình bên dưới bắt đầu đếm từ 1, nhưng cách này cũng hoạt động tương tự).
4. Sau đó, ta kết hợp vị trí của token với vectơ nhúng của token. Để chuyển đổi vị trí (số nguyên) thành một vectơ, ta có thể dùng các phương pháp khác nhau:

* Nhúng có thể huấn luyện, tương tự như nhúng token. Đây là phương pháp chúng ta xem xét ở đây. Ta áp dụng các lớp nhúng cho cả token lẫn vị trí của chúng, tạo ra các vectơ nhúng có cùng số chiều rồi cộng chúng lại với nhau.
* Hàm mã hóa vị trí cố định, như được đề xuất trong bài báo gốc.

<img src="../../../../../translated_images/vi/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Hình do tác giả tạo

Kết quả của việc dùng nhúng vị trí là biểu diễn cả token ban đầu lẫn vị trí của nó trong chuỗi.

### Tự chú ý đa đầu

Tiếp theo, ta cần nắm bắt một số mẫu trong chuỗi. Để làm điều này, Transformer sử dụng cơ chế **tự chú ý** về cơ bản là áp dụng cơ chế chú ý lên cùng một chuỗi làm đầu vào và đầu ra. Việc áp dụng tự chú ý cho phép ta xét đến **ngữ cảnh** trong câu và xác định những từ có liên hệ với nhau. Ví dụ, cơ chế này cho phép ta xác định những từ được nhắc đến thông qua phép quy chiếu đồng tham chiếu, chẳng hạn như *nó*, đồng thời tính đến ngữ cảnh:

![Trong câu "Con vật không băng qua đường vì nó quá mệt", mức chú ý từ "nó" tập trung mạnh nhất vào "con vật". Khi đổi "mệt" thành "rộng", mức chú ý tập trung mạnh nhất vào "đường".](../../../../../translated_images/vi/CoreferenceResolution.861924d6d384a7d6.webp)

> Hình từ [Blog của Google](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

Trong Transformer, chúng ta sử dụng **Chú ý đa đầu** để giúp mạng có khả năng nắm bắt nhiều loại quan hệ phụ thuộc khác nhau, ví dụ như quan hệ từ dài hạn so với ngắn hạn, đồng tham chiếu so với các dạng quan hệ khác, v.v.

[Notebook TensorFlow](TransformersTF.ipynb) cung cấp thêm chi tiết về cách triển khai các lớp Transformer.

### Chú ý bộ mã hóa-bộ giải mã

Trong Transformer, cơ chế chú ý được dùng ở hai vị trí:

* Nắm bắt các mẫu trong văn bản đầu vào bằng cơ chế tự chú ý
* Thực hiện dịch chuỗi — đây là lớp chú ý nằm giữa bộ mã hóa và bộ giải mã.

Cơ chế chú ý bộ mã hóa-bộ giải mã rất giống với cơ chế chú ý được dùng trong RNN, như đã mô tả ở phần đầu mục này. Sơ đồ động này giải thích vai trò của chú ý bộ mã hóa-bộ giải mã.

![Ảnh GIF động minh họa cách thực hiện các phép tính trong mô hình Transformer.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Vì mỗi vị trí đầu vào được ánh xạ độc lập sang từng vị trí đầu ra, Transformer có thể song song hóa tốt hơn RNN, nhờ đó cho phép xây dựng các mô hình ngôn ngữ lớn hơn nhiều và biểu đạt tốt hơn. Mỗi đầu chú ý có thể được dùng để học các mối quan hệ khác nhau giữa các từ, qua đó cải thiện các tác vụ xử lý ngôn ngữ tự nhiên ở các bước sau.

## BERT

**BERT** (Biểu diễn bộ mã hóa hai chiều từ Transformer) là một mạng Transformer rất lớn gồm nhiều lớp, với 12 lớp cho *BERT-base*, và 24 lớp cho *BERT-large*. Trước tiên, mô hình được tiền huấn luyện trên một kho ngữ liệu văn bản lớn (Wikipedia + sách) bằng phương pháp huấn luyện không giám sát (dự đoán các từ bị che trong câu). Trong quá trình tiền huấn luyện, mô hình tiếp thu được mức độ hiểu ngôn ngữ đáng kể, sau đó có thể tận dụng cùng các tập dữ liệu khác thông qua tinh chỉnh. Quá trình này được gọi là **học chuyển giao**.

![BERT nhận một câu có từ bị che và dự đoán từ đó dựa trên đầu ra tại vị trí bị che.](../../../../../translated_images/vi/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Hình [nguồn](http://jalammar.github.io/illustrated-bert/)

## ✍️ Bài tập: Transformer

Tiếp tục học trong các notebook sau:

* [Transformer trong PyTorch](TransformersPyTorch.ipynb)
* [Transformer trong TensorFlow](TransformersTF.ipynb)

## Kết luận

Trong bài học này, bạn đã tìm hiểu về Transformer và cơ chế chú ý, những công cụ thiết yếu trong bộ công cụ NLP. Có nhiều biến thể kiến trúc Transformer, bao gồm BERT, DistilBERT, BigBird, GPT và nhiều mô hình khác có thể được tinh chỉnh. Gói [HuggingFace](https://github.com/huggingface/) cung cấp kho lưu trữ để huấn luyện nhiều kiến trúc trong số này bằng PyTorch. Transformers v5 không còn hỗ trợ TensorFlow, vì vậy [notebook TensorFlow](TransformersTF.ipynb) triển khai một khối Transformer bằng Keras và không sử dụng các mô hình Hugging Face.

## 🚀 Thử thách

## [Bài trắc nghiệm sau bài học](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Ôn tập và tự học

* [Bài đăng blog](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), giải thích bài báo kinh điển [Attention is all you need](https://arxiv.org/abs/1706.03762) về Transformer.
* [Một loạt bài đăng blog](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) về Transformer, giải thích chi tiết kiến trúc.

## [Bài tập](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->