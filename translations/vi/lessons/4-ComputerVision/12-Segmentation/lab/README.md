# Phân đoạn cơ thể người

Bài tập thực hành thuộc [Chương trình AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Nhiệm vụ

Trong sản xuất video, chẳng hạn như dự báo thời tiết, chúng ta thường cần tách hình ảnh người khỏi cảnh quay từ camera rồi đặt lên trên một đoạn phim khác. Việc này thường được thực hiện bằng các **kỹ thuật chroma key** khi quay người trước phông nền có màu đồng nhất, sau đó loại bỏ phông nền đó. Trong bài thực hành này, chúng ta sẽ huấn luyện một mô hình mạng nơ-ron để tách đường viền hình người.

## Bộ dữ liệu

Chúng ta sẽ sử dụng bộ dữ liệu [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) từ Kaggle. Tải bộ dữ liệu xuống thủ công từ Kaggle.

## Notebook bắt đầu

Bắt đầu bài thực hành bằng cách mở [BodySegmentation.ipynb](BodySegmentation.ipynb)

## Điểm cần nhớ

Phân đoạn cơ thể chỉ là một trong những tác vụ phổ biến mà chúng ta có thể thực hiện với ảnh người. Các tác vụ quan trọng khác bao gồm **phát hiện bộ xương** và **phát hiện tư thế**. Hãy tìm hiểu [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) để xem có thể triển khai các tác vụ đó như thế nào.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->