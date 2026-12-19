# Thực thi notebook có thể tái lập

Trình chạy này giúp cộng tác viên cho biết những ô notebook nào thực sự đã chạy, bằng cách ghi lại
bản sửa đổi mã nguồn và môi trường Python nào đã được sử dụng. Trình chạy lưu các bản sao notebook đã thực thi
và một báo cáo JSON mà không thay thế notebook nguồn.

Thực thi thành công không chứng minh chất lượng mô hình. Hãy xem xét mục tiêu học tập,
phương pháp đánh giá và kết quả đo được, cũng như báo cáo thực thi.
Các thư mục bản dịch luôn bị loại trừ.

## Chuẩn bị một môi trường biệt lập

Sử dụng phiên bản Python được bài học bạn đang xem xét hỗ trợ. Môi trường ảo
giúp các gói của môi trường đó tách biệt với những bài học khác và với Python trên hệ thống
của bạn. Trước tiên, hãy cài đặt các phần phụ thuộc tương thích với bài học, sau đó cài đặt các công cụ
của bộ kiểm thử từ thư mục này.

Ví dụ, từ thư mục gốc của kho lưu trữ trong PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Hãy sử dụng nguồn gói hoặc trình bao bọc định tuyến đã được tổ chức của bạn phê duyệt để cài đặt.
Không đưa URL nguồn cấp gói nội bộ hoặc thông tin xác thực vào các tệp requirements.
Trình chạy không cài đặt gói hoặc tải mã PR xuống thay bạn.

Các công cụ của bộ kiểm thử không bao gồm PyTorch, TensorFlow, bộ dữ liệu hoặc trọng số mô hình.
Hãy dùng một môi trường riêng cho mỗi ngăn xếp phụ thuộc không tương thích. Đừng trộn
môi trường bài học TensorFlow và PyTorch chỉ để chạy tất cả các bộ kiểm thử bằng một
lệnh.

## Chạy toàn bộ notebook

Trước tiên, hãy xem lại mã trong notebook: việc thực thi có thể tải dữ liệu xuống, tạo tệp trong
thư mục bài học và truy cập môi trường của bạn. Trình chạy không phải là môi trường hộp cát.
Mỗi notebook được chạy bằng một kernel mới, sử dụng cùng tệp thực thi Python khởi chạy
trình chạy, bất kể tên kernel đã lưu trong notebook là gì.

Thư mục gốc của mã nguồn có thể là bản checkout này hoặc một bản checkout riêng của đúng
bản sửa đổi PR. Hãy chọn một thư mục lưu bằng chứng mới **ở bên ngoài** bản checkout đó:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Dùng `--notebook` nhiều lần để chạy nhiều notebook. Hoặc chọn
một bộ kiểm thử được xác định trước:

| Bộ kiểm thử | Phạm vi mã nguồn | PR liên quan |
|---|---|---|
| `nlp` | Bảy notebook NLP dùng PyTorch, bao gồm GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | NER bằng PyTorch | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Giới thiệu về Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Nhúng Gensim | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Các bộ kiểm thử này xác định đường dẫn, chứ không xác định các cách triển khai đã được phê duyệt hoặc hợp nhất. Notebook
không có trong bản checkout đã chọn sẽ báo lỗi rõ ràng thay vì bị bỏ qua.
Trỏ `--root` đến bản checkout PR phù hợp đã được xem xét khi kiểm thử phần bổ sung.
Giữ tập lệnh của bộ kiểm thử trên nhánh này và chạy tập lệnh với mã nguồn riêng đó:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` là giới hạn tính bằng giây **cho mỗi ô**, bao gồm cả quá trình huấn luyện/tải xuống
ô. Lỗi hoặc hết thời gian chờ khiến lệnh thoát với mã khác 0 và giữ lại notebook đã thực thi một phần.
Các thư mục lưu bằng chứng hiện có sẽ không bao giờ bị ghi đè.
Các thẻ notebook như `skip-execution` hoặc `raises-exception` không che giấu lỗi.

## Diễn giải trung thực kết quả chạy thử nhanh

Lượt chạy thử nhanh chỉ thực thi một vài ô mã không rỗng đầu tiên. Cách này có thể nhanh chóng phát hiện
lỗi nhập hoặc lỗi thiết lập, nhưng không chứng minh rằng quá trình huấn luyện,
đánh giá hoặc các bài tập về sau hoạt động.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Báo cáo ghi là `smoke_passed`, không bao giờ là `passed`, ngay cả khi notebook ngắn hơn
giới hạn chạy thử nhanh. Lượt chạy đầy đủ không bao giờ chấp nhận `--max-cells`. Cả hai chế độ đều không
âm thầm viết lại mô hình, giảm số epoch hoặc thay thế tài nguyên không có sẵn.

## Diễn giải bằng chứng

Đọc `report.json` cùng với các notebook đã thực thi trong `notebooks/`.
Báo cáo bao gồm bản sửa đổi Git và cờ cho biết có thay đổi chưa cam kết, mã băm SHA-256 của mã nguồn, tệp thực thi
Python,/phiên bản, các phiên bản gói đã cài đặt, seed được yêu cầu,/thiết bị, số lượng ô,
thời gian đã trôi qua, tính nhất quán của các phần phụ thuộc và lỗi thực thi.

Trình chạy xóa các đầu ra đã lưu trước khi thực thi, yêu cầu `pip check` phải vượt qua,
mặc định sử dụng thiết lập CUDA hiển thị CPU và đặt seed cho Python cùng mọi gói
NumPy/và PyTorch đã cài đặt trước mỗi notebook. Dùng `--device auto` để giữ nguyên khả năng hiển thị GPU của
môi trường và `--seed` để thay đổi seed ban đầu. Mã trong notebook
có thể ghi đè các thiết lập đó; hãy ghi lại hành vi này. Chỉ riêng seed ngẫu nhiên không
đảm bảo kết quả giống hệt nhau giữa các phần cứng, phiên bản gói hoặc bộ dữ liệu.

Để tái lập, hãy dùng một bản checkout sạch và lưu giữ đặc tả môi trường tương thích
cũng như danh sách phiên bản. Cờ thay đổi là lời cảnh báo rằng
chỉ riêng commit không thể tái tạo mã nguồn: hãy lưu lại cả bản vá đã được xem xét.
Danh sách gói chứa tên/và phiên bản, chứ không chứa URL của kho đăng ký riêng tư.
Đầu ra đã thực thi và thông báo lỗi vẫn có thể chứa thông tin nhạy cảm;
hãy xem xét các hiện vật trước khi chia sẻ chúng.

Hãy dùng các bước kiểm tra bổ sung sau cho những phần đóng góp đã được xem xét:

| Lĩnh vực | Bằng chứng cần kiểm tra ngoài việc thực thi thành công |
|---|---|
| Các phần phụ thuộc NLP | Phiên bản Python được hỗ trợ, quá trình phân giải phụ thuộc sạch, các mô hình thực sự được dùng và mọi lượt tải xuống vector đã huấn luyện trước bị lược bỏ. Lượt chạy đã sửa đổi hoặc một phần không tương đương với lượt chạy đầy đủ không thay đổi. |
| DQN | Phần thưởng huấn luyện/và đánh giá, số episode, seed và thời gian chạy CPU đã đo. Đừng suy luận rằng mô hình hội tụ chỉ vì không có ngoại lệ. |
| NER | Cách xử lý nhất quán các thẻ BIO không hợp lệ/hoặc mồ côi giữa bộ giải mã thực thể và khâu đánh giá; cần một ví dụ nhỏ, rõ ràng cùng điểm số cấp thực thể trên tập giữ lại. |
| Lightning | Các lệnh gọi thực tế đến vòng lặp huấn luyện, xác thực và kiểm thử; đầu ra của trình ghi/và biểu đồ. `trainer.fit(...)` không chạy qua vòng lặp kiểm thử. |
| Gensim | Các bài viết chỉ chứa từ không xác định, tạo lô rỗng và các phép nhúng ban đầu độc lập cho mỗi so sánh. |

Trình chạy ghi lại những gì đã xảy ra; nó không tự động chứng nhận các
kiểm tra khoa học này hoặc tuyên bố rằng các tổ hợp gói không được hỗ trợ là an toàn.

## Kiểm thử bộ chạy

Các bài kiểm thử trình chạy thực thi những notebook nhỏ được tạo trong các kho Git tạm thời.
Các bài kiểm thử logic bài học bổ sung tải các định nghĩa thực tế từ notebook giới thiệu
PyTorch và thuật toán di truyền, đồng thời dùng các đối tượng tensor mô phỏng nhẹ
khi cần. Chúng cần các phần phụ thuộc của bộ kiểm thử, nhưng không cần gói ML,
bộ dữ liệu hoặc tải xuống mô hình.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Các bài kiểm thử bao phủ việc bảo toàn mã nguồn, lựa chọn trình thông dịch và/thư mục làm việc,
kernel mới, lỗi và thời gian chờ của ô hiển thị rõ ràng, notebook bị thiếu,
báo cáo chạy thử nhanh minh bạch, xung đột phụ thuộc và các đường dẫn bị loại trừ.
Các kiểm tra bài học bao gồm cập nhật gradient của/tham số, thuật toán quay lui cho bài toán N quân hậu và
đầu ra của các mô hình phân đoạn PyTorch. Với trường hợp cuối, chúng đọc
mã nguồn notebook và kiểm tra rằng các mô hình trả về điểm số thô, như hàm mất mát và
ngưỡng mặt nạ yêu cầu. Các kiểm tra này không xác nhận việc thực thi PyTorch thực tế hoặc
mức độ hội tụ của quá trình huấn luyện.

Các kiểm thử hồi quy cho trình trợ giúp NLP và NER cũng cần NumPy trong các phần phụ thuộc của bài học,
nhưng không cần PyTorch, TensorFlow, bộ dữ liệu hoặc tải xuống mô hình:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Các kiểm tra này tải các hàm trợ giúp thực tế và các ô chuẩn bị,/đánh giá
trong notebook. Các đối tượng mô phỏng framework nhẹ kiểm tra hàm mất mát có trọng số theo mẫu, token không xác định, các phần tách câu giữ lại và mặt nạ padding; việc thực thi toàn bộ framework
vẫn là một bước xác thực riêng.
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->