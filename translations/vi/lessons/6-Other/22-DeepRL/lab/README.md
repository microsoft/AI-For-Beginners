# Huấn luyện Mountain Car thoát khỏi thung lũng

Bài tập thực hành từ [Chương trình giảng dạy AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Nhiệm vụ

Mục tiêu của bạn là huấn luyện một tác nhân RL để điều khiển [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) trong Gymnasium.

<img alt="Mountain Car" src="../../../../../../translated_images/vi/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## Môi trường

Mountain Car gồm một chiếc xe bị mắc kẹt trong thung lũng. Mục tiêu là đến được lá cờ trên ngọn đồi bên phải. Các hành động là tăng tốc sang trái, tăng tốc sang phải hoặc không tăng tốc. Các quan sát là vị trí và vận tốc. Mỗi bước có phần thưởng -1; một lượt chơi kết thúc khi đạt được mục tiêu hoặc bị cắt ngắn khi hết thời gian giới hạn.

## Notebook khởi đầu

Bắt đầu bài thực hành bằng cách mở [MountainCar.ipynb](MountainCar.ipynb)

## Việc cần làm

Điều chỉnh mã CartPole trong bài học cho Mountain Car. Gymnasium cung cấp cùng một giao diện cho mọi môi trường, nhưng thuật toán của bạn vẫn phải phù hợp với các quan sát, hành động, phần thưởng và điều kiện kết thúc của từng môi trường. Mountain Car có hai quan sát (vị trí và vận tốc) cùng ba hành động, và phần thưởng của nó khác với CartPole.

Khi hoàn tất, hãy kiểm tra chính sách đã huấn luyện của bạn qua nhiều lượt chơi riêng biệt và so sánh với mức cơ sở ngẫu nhiên trong notebook. Ghi lại các seed và thiết lập để người khác có thể chạy lại thử nghiệm của bạn.

## Điều cần nhớ

Gymnasium cung cấp cùng một giao diện cho mọi môi trường, vì vậy việc thử một thuật toán RL trên môi trường mới thường khá đơn giản. Bạn vẫn cần kiểm tra xem thuật toán có phù hợp với các quan sát, hành động và phần thưởng của môi trường hay không.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->