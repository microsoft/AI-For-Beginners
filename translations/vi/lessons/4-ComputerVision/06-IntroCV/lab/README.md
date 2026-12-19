# Phát hiện chuyển động bằng Optical Flow

Bài tập thực hành từ [Chương trình giảng dạy AI for Beginners](https://aka.ms/ai-beginners).

## Nhiệm vụ

Hãy xem [video này](../../../../../../lessons/4-ComputerVision/06-IntroCV/lab/palm-movement.mp4), trong đó lòng bàn tay của một người di chuyển sang trái/sang phải/lên trên/xuống dưới trên nền ổn định.

<img src="../../../../../../translated_images/vi/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

**Mục tiêu của bạn** là có thể sử dụng Optical Flow để xác định những phần nào của video chứa chuyển động lên/xuống/sang trái/sang phải.

**Mục tiêu mở rộng** là thực sự theo dõi chuyển động của lòng bàn tay/và ngón tay bằng tông màu da, như được mô tả [trong bài đăng blog này](https://dev.to/amarlearning/finger-detection-and-tracking-using-opencv-and-python-586m) hoặc [ở đây](http://www.benmeline.com/finger-tracking-with-opencv-and-python/).

## Notebook khởi đầu

Bắt đầu bài thực hành bằng cách mở [MovementDetection.ipynb](MovementDetection.ipynb)

## Điều cần ghi nhớ

Đôi khi, các tác vụ tương đối phức tạp như phát hiện chuyển động hoặc phát hiện đầu ngón tay có thể được giải quyết chỉ bằng thị giác máy tính. Vì vậy, việc biết các thư viện như OpenCV có thể làm được những gì là rất hữu ích.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->