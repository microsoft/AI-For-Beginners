# Các biểu diễn nhúng

## [Bài trắc nghiệm trước bài học](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Khi huấn luyện bộ phân loại dựa trên BoW hoặc TF/IDF, chúng ta làm việc với các vectơ túi từ có số chiều cao, với độ dài `vocab_size`, và chuyển đổi rõ ràng từ các vectơ biểu diễn vị trí có số chiều thấp sang biểu diễn one-hot thưa. Tuy nhiên, biểu diễn one-hot này không tiết kiệm bộ nhớ. Ngoài ra, mỗi từ được xử lý độc lập với các từ khác, tức là các vectơ được mã hóa one-hot không thể hiện sự tương đồng về ngữ nghĩa giữa các từ.

Ý tưởng về **biểu diễn nhúng** là biểu diễn các từ bằng những vectơ dày đặc có số chiều thấp hơn, phần nào phản ánh ý nghĩa ngữ nghĩa của từ. Sau này, chúng ta sẽ thảo luận cách tạo ra các biểu diễn nhúng từ có ý nghĩa; còn hiện tại, hãy xem biểu diễn nhúng như một cách giảm số chiều của vectơ từ.

Vì vậy, lớp embedding sẽ nhận một từ làm đầu vào và tạo ra một vectơ đầu ra có kích thước được chỉ định `embedding_size`. Theo một nghĩa nào đó, lớp này rất giống với lớp `Linear` , nhưng thay vì nhận một vectơ được mã hóa one-hot, nó có thể nhận số thứ tự của một từ làm đầu vào, giúp chúng ta không phải tạo các vectơ one-hot lớn.

Bằng cách dùng lớp embedding làm lớp đầu tiên trong mạng phân loại, chúng ta có thể chuyển từ túi từ sang mô hình **embedding bag** , trong đó trước tiên chúng ta chuyển từng từ trong văn bản thành biểu diễn nhúng tương ứng, rồi tính một hàm tổng hợp trên tất cả các biểu diễn nhúng đó, chẳng hạn như `sum`, `average` hoặc `max`.  

![Hình minh họa bộ phân loại dùng embedding cho năm từ trong chuỗi.](../../../../../translated_images/vi/embedding-classifier-example.b77f021a7ee67eee.webp)

> Hình ảnh do tác giả cung cấp

## ✍️ Bài tập: Biểu diễn nhúng

Tiếp tục tìm hiểu qua các notebook sau:
* [Biểu diễn nhúng với PyTorch](EmbeddingsPyTorch.ipynb)
* [Biểu diễn nhúng với TensorFlow](EmbeddingsTF.ipynb)

## Biểu diễn nhúng ngữ nghĩa: Word2Vec

Tuy lớp embedding học cách ánh xạ từ thành biểu diễn vectơ, nhưng biểu diễn này không nhất thiết mang nhiều ý nghĩa ngữ nghĩa. Sẽ rất hữu ích nếu học được một biểu diễn vectơ sao cho các từ tương tự hoặc từ đồng nghĩa tương ứng với những vectơ gần nhau theo một khoảng cách vectơ nào đó (ví dụ như khoảng cách Euclid).

Để làm được điều đó, chúng ta cần tiền huấn luyện mô hình embedding trên một tập văn bản lớn theo một cách cụ thể. Một phương pháp huấn luyện biểu diễn nhúng ngữ nghĩa có tên là [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Phương pháp này dựa trên hai kiến trúc chính được dùng để tạo ra biểu diễn phân tán của từ:

 - **Túi từ liên tục** (CBoW) — trong kiến trúc này, chúng ta huấn luyện mô hình dự đoán một từ dựa trên ngữ cảnh xung quanh. Với n-gram $(W_{-2},W_{-1},W_0,W_1,W_2)$, mục tiêu của mô hình là dự đoán $W_0$ từ $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** đảo ngược tác vụ CBoW: phương pháp này dùng từ hiện tại để dự đoán các từ trong ngữ cảnh xung quanh.

CBoW nhanh hơn, còn skip-gram chậm hơn nhưng biểu diễn các từ ít xuất hiện tốt hơn.

![Hình minh họa cả thuật toán CBoW lẫn Skip-Gram dùng để chuyển từ thành vectơ.](../../../../../translated_images/vi/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Hình lấy từ [bài báo này](https://arxiv.org/pdf/1301.3781.pdf)

Các biểu diễn nhúng Word2Vec được tiền huấn luyện (cũng như các mô hình tương tự khác, chẳng hạn như GloVe,) cũng có thể được dùng thay cho lớp embedding trong mạng nơ-ron. Tuy nhiên, chúng ta cần xử lý vấn đề từ vựng, vì từ vựng được dùng để tiền huấn luyện Word2Vec/và GloVe có thể khác với từ vựng trong kho ngữ liệu văn bản của chúng ta. Hãy xem các notebook ở trên để tìm hiểu cách giải quyết vấn đề này.

## Biểu diễn nhúng theo ngữ cảnh

Một hạn chế chính của các biểu diễn nhúng truyền thống được tiền huấn luyện như Word2Vec là vấn đề phân biệt nghĩa của từ. Dù các biểu diễn nhúng được tiền huấn luyện có thể nắm bắt một phần ý nghĩa của từ trong ngữ cảnh, mọi nghĩa có thể có của một từ đều được mã hóa trong cùng một biểu diễn nhúng. Điều này có thể gây ra vấn đề trong các mô hình ở bước sau, vì nhiều từ như từ 'play' có những nghĩa khác nhau tùy theo ngữ cảnh sử dụng.

Ví dụ, từ 'play' trong hai câu sau có ý nghĩa khá khác nhau:

- Tôi đã đi xem một vở **kịch** ở nhà hát.
- John muốn **chơi** với bạn bè.

Các biểu diễn nhúng được tiền huấn luyện ở trên biểu diễn cả hai nghĩa của từ 'play' bằng cùng một biểu diễn nhúng. Để khắc phục hạn chế này, chúng ta cần xây dựng các biểu diễn nhúng dựa trên **mô hình ngôn ngữ**, được huấn luyện trên một kho ngữ liệu văn bản lớn và *có khả năng nhận biết* cách các từ có thể kết hợp với nhau trong những ngữ cảnh khác nhau. Việc thảo luận về biểu diễn nhúng theo ngữ cảnh nằm ngoài phạm vi của hướng dẫn này, nhưng chúng ta sẽ quay lại chủ đề này khi tìm hiểu về mô hình ngôn ngữ ở phần sau của khóa học.

## Kết luận

Trong bài học này, bạn đã tìm hiểu cách xây dựng và sử dụng các lớp embedding trong TensorFlow và Pytorch để thể hiện tốt hơn ý nghĩa ngữ nghĩa của từ.

## 🚀 Thử thách

Word2Vec đã được dùng trong một số ứng dụng thú vị, bao gồm sáng tác lời bài hát và thơ. Hãy xem [bài viết này](https://www.politetype.com/blog/word2vec-color-poems) để tìm hiểu cách tác giả dùng Word2Vec để tạo thơ. Đồng thời, hãy xem [video này của Dan Shiffmann](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) để khám phá một cách giải thích khác về kỹ thuật này. Sau đó, hãy thử áp dụng những kỹ thuật này vào kho ngữ liệu văn bản của riêng bạn, có thể lấy từ Kaggle.

## Tùy chọn: So sánh các biểu diễn nhúng trên máy tính của bạn

Nếu muốn xem một mô hình embedding hiện đại bên cạnh mô hình túi từ thông thường, hãy thử [bài thực hành So sánh biểu diễn nhúng với mô hình cục bộ](../../X-Extras/X4-Embeddings/README.md) tùy chọn. Bài thực hành chạy một mô hình nhỏ với Foundry Local trên máy tính của bạn, không cần tài khoản hay khóa và chỉ tải xuống khoảng 495 MB nếu bạn đồng ý. Không có nội dung nào khác trong khóa học phụ thuộc vào bài thực hành này.

## [Bài trắc nghiệm sau bài học](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Ôn tập và tự học

Đọc bài báo này về Word2Vec: [Ước lượng hiệu quả các biểu diễn từ trong không gian vectơ](https://arxiv.org/pdf/1301.3781.pdf)

## [Bài tập: Notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->