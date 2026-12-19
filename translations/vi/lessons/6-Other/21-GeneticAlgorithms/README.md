# Thuật toán di truyền

## [Bài kiểm tra trước bài giảng](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Thuật toán di truyền** (GA) dựa trên một **cách tiếp cận tiến hóa** đối với AI, trong đó một quần thể các lời giải ứng viên tiến hóa để tìm kiếm lời giải tốt. Thuật toán di truyền không đảm bảo kết quả tối ưu. Phương pháp này được đề xuất vào năm 1975 bởi [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Thuật toán di truyền dựa trên những ý tưởng sau:

* Các lời giải hợp lệ cho bài toán có thể được biểu diễn dưới dạng **gen**
* **Lai ghép** cho phép kết hợp hai lời giải để tạo ra một lời giải hợp lệ mới
* **Chọn lọc** được dùng để chọn các lời giải tối ưu hơn bằng cách sử dụng một **hàm thích nghi**
* **Đột biến** được đưa vào để làm mất ổn định quá trình tối ưu hóa và giúp chúng ta thoát khỏi cực tiểu cục bộ

Nếu muốn triển khai Thuật toán di truyền, bạn cần những điều sau:

 * Tìm một phương pháp mã hóa lời giải cho bài toán bằng cách sử dụng **gen** g&in;&Gamma;
 * Trên tập hợp các gen &Gamma; ta cần xác định **hàm thích nghi** fit: &Gamma;&rightarrow;**R**. Giá trị hàm nhỏ hơn tương ứng với lời giải tốt hơn.
 * Xác định **phép lai ghép** cơ chế kết hợp hai gen để tạo ra một lời giải hợp lệ mới, crossover: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Xác định **đột biến** cơ chế đột biến, mutate: &Gamma;&rightarrow;&Gamma;.

Trong nhiều trường hợp, lai ghép và đột biến là những thuật toán khá đơn giản để thao tác trên gen dưới dạng chuỗi số hoặc vectơ bit.

Cách triển khai cụ thể của thuật toán di truyền có thể khác nhau tùy trường hợp, nhưng cấu trúc tổng thể như sau:

1. Chọn quần thể ban đầu G&subset;&Gamma;
2. Chọn ngẫu nhiên một trong các phép toán sẽ được thực hiện ở bước này: lai ghép hoặc đột biến
3. **Lai ghép**:
  * Chọn ngẫu nhiên hai gen g<sub>1</sub>, g<sub>2</sub> &in; G
  * Tính phép lai ghép g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Nếu fit(g)<fit(g<sub>1</sub>) hoặc fit(g)<fit(g<sub>2</sub>) - thay gen tương ứng trong quần thể bằng g.
4. **Đột biến** - chọn ngẫu nhiên gen g&in;G và thay thế nó bằng mutate(g)
5. Lặp lại từ bước 2 cho đến khi giá trị fit đủ nhỏ hoặc đạt đến giới hạn số bước.

## Các bài toán thường gặp

Các bài toán thường được giải bằng Thuật toán di truyền bao gồm:

1. Tối ưu hóa lịch trình
1. Đóng gói tối ưu
1. Cắt tối ưu
1. Tăng tốc tìm kiếm vét cạn

## ✍️ Bài tập: Thuật toán di truyền

Tiếp tục học với các sổ tay sau:

Truy cập [sổ tay này](Genetic.ipynb) để xem hai ví dụ về việc sử dụng Thuật toán di truyền:

1. Chia kho báu công bằng
1. Bài toán 8 quân hậu

## Kết luận

Thuật toán di truyền được sử dụng để giải quyết nhiều bài toán, bao gồm các bài toán hậu cần và tìm kiếm. Lĩnh vực này được lấy cảm hứng từ nghiên cứu kết hợp các chủ đề trong Tâm lý học và Khoa học máy tính. 

## 🚀 Thử thách

“Thuật toán di truyền dễ triển khai, nhưng hành vi của chúng lại khó hiểu.” [nguồn](https://wikipedia.org/wiki/Genetic_algorithm) Hãy nghiên cứu để tìm một cách triển khai thuật toán di truyền, chẳng hạn như giải câu đố Sudoku, rồi giải thích cách hoạt động bằng bản phác thảo hoặc lưu đồ.

## [Bài kiểm tra sau bài giảng](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Ôn tập & Tự học

Xem [video tuyệt vời này](https://www.youtube.com/watch?v=qv6UVOQ0F44) nói về cách máy tính có thể học chơi Super Mario bằng mạng nơ-ron được huấn luyện bằng thuật toán di truyền. Chúng ta sẽ tìm hiểu thêm về cách máy tính học chơi những trò chơi như vậy [trong phần tiếp theo](../22-DeepRL/README.md).

## [Bài tập: Phương trình Diophantine](Diophantine.ipynb)

Mục tiêu của bạn là giải một phương trình được gọi là **phương trình Diophantine** - một phương trình có nghiệm nguyên. Ví dụ, hãy xét phương trình a+2b+3c+4d=30. Bạn cần tìm các nghiệm nguyên thỏa mãn phương trình này.

*Bài tập này được lấy cảm hứng từ [bài đăng này](https://habr.com/post/128704/).*

Gợi ý:

1. Bạn có thể xem các nghiệm nằm trong khoảng [0;30]
1. Hãy dùng danh sách các giá trị nghiệm làm gen

Sử dụng [Diophantine.ipynb](Diophantine.ipynb) làm điểm bắt đầu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->