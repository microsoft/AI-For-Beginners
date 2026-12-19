# Phân loại nhiều lớp bằng Perceptron

Bài tập thực hành từ [Chương trình AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Nhiệm vụ

Sử dụng mã mà chúng ta đã phát triển trong bài học này để phân loại nhị phân các chữ số viết tay MNIST, hãy tạo một bộ phân loại nhiều lớp có thể nhận dạng bất kỳ chữ số nào. Tính độ chính xác phân loại trên tập dữ liệu huấn luyện và kiểm thử, rồi in ma trận nhầm lẫn.

## Gợi ý

1. Với mỗi chữ số, hãy tạo một tập dữ liệu cho bộ phân loại nhị phân theo dạng “chữ số này so với tất cả chữ số khác”
1. Huấn luyện 10 perceptron khác nhau để phân loại nhị phân (mỗi perceptron cho một chữ số)
1. Định nghĩa một hàm để phân loại chữ số đầu vào

> **Gợi ý**: Nếu kết hợp trọng số của cả 10 perceptron thành một ma trận, chúng ta có thể áp dụng cả 10 perceptron lên các chữ số đầu vào bằng một phép nhân ma trận. Sau đó, có thể tìm chữ số có xác suất cao nhất chỉ bằng cách áp dụng `argmax` phép toán lên đầu ra.

## Bắt đầu Notebook

Bắt đầu bài thực hành bằng cách mở [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->