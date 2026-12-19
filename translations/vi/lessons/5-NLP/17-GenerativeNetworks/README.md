# Mạng sinh

## [Bài kiểm tra trước buổi học](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Mạng nơ-ron hồi tiếp (RNN) và các biến thể tế bào có cổng như tế bào Bộ nhớ Dài-Ngắn hạn (LSTM) và Đơn vị hồi tiếp có cổng (GRU) cung cấp cơ chế mô hình hóa ngôn ngữ, vì chúng có thể học thứ tự từ và dự đoán từ tiếp theo trong một chuỗi. Điều này cho phép chúng ta dùng RNN cho **các tác vụ sinh**, như tạo văn bản thông thường, dịch máy và thậm chí chú thích hình ảnh.

> ✅ Hãy nghĩ về những lần bạn được hưởng lợi từ các tác vụ sinh, chẳng hạn như tính năng hoàn thành văn bản khi bạn nhập. Hãy tìm hiểu về các ứng dụng yêu thích của bạn để xem chúng có sử dụng RNN hay không.

Trong kiến trúc RNN mà chúng ta đã thảo luận ở bài trước, mỗi đơn vị RNN tạo ra trạng thái ẩn tiếp theo làm đầu ra. Tuy nhiên, chúng ta cũng có thể thêm một đầu ra khác vào mỗi đơn vị hồi tiếp, cho phép tạo ra một **chuỗi** (có độ dài bằng chuỗi ban đầu). Hơn nữa, chúng ta có thể dùng các đơn vị RNN không nhận đầu vào ở mỗi bước mà chỉ lấy một vectơ trạng thái ban đầu, rồi tạo ra một chuỗi đầu ra.

Điều này cho phép xây dựng các kiến trúc mạng nơ-ron khác nhau như trong hình bên dưới:

![Hình minh họa các dạng phổ biến của mạng nơ-ron hồi tiếp.](../../../../../translated_images/vi/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Hình ảnh từ bài đăng trên blog [Hiệu quả phi lý của Mạng nơ-ron hồi tiếp](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) của [Andrej Karpaty](http://karpathy.github.io/)

* **Một-vào-một** là mạng nơ-ron truyền thống với một đầu vào và một đầu ra
* **Một-vào-nhiều** là kiến trúc sinh nhận một giá trị đầu vào và tạo ra một chuỗi giá trị đầu ra. Ví dụ, nếu muốn huấn luyện một mạng **chú thích hình ảnh** để tạo mô tả bằng văn bản cho một bức ảnh, ta có thể đưa ảnh vào, truyền ảnh qua CNN để lấy trạng thái ẩn, rồi dùng một chuỗi hồi tiếp để tạo chú thích từng từ
* **Nhiều-vào-một** tương ứng với các kiến trúc RNN mà chúng ta đã mô tả ở bài trước, chẳng hạn như phân loại văn bản
* **Nhiều-vào-nhiều**, hoặc **chuỗi-sang-chuỗi** tương ứng với các tác vụ như **dịch máy**, trong đó RNN đầu tiên thu thập toàn bộ thông tin từ chuỗi đầu vào vào trạng thái ẩn, còn một chuỗi RNN khác khai triển trạng thái này thành chuỗi đầu ra.

Trong bài này, chúng ta sẽ tập trung vào các mô hình sinh đơn giản giúp tạo văn bản. Để đơn giản, chúng ta sẽ dùng cách mã hóa token ở cấp ký tự.

Chúng ta sẽ huấn luyện RNN này để tạo văn bản từng bước. Ở mỗi bước, ta lấy một chuỗi ký tự có độ dài `nchars`và yêu cầu mạng tạo ký tự đầu ra tiếp theo cho mỗi ký tự đầu vào:

![Hình minh họa ví dụ RNN tạo từ 'HELLO'.](../../../../../translated_images/vi/rnn-generate.56c54afb52f9781d.webp)

Khi tạo văn bản (trong quá trình suy luận), chúng ta bắt đầu với một **lời nhắc**, được truyền qua các tế bào RNN để tạo trạng thái trung gian, rồi quá trình sinh bắt đầu từ trạng thái này. Ta tạo từng ký tự một và truyền trạng thái cùng ký tự vừa tạo đến một tế bào RNN khác để tạo ký tự tiếp theo, cho đến khi có đủ số ký tự.

<img src="../../../../../translated_images/vi/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Hình ảnh do tác giả tạo

## ✍️ Bài tập: Mạng sinh

Tiếp tục tìm hiểu qua các sổ tay sau:

* [Mạng sinh với PyTorch](GenerativePyTorch.ipynb)
* [Mạng sinh với TensorFlow](GenerativeTF.ipynb)

## Sinh văn bản mềm và nhiệt độ

Đầu ra của mỗi tế bào RNN là một phân phối xác suất của các ký tự. Nếu luôn chọn ký tự có xác suất cao nhất làm ký tự tiếp theo trong văn bản được tạo, văn bản thường có thể bị lặp đi lặp lại giữa cùng một số chuỗi ký tự, như trong ví dụ này:

```
today of the second the company and a second the company ...
```

Tuy nhiên, nếu xem phân phối xác suất của ký tự tiếp theo, có thể thấy chênh lệch giữa một vài xác suất cao nhất không lớn, chẳng hạn một ký tự có xác suất 0.2, ký tự khác là 0.19, v.v. Ví dụ, khi tìm ký tự tiếp theo trong chuỗi '*play*', ký tự tiếp theo cũng có thể là dấu cách hoặc **e** (như trong từ *player*).

Điều này cho thấy không phải lúc nào chọn ký tự có xác suất cao hơn cũng là "công bằng", vì chọn ký tự có xác suất cao thứ hai vẫn có thể tạo ra văn bản có nghĩa. Khôn ngoan hơn là **lấy mẫu** các ký tự từ phân phối xác suất do đầu ra của mạng cung cấp. Chúng ta cũng có thể dùng một tham số là **nhiệt độ**, để làm phân phối xác suất bằng phẳng hơn nếu muốn tăng tính ngẫu nhiên, hoặc làm nó dốc hơn nếu muốn ưu tiên các ký tự có xác suất cao nhất.

Hãy tìm hiểu cách triển khai phương pháp sinh văn bản mềm này trong các sổ tay được liên kết ở trên.

## Kết luận

Mặc dù tự thân việc tạo văn bản có thể hữu ích, lợi ích lớn nhất đến từ khả năng dùng RNN để tạo văn bản từ một vectơ đặc trưng ban đầu. Ví dụ, tạo văn bản được dùng trong dịch máy (chuỗi-sang-chuỗi; trong trường hợp này, vectơ trạng thái từ *bộ mã hóa* được dùng để tạo hoặc *giải mã* thông điệp đã dịch), hoặc tạo mô tả bằng văn bản cho một hình ảnh (trong trường hợp này, vectơ đặc trưng sẽ đến từ bộ trích xuất CNN).

## 🚀 Thử thách

Học một số bài học trên Microsoft Learn về chủ đề này

* Tạo văn bản với [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Bài kiểm tra sau buổi học](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Ôn tập và tự học

Dưới đây là một số bài viết giúp bạn mở rộng kiến thức

* Các cách tiếp cận khác nhau để tạo văn bản bằng Markov Chain, LSTM và GPT-2: [bài đăng trên blog](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Ví dụ tạo văn bản trong [tài liệu Keras](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Bài tập](lab/README.md)

Chúng ta đã tìm hiểu cách tạo văn bản từng ký tự một. Trong bài thực hành, bạn sẽ tìm hiểu cách tạo văn bản ở cấp từ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->