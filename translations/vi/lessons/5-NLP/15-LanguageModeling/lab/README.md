# Huấn luyện mô hình Skip-Gram

Bài tập thực hành từ [Chương trình AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Nhiệm vụ

Trong bài thực hành này, chúng tôi thách thức bạn huấn luyện mô hình Word2Vec bằng kỹ thuật Skip-Gram. Hãy huấn luyện một mạng có embedding để dự đoán các từ lân cận trong $N$token làm độ rộng cửa sổ Skip-Gram. Bạn có thể sử dụng [mã từ bài học này](../CBoW-TF.ipynb), và chỉnh sửa đôi chút.

## Bộ dữ liệu

Bạn có thể sử dụng bất kỳ cuốn sách nào. Bạn có thể tìm thấy rất nhiều văn bản miễn phí tại [Project Gutenberg](https://www.gutenberg.org/), chẳng hạn như liên kết trực tiếp đến [Những cuộc phiêu lưu của Alice ở xứ sở thần tiên](https://www.gutenberg.org/files/11/11-0.txt)) của Lewis Carroll. Hoặc bạn có thể sử dụng các vở kịch của Shakespeare, có thể tải bằng đoạn mã sau:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Khám phá!

Nếu có thời gian và muốn tìm hiểu sâu hơn về chủ đề này, hãy thử khám phá một số điều sau:

* Kích thước embedding ảnh hưởng đến kết quả như thế nào?
* Các phong cách văn bản khác nhau ảnh hưởng đến kết quả như thế nào?
* Chọn một số nhóm từ rất khác nhau cùng các từ đồng nghĩa của chúng, lấy biểu diễn vector của chúng, dùng PCA để giảm số chiều xuống còn 2, rồi vẽ chúng trên mặt phẳng 2D. Bạn có nhận thấy quy luật nào không?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->