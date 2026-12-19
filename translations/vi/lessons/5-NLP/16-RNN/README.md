# Mạng nơ-ron hồi tiếp

## [Câu đố trước bài học](https://ff-quizzes.netlify.app/en/ai/quiz/31)

Trong các phần trước, chúng ta đã sử dụng các biểu diễn ngữ nghĩa phong phú của văn bản và một bộ phân loại tuyến tính đơn giản trên các embedding. Kiến trúc này nắm bắt ý nghĩa tổng hợp của các từ trong câu, nhưng không tính đến **thứ tự** của các từ, vì phép tổng hợp trên các embedding đã loại bỏ thông tin này khỏi văn bản gốc. Do không thể mô hình hóa thứ tự từ, các mô hình này không giải quyết được những tác vụ phức tạp hoặc mơ hồ hơn như tạo văn bản hay trả lời câu hỏi.

Để nắm bắt ý nghĩa của chuỗi văn bản, chúng ta cần sử dụng một kiến trúc mạng nơ-ron khác, được gọi là **mạng nơ-ron hồi tiếp**, hay RNN. Trong RNN, chúng ta đưa câu qua mạng từng ký hiệu một, và mạng tạo ra một **trạng thái**, rồi đưa trạng thái đó trở lại mạng cùng với ký hiệu tiếp theo.

![RNN](../../../../../translated_images/vi/rnn.27f5c29c53d727b5.webp)

> Hình ảnh do tác giả thực hiện

Với chuỗi token đầu vào X<sub>0</sub>,...,X<sub>n</sub>, RNN tạo ra một chuỗi các khối mạng nơ-ron và huấn luyện toàn bộ chuỗi theo phương pháp lan truyền ngược. Mỗi khối mạng nhận một cặp (X<sub>i</sub>,S<sub>i</sub>) làm đầu vào và tạo ra S<sub>i+1</sub> làm kết quả. Trạng thái cuối cùng S<sub>n</sub> hoặc (đầu ra Y<sub>n</sub>) được đưa vào một bộ phân loại tuyến tính để tạo ra kết quả. Tất cả các khối mạng dùng chung trọng số và được huấn luyện từ đầu đến cuối bằng một lượt lan truyền ngược.

Vì các vector trạng thái S<sub>0</sub>,...,S<sub>n</sub> được truyền qua mạng, mạng có thể học các mối phụ thuộc tuần tự giữa các từ. Ví dụ, khi từ *không* xuất hiện ở đâu đó trong chuỗi, mạng có thể học cách phủ định một số thành phần nhất định trong vector trạng thái, từ đó tạo ra sự phủ định.

> ✅ Vì trọng số của tất cả các khối RNN trong hình trên được dùng chung, có thể biểu diễn cùng hình đó bằng một khối (ở bên phải) với vòng hồi tiếp, đưa trạng thái đầu ra của mạng trở lại đầu vào.

## Cấu tạo của một ô RNN

Hãy xem cách tổ chức một ô RNN đơn giản. Ô này nhận trạng thái trước đó S<sub>i-1</sub> và ký hiệu hiện tại X<sub>i</sub> làm đầu vào, đồng thời tạo ra trạng thái đầu ra S<sub>i</sub> (và đôi khi chúng ta cũng quan tâm đến một đầu ra khác là Y<sub>i</sub>, như trong trường hợp các mạng sinh).

Một ô RNN đơn giản có hai ma trận trọng số bên trong: một ma trận biến đổi ký hiệu đầu vào (gọi là W), và ma trận còn lại biến đổi trạng thái đầu vào (H). Trong trường hợp này, đầu ra của mạng được tính như sau &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), trong đó &sigma; là hàm kích hoạt và b là độ lệch bổ sung.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/vi/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Hình ảnh do tác giả thực hiện

Trong nhiều trường hợp, các token đầu vào được đưa qua lớp embedding trước khi vào RNN để giảm số chiều. Trong trường hợp này, nếu số chiều của các vector đầu vào là *emb_size*, và vector trạng thái là *hid_size* — kích thước của W là *emb_size*&times;*hid_size*, và kích thước của H là *hid_size*&times;*hid_size*.

## Bộ nhớ dài-ngắn hạn (LSTM)

Một trong những vấn đề chính của RNN cổ điển là vấn đề được gọi là **tiêu biến gradient** . Do RNN được huấn luyện từ đầu đến cuối bằng một lượt lan truyền ngược, việc truyền lỗi đến các lớp đầu tiên của mạng gặp khó khăn, vì vậy mạng không thể học các mối quan hệ giữa những token ở xa nhau. Một cách để tránh vấn đề này là đưa vào **cơ chế quản lý trạng thái tường minh** bằng cách sử dụng cái gọi là **cổng**. Có hai kiến trúc nổi tiếng thuộc loại này: **Bộ nhớ dài-ngắn hạn** (LSTM) và **Đơn vị chuyển tiếp có cổng** (GRU).

![Hình minh họa một ô bộ nhớ dài-ngắn hạn](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Nguồn hình ảnh chưa xác định

Mạng LSTM được tổ chức tương tự như RNN, nhưng có hai trạng thái được truyền từ lớp này sang lớp khác: trạng thái thực C và vector ẩn H. Ở mỗi đơn vị, vector ẩn H<sub>i</sub> được nối với đầu vào X<sub>i</sub>, và chúng điều khiển những gì xảy ra với trạng thái C thông qua các **cổng**. Mỗi cổng là một mạng nơ-ron sử dụng hàm kích hoạt sigmoid (cho đầu ra trong khoảng [0,1]), có thể được xem như một mặt nạ theo từng bit khi nhân với vector trạng thái. Có các cổng sau (theo thứ tự từ trái sang phải trong hình trên):

* Cổng **quên** nhận một vector ẩn và xác định những thành phần nào của vector C cần quên đi, thành phần nào cần giữ lại.
* Cổng **đầu vào** lấy một phần thông tin từ các vector đầu vào và vector ẩn rồi đưa thông tin đó vào trạng thái.
* Cổng **đầu ra** biến đổi trạng thái qua một lớp tuyến tính với hàm kích hoạt *tanh* , sau đó chọn một số thành phần của trạng thái bằng vector ẩn H<sub>i</sub> để tạo ra trạng thái mới C<sub>i+1</sub>.

Có thể xem các thành phần của trạng thái C như những cờ có thể bật hoặc tắt. Ví dụ, khi gặp một tên *Alice* trong chuỗi, chúng ta có thể cho rằng tên đó chỉ một nhân vật nữ và bật cờ trong trạng thái cho biết câu có danh từ giống cái. Khi gặp thêm các cụm từ *và Tom*, chúng ta sẽ bật cờ cho biết có danh từ số nhiều. Như vậy, bằng cách điều chỉnh trạng thái, về lý thuyết chúng ta có thể theo dõi các đặc tính ngữ pháp của các thành phần trong câu.

> ✅ Một tài liệu rất hay giúp hiểu rõ cấu trúc bên trong của LSTM là bài viết xuất sắc này [Tìm hiểu về mạng LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) của Christopher Olah.

## RNN hai chiều và nhiều lớp

Chúng ta đã thảo luận về các mạng hồi tiếp hoạt động theo một hướng, từ đầu chuỗi đến cuối chuỗi. Điều này có vẻ tự nhiên vì giống với cách chúng ta đọc và nghe lời nói. Tuy nhiên, vì trong nhiều ứng dụng thực tế, chúng ta có thể truy cập ngẫu nhiên vào chuỗi đầu vào, việc thực hiện tính toán hồi tiếp theo cả hai hướng có thể hợp lý. Những mạng như vậy được gọi là **hai chiều** RNN. Khi làm việc với mạng hai chiều, chúng ta cần hai vector trạng thái ẩn, mỗi vector cho một hướng.

Mạng hồi tiếp, dù một chiều hay hai chiều, đều nắm bắt một số mẫu nhất định trong chuỗi và có thể lưu chúng vào vector trạng thái hoặc truyền chúng vào đầu ra. Cũng như với mạng tích chập, chúng ta có thể xây dựng thêm một lớp hồi tiếp trên lớp đầu tiên để nắm bắt các mẫu ở mức cao hơn và phát triển dựa trên các mẫu cấp thấp do lớp đầu tiên trích xuất. Điều này dẫn đến khái niệm **RNN nhiều lớp** gồm hai hoặc nhiều mạng hồi tiếp, trong đó đầu ra của lớp trước được đưa vào lớp tiếp theo làm đầu vào.

![Hình minh họa RNN LSTM nhiều lớp](../../../../../translated_images/vi/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Hình từ [bài viết tuyệt vời này](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) của Fernando López*

## ✍️ Bài tập: Embedding

Tiếp tục học với các notebook sau:

* [RNN với PyTorch](RNNPyTorch.ipynb)
* [RNN với TensorFlow](RNNTF.ipynb)

## Kết luận

Trong bài học này, chúng ta đã thấy RNN có thể được dùng để phân loại chuỗi, nhưng trên thực tế, chúng còn xử lý được nhiều tác vụ khác như tạo văn bản, dịch máy, v.v. Chúng ta sẽ tìm hiểu các tác vụ đó trong bài học tiếp theo.

## 🚀 Thử thách

Đọc một số tài liệu về LSTM và tìm hiểu các ứng dụng của chúng:

- [Bộ nhớ dài-ngắn hạn dạng lưới](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Hiển thị, chú ý và mô tả: Chú thích ảnh bằng mạng nơ-ron
tạo văn bản với sự chú ý trực quan](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Câu đố sau bài học](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Ôn tập và tự học

- [Tìm hiểu về mạng LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) của Christopher Olah.

## [Bài tập: Notebook](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->