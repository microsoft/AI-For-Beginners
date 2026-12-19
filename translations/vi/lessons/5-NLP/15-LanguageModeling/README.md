# Mô hình hóa ngôn ngữ

Trên thực tế, các phép nhúng ngữ nghĩa như Word2Vec và GloVe là bước đầu tiên hướng tới **mô hình hóa ngôn ngữ** - tạo ra các mô hình bằng cách nào đó *hiểu* (hoặc *biểu diễn*) bản chất của ngôn ngữ.

## [Câu đố trước bài học](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Ý tưởng chính đằng sau mô hình hóa ngôn ngữ là huấn luyện chúng trên các tập dữ liệu chưa gán nhãn theo phương pháp không giám sát. Điều này quan trọng vì chúng ta có sẵn lượng văn bản chưa gán nhãn khổng lồ, trong khi lượng văn bản đã gán nhãn luôn bị giới hạn bởi công sức có thể dành cho việc gán nhãn. Thông thường, chúng ta có thể xây dựng các mô hình ngôn ngữ có khả năng **dự đoán các từ còn thiếu** trong văn bản, vì việc che ngẫu nhiên một từ trong văn bản rồi dùng từ đó làm mẫu huấn luyện rất dễ dàng.

## Huấn luyện các phép nhúng

Trong các ví dụ trước, chúng ta đã sử dụng các phép nhúng ngữ nghĩa được huấn luyện trước, nhưng sẽ rất thú vị khi tìm hiểu cách huấn luyện những phép nhúng đó. Có thể sử dụng một số ý tưởng sau:

* **N-Gram** mô hình hóa ngôn ngữ, trong đó chúng ta dự đoán một token bằng cách xem xét N token trước đó (N-gram)
* **Túi từ liên tục** (CBoW), trong đó chúng ta dự đoán token ở giữa $W_0$ trong một chuỗi token $W_{-N}$, ..., $W_N$.
* **Skip-gram**, trong đó chúng ta dự đoán một tập hợp các token lân cận {$W_{-N},\dots, W_{-1}, W_1,\dots, W_N$} từ token ở giữa $W_0$.

![hình ảnh từ bài báo về cách chuyển đổi từ thành vectơ](../../../../../translated_images/vi/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Hình ảnh từ [bài báo này](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Sổ tay ví dụ: Huấn luyện mô hình CBoW

Tiếp tục tìm hiểu qua các sổ tay sau:

* [Huấn luyện Word2Vec CBoW bằng TensorFlow](CBoW-TF.ipynb)
* [Huấn luyện Word2Vec CBoW bằng PyTorch](CBoW-PyTorch.ipynb)

## Huấn luyện Word2Vec và FastText bằng Gensim

Sau khi tự viết vòng lặp huấn luyện, hãy thử dùng một thư viện xử lý vòng lặp đó thay bạn. [Huấn luyện Word2Vec và FastText bằng Gensim](Embeddings-Gensim.ipynb), ban đầu do @pravin-python đóng góp, huấn luyện các phép nhúng CBoW, skip-gram và FastText trên AG News. Sổ tay này khám phá các từ tương tự, trực quan hóa các vectơ, lưu và tải lại chúng, đồng thời so sánh các phép nhúng cố định và được tinh chỉnh trong một bộ phân loại tin tức.

Sử dụng Python 3.11 hoặc 3.12 với Gensim 4.4.0. Cài đặt [các gói phụ thuộc](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) của sổ tay này trong một môi trường riêng; tệp này giữ NumPy 1.26.4 và SciPy 1.17.1 trong cùng môi trường. Các lần chạy đầy đủ trên CPU trong Linux Docker vào ngày 2026-12-12 mất 143 giây với Python 3.11.18 và 151 giây với Python 3.12.16, sử dụng giới hạn bốn CPU cùng các thiết lập dữ liệu và huấn luyện mặc định. Đây là số liệu đo được, không phải giới hạn thời gian; các máy khác có thể mất nhiều thời gian hơn. Sổ tay giải thích cách xử lý các bài viết không có từ nào đã biết.

## Kết luận

Trong bài học trước, chúng ta đã thấy rằng các phép nhúng từ hoạt động như phép màu! Giờ đây, chúng ta biết rằng huấn luyện các phép nhúng từ không phải là nhiệm vụ quá phức tạp, và nếu cần, chúng ta có thể tự huấn luyện các phép nhúng từ cho văn bản thuộc lĩnh vực cụ thể. 

## [Câu đố sau bài học](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Ôn tập & Tự học

* [Hướng dẫn chính thức của PyTorch về mô hình hóa ngôn ngữ](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Hướng dẫn chính thức của TensorFlow về huấn luyện mô hình Word2Vec](https://www.TensorFlow.org/tutorials/text/word2vec).
* Xem [tài liệu Word2Vec của Gensim](https://radimrehurek.com/gensim/models/word2vec.html) để tìm hiểu các tham số huấn luyện của thư viện.

## 🚀 [Bài tập: Huấn luyện mô hình Skip-Gram](lab/README.md)

Trong bài thực hành, chúng tôi thử thách bạn chỉnh sửa mã trong bài học này để huấn luyện mô hình skip-gram thay vì CBoW. [Đọc chi tiết](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->