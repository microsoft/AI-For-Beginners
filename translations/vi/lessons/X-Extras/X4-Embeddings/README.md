# So sánh các embedding bằng mô hình cục bộ

Chào mừng! Phần bổ sung tùy chọn này đi kèm với [bài học 14, Embeddings](../../5-NLP/14-Embeddings/README.md). Phần này cho phép bạn thử một **mô hình embedding** (một mô hình biến câu thành danh sách các con số) trên máy tính của riêng bạn bằng Foundry Local. Lộ trình bắt buộc không cần tài khoản, khóa hay thanh toán; mô hình chỉ được tải xuống khi bạn đồng ý.

Bạn sẽ so sánh hai cách đo độ giống nhau giữa hai câu. Cách thứ nhất là **túi từ** đơn giản, chỉ đếm các từ dùng chung. Cách thứ hai là một mô hình embedding thực sự. Cả hai đều được chấm điểm trên cùng 20 câu hỏi hỗ trợ khóa học do chúng tôi tự tạo, để bạn có thể tự thấy mỗi cách mắc lỗi ở đâu.

Không bài học nào khác phụ thuộc vào bài này, vì vậy bạn có thể bỏ qua lúc này và quay lại bất cứ khi nào muốn.

## Bạn sẽ học được gì

* Cách chuyển văn bản thành vector bằng mô hình embedding cục bộ và hình dạng của một vector gồm 1024 số
* Cách đo độ tương đồng của hai đoạn văn bản bằng **độ tương đồng cosine**
* Cách xây dựng mô hình cơ sở túi từ chỉ với vài dòng Python để có thứ dùng làm đối chiếu với mô hình embedding
* Cách chấm điểm một phương pháp bằng **láng giềng gần nhất, bỏ từng mục một**, và lý do điểm số cần có *mẫu số* (“15 trên 20”, chứ không phải phần trăm đơn thuần)
* Cách tự đọc một câu trả lời sai và xác định ai mắc lỗi: phương pháp, nhãn hay dữ liệu

## Một số thuật ngữ

| Từ | Ý nghĩa trong bài này |
|---|---|
| embedding | danh sách các con số biểu thị ý nghĩa của văn bản, do một mô hình tạo ra |
| vector | bất kỳ danh sách số nào; ở đây là 1024 số cho embedding và 232 số đếm từ cho túi từ |
| độ tương đồng cosine | một con số từ -1 đến 1 thể hiện hai vector cùng hướng đến mức nào; số càng cao thì càng giống nhau |
| túi từ | đếm tần suất xuất hiện của từng từ và bỏ qua thứ tự |
| láng giềng gần nhất | mục khác *khác* giống nhất |
| bỏ từng mục một | mỗi câu hỏi được so sánh với 19 câu còn lại, không bao giờ so sánh với chính nó |
| nhãn chuẩn | câu trả lời mà chúng tôi xác định là đúng trước khi bất kỳ phương pháp nào xem câu hỏi |
| mẫu số | tổng số dùng làm cơ sở cho điểm số: trong “15 trên 20”, mẫu số là 20 |
| bí danh | tên gọi ngắn của một mô hình trong danh mục Foundry Local |

## Trước khi bắt đầu

| Bạn cần gì | Chi tiết |
|---|---|
| Python | 3.11 đến 3.14, phạm vi mà SDK được ghim phiên bản khai báo hỗ trợ |
| Dung lượng đĩa | khoảng 300 MB cho các gói Python, cộng thêm 495 MB để tải mô hình (trong lần chạy của chúng tôi, mô hình chiếm 511 MB trên đĩa) |
| Bộ nhớ | trong lần chạy của chúng tôi, tập lệnh sử dụng tối đa khoảng 1,6 GB (1556 MB) |
| Thời gian | hãy dành vài phút. Trong các lần chạy của chúng tôi, việc embedding 36 câu trên CPU mất 32 đến 53 giây; toàn bộ tập lệnh mất 37 đến 58 giây khi mô hình đã được tải xuống |
| Tài khoản, khóa hay thanh toán | không cần |
| Đã thử nghiệm trên | Máy tính xách tay Windows 11 x64, chạy mô hình trên CPU (xem Khác biệt giữa các nền tảng) |

Nếu bạn chưa thiết lập Python cho khóa học, hãy bắt đầu với [Cách chạy mã](../../0-course-setup/how-to-run.md).

## Cài đặt

Mở cửa sổ dòng lệnh trong thư mục này (`lessons/X-Extras/X4-Embeddings`) và tạo một **môi trường ảo**, thư mục riêng chứa các gói.

Trên Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

Trên macOS hoặc Linux (chúng tôi chỉ thử nghiệm các lệnh Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` chứa một dòng: `foundry-local-sdk==2.4.1; python_version < "3.15"`. `==` cố định một phiên bản có chủ đích: đây là phiên bản chúng tôi đã thử nghiệm và [bài học X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) giải thích vì sao phiên bản mới hơn không đương nhiên tốt hơn. Chúng tôi chưa thử bài thực hành này với SDK 2.5.0. Dấu đánh dấu `python_version < "3.15"` ngăn pip chạy trên phiên bản Python mà SDK không hỗ trợ, sau đó tập lệnh dừng lại và hiển thị thông báo rõ ràng. Gói này là `foundry-local-sdk`; một gói có tên `foundry-local` là một thứ khác.

## Xem trước khi tải xuống

Mô hình là một tệp lớn, vì vậy bài thực hành này không bao giờ tự ý tải xuống. Trước tiên, hãy xem danh mục của bạn có những gì (thao tác này không tải xuống gì cả):

```powershell
python 01_compare_embeddings.py --list
```

*Ví dụ lần chạy ngày 2026-12-12, máy tính xách tay Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Hãy dùng mô hình nhỏ hơn. Mô hình 8b lớn hơn mười lần, và chúng tôi chưa chạy thử nó. Cố ý không đặt bí danh mặc định: bạn chọn mô hình.

Sau đó chạy tập lệnh với bí danh đó. Nếu thiếu mô hình và bạn chưa đồng ý, tập lệnh sẽ in thông tin, báo rằng chưa tải xuống gì rồi dừng với mã thoát 2:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Để đồng ý, hãy thêm cờ. Quá trình tải xuống chỉ diễn ra một lần:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Ghi chú về bước kiểm tra mô hình của khóa học

Khóa học có một bước [kiểm tra sơ bộ mô hình](../../../etc/model-preflight/README.md) để kiểm tra mô hình trước khi bài học sử dụng. Với `qwen3-embedding-0.6b` bước này chấp nhận thông tin trong danh mục (một biến thể CPU, 495 MB, `apache-2.0`, một nguồn công khai), nhưng các phép kiểm tra trực tiếp chỉ biết cách kiểm tra mô hình chat hoặc mô hình gọi công cụ. Bước này không thể kiểm tra mô hình embedding và không bao giờ tải xuống mô hình. Vì vậy, bài thực hành tự kiểm tra trực tiếp cho bài này: tập lệnh từ chối mô hình có tác vụ không phải là `embeddings` hoặc giấy phép không phải là `apache-2.0` hoặc `mit`, và chúng tôi đã chạy thử một lần với mô hình thật (xem Những gì chúng tôi đã thử nghiệm).

## Bước 1: Dự đoán trước

Mở `support_questions.json`. Tệp này có 20 câu hỏi tự tạo, mỗi câu có một nhãn chuẩn: `setup`, `notebook`, `concept`, `ethics` hoặc `other`. Ví dụ, “Sự khác biệt giữa overfitting và underfitting là gì?” thuộc loại `concept`.

Trước khi chạy bất cứ thứ gì, hãy ghi lại dự đoán: trong 20 câu hỏi, có bao nhiêu câu sẽ có láng giềng gần nhất cùng *nhãn* với túi từ và với mô hình embedding? Sau đó chạy bài thực hành và so sánh.

## Bước 2: Chạy thử

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Tập lệnh thực hiện năm việc theo thứ tự sau:

1. in thông tin mô hình và kiểm tra thông tin đó;
2. embedding 20 câu hỏi và 16 câu từ `pairs.json` trong một yêu cầu, rồi in hình dạng và thời gian;
3. tạo vector túi từ cho cùng các văn bản (với vốn từ vựng gồm 232 từ);
4. với mỗi câu hỏi, tìm câu hỏi khác giống nhất *khác* bằng từng phương pháp và kiểm tra nhãn chuẩn;
5. in điểm số của từng phương pháp, bảng các cặp và những câu hỏi cần xem lại.

Các tùy chọn hữu ích: `--limit 10` chỉ sử dụng 10 câu hỏi đầu tiên (khi đó điểm số được tính trên 10), và `--results-json out.json` lưu điểm số cùng thời gian chạy, không lưu vector.

*Ví dụ lần chạy (trích đoạn), máy tính xách tay Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

Trong bốn lần chạy trên cùng một máy tính, điểm số của cả hai phương pháp đều giống nhau (7 trên 20 và 15 trên 20); chỉ thời gian chạy thay đổi. Đây là **một** thí nghiệm nhỏ: xem Giới hạn cần biết.

## Bước 3: Cùng ý nghĩa hay cùng từ ngữ?

`pairs.json` có 8 cặp câu tự tạo. Bốn cặp cùng ý nghĩa nhưng có ít từ chung (`same_meaning`), còn bốn cặp có từ chung nhưng khác ý nghĩa (`shared_words`). Tập lệnh in độ tương đồng cosine của từng cặp theo cả hai phương pháp:

| Cặp | Loại | Túi từ | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Với bốn cặp `same_meaning` embedding cho giá trị cao hơn túi từ trong cả bốn lần. Với p05 và p06, túi từ cho giá trị cao hơn dù ý nghĩa khác nhau. Hãy xem kỹ p07 và p08: embedding chấm p07 là 0.964, một giá trị cao đối với một cặp được chúng tôi gán nhãn là *không* cùng ý nghĩa. Đây là kết quả đáng để xem xét, không phải che giấu: hãy mở `pairs.json` và quyết định xem cặp câu, nhãn của chúng tôi hay mô hình là bên có lỗi. Cũng cần lưu ý rằng giá trị cosine của các mô hình khác nhau nằm trên các thang đo khác nhau, vì vậy 0.6 từ mô hình này không có nghĩa giống 0.6 từ mô hình khác.

## Bước 4: Tự đọc một lỗi

Trong lần chạy của chúng tôi, phương pháp embedding mắc 5 lỗi: q03↔q04, q06, q08 và q10. Ví dụ, q03 (“Sự khác biệt giữa overfitting và underfitting là gì?”, nhãn chuẩn `concept`) có q04 (“Một tập dữ liệu huấn luyện không đại diện đầy đủ cho một số nhóm có thể dẫn đến kết quả bất công như thế nào?”, nhãn chuẩn `ethics`) làm láng giềng gần nhất, với độ tương đồng cosine là 0.581; q04 cũng trỏ ngược lại q03. Cả hai câu hỏi đều nói về cách một mô hình học từ dữ liệu, nên người đọc có thể tranh luận về các nhãn này.

Hãy chọn một lỗi của riêng bạn và tự hỏi ba điều: liệu *mô hình* có sai không, liệu *nhãn* có thể tranh luận không, hay *dữ liệu* quá ít để phương pháp tìm được láng giềng tốt hơn? Hãy viết một câu trả lời cho mỗi câu hỏi. Chỉ trường hợp đầu tiên mới là lỗi của mô hình.

## Cách đọc kết quả

* **Điểm số là số lượng tính trên một mẫu số.** “15 trên 20” nghĩa là trong 20 câu hỏi, có 15 câu có láng giềng gần nhất cùng nhãn.
* **Mỗi `ERR` hàng** hiển thị câu hỏi, láng giềng gần nhất và độ tương đồng cosine. Hãy kiểm tra nhãn chuẩn của láng giềng đó.
* **Tập lệnh cố ý kết thúc bằng cảnh báo:** đây là một lần chạy trên một tập dữ liệu nhỏ và không cho biết phương pháp nào tốt hơn.

## Bài tập

1. **Thay đổi vốn từ vựng.** Trong `embedding_tools.py`, tìm `tokenize` và khiến chương trình loại bỏ các từ `the`, `a`, `is`, `how` và `i`. Chạy các bài kiểm tra ngoại tuyến, sau đó chạy bài thực hành. Điểm túi từ có thay đổi không? Hãy báo cáo điểm số cùng mẫu số.
2. **Viết một cặp mới.** Thêm cặp thứ chín vào `pairs.json` mà bạn dự đoán túi từ sẽ phân loại sai còn embedding sẽ phân loại đúng. Chạy bài thực hành. Dự đoán của bạn có đúng không?
3. **Thay đổi nhãn.** Sao chép `support_questions.json` sang một tệp mới, thay đổi một nhãn chuẩn mà bạn cho là có thể tranh luận, rồi chạy với `--questions your-file.json`. Điểm số thay đổi thế nào, và điều đó cho bạn biết gì về điểm số trên 20 mục?
4. **Dùng `--limit`.** Chạy với `--limit 10`. Vì sao điểm số trên 10 không thể so sánh với điểm số trên 20?
5. **Thử mô hình còn lại.** Nếu có đủ dung lượng đĩa cho 5773 MB, hãy chạy `--list` rồi chạy bí danh 8b với `--consent-download`. Hãy so sánh *các loại* lỗi. Đừng bao giờ so sánh vector của mô hình này với vector của mô hình khác.

## Giới hạn cần biết

* **20 câu hỏi là quá ít để làm chuẩn đánh giá.** Thêm hoặc bớt một câu trả lời đúng sẽ làm điểm số thay đổi 5 điểm phần trăm. Cùng một nhóm tác giả đã viết cả câu hỏi lẫn nhãn.
* **Một lần chạy không chứng minh được phương pháp nào tốt hơn.** Kết quả chỉ đúng với mô hình, dữ liệu và máy tính này.
* **Túi từ ở đây là mô hình cơ sở đơn giản nhất có thể.** Một mô hình cơ sở tốt hơn (chẳng hạn mô hình tính trọng số cho các từ hiếm) có thể cho kết quả tốt hơn, nhưng chúng tôi chưa thử mô hình đó.
* **Không thể so sánh các vector từ những mô hình khác nhau** với nhau, vì các con số mang ý nghĩa khác nhau.
* **Chỉ dùng dữ liệu giả.** Không dán tin nhắn thật của người học hoặc bất kỳ nội dung bảo mật nào vào mô hình trừ khi bạn có quyền làm vậy. Các lời nhắc vẫn ở trên máy tính của bạn vì tập lệnh không gọi mạng để nhúng văn bản. Việc tải mô hình xuống cần có mạng và SDK vẫn có thể kết nối mạng để tải các thành phần riêng. Chúng tôi không kiểm tra lưu lượng mạng.
* **Kiểm tra giấy phép.** Phòng thực hành chỉ chấp nhận các mô hình có siêu dữ liệu ghi `apache-2.0` hoặc `mit`. Siêu dữ liệu là tuyên bố của nhà phát hành.

## Chi phí và An toàn

| Hạng mục | Điều cần biết |
|---|---|
| Chi phí | không mất phí. Không cần tài khoản, khóa hay dịch vụ lưu trữ |
| Tải xuống | một lần, khoảng 495 MB cho `qwen3-embedding-0.6b` (khoảng 511 MB trên đĩa trong lần chạy của chúng tôi) |
| Bộ nhớ | đạt đỉnh khoảng 1,6 GB trong lần chạy của chúng tôi |
| Thời gian CPU | 32 đến 53 giây để nhúng 36 câu trong bốn lần chạy của chúng tôi |
| Vị trí lưu mô hình | trong thư mục bộ nhớ đệm có tên theo phòng thực hành: `.ai-for-beginners-x4` trong thư mục người dùng của bạn, khi bạn không truyền `--cache-dir` |
| Cách xóa | đóng mọi chương trình đang sử dụng mô hình, rồi xóa thư mục đó. Trên Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. Trên macOS hoặc Linux: `rm -rf ~/.ai-for-beginners-x4`. Hãy kiểm tra đường dẫn trước vì thao tác xóa không thể hoàn tác |

## Khắc phục sự cố

| Điều bạn thấy | Nguyên nhân | Cách xử lý |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Hoặc pip hiển thị `Ignoring foundry-local-sdk: markers ...` | Phiên bản Python của bạn mới hơn những phiên bản SDK hỗ trợ | Tạo môi trường ảo bằng Python 3.11 đến 3.14 rồi cài đặt lại |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK không có trong môi trường chạy tập lệnh | Cài đặt các phần phụ thuộc vào môi trường đó |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Bí danh bị viết sai hoặc danh mục của bạn không liệt kê bí danh đó | Chạy `--list` và sao chép một bí danh từ đó. Không có gì được tải xuống |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Đây là bước xác nhận đồng ý, không phải lỗi | Đồng ý với `--consent-download` |
| `cached: False` dù bạn đã tải mô hình xuống | SDK đã tìm trong một thư mục khác | Thêm `--cache-dir <folder with your downloaded models>` |
| Lần chạy mất một phút hoặc lâu hơn | Nhúng trên CPU chậm, và máy tính đang bận sẽ chậm hơn | Chờ và đóng các chương trình bạn không cần |
| Điểm số của bạn khác với các ví dụ | Phiên bản SDK, tệp mô hình hoặc phần cứng khác | So sánh các con số *với mẫu số tương ứng* và các loại lỗi |

## Khác biệt giữa các nền tảng

Theo tài liệu của Microsoft, Foundry Local hỗ trợ Windows, macOS (Apple silicon) và Linux. **Chúng tôi chạy phòng thực hành này trên máy tính xách tay Windows 11 x64, với mô hình chạy trên CPU.** Chúng tôi chưa chạy trên macOS hoặc Linux, cũng chưa dùng các biến thể GPU hay NPU. Phòng thực hành chủ ý yêu cầu biến thể CPU để mọi người học đều có cùng kiểu lần chạy.

Trang Microsoft Learn “Generate text embeddings with Foundry Local” trình bày cách có vẻ mới hơn để đọc một embedding (một `embedding.dimensions` thuộc tính). Thuộc tính đó không có trong SDK 2.4.1 đã ghim phiên bản, vì vậy phòng thực hành này tự giải mã các số thô trong `01_compare_embeddings.py`. Nếu chuyển sang SDK mới hơn, hãy chạy lại các bài kiểm tra ngoại tuyến và phòng thực hành.

## Những gì đã kiểm thử và chưa kiểm thử

| Nội dung | Cách thức | Trạng thái |
|---|---|---|
| Toán học, túi từ, láng giềng gần nhất, chấm điểm, định dạng, bộ điều hợp SDK với SDK giả, luồng xác nhận đồng ý, các tài liệu | Các bài kiểm tra ngoại tuyến, không cần SDK hay mô hình: `python -W error -m unittest discover -s tests`, trên Windows 11 x64 | Đã chạy: 70 bài kiểm tra đạt trên Python 3.11.18, 3.12.16, 3.13.14 và 3.14.10 |
| Mô hình thực | Tập lệnh, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: bốn lần chạy, lần đầu có tải xuống | Đã chạy |
| `--list`, bí danh không xác định và nhánh xác nhận đồng ý (thư mục bộ nhớ đệm trống, không có gì được tải xuống) | Python 3.13.14 | Đã chạy |
| Mô hình 8b | | **Chưa chạy** |
| macOS, Linux, GPU và NPU | | **Chưa chạy** |
| SDK 2.5.0 | | **Chưa chạy** |
| Các lệnh bash trong README này | | **Chưa chạy** |
| Các bước kiểm tra trước của khóa học trên mô hình này | Các bước kiểm tra danh mục đã đạt; các bước kiểm tra trực tiếp không áp dụng cho mô hình nhúng (xem ghi chú ở trên) | Đã chạy một phần |

## Chạy các bài kiểm tra ngoại tuyến

```powershell
python -W error -m unittest discover -s tests
```

Các bài kiểm tra không cần SDK hay mô hình và chạy chưa đến một giây.

## Tiếp theo nên làm gì

Nếu bạn muốn thử một mô hình lưu trữ thay thế, hãy xem [tài liệu bổ sung về Microsoft Foundry](../X3-Foundry/README.md). Cách này cần đăng ký Azure và có thể tốn phí; phòng thực hành này không phụ thuộc vào nó. Để chạy cục bộ một mô hình trò chuyện nhỏ, hãy xem [tài liệu bổ sung về Foundry Local](../X2-FoundryLocal/README.md).

## Các tệp trong thư mục này

| Tệp | Nội dung |
|---|---|
| `README.md` | Phòng thực hành này |
| `01_compare_embeddings.py` | Tập lệnh dòng lệnh và bộ điều hợp Foundry Local |
| `embedding_tools.py` | Mã trợ giúp: cosine, túi từ, láng giềng gần nhất, chấm điểm, định dạng |
| `support_questions.json` | 20 câu hỏi giả cùng nhãn chuẩn tương ứng (cùng tệp như trong X2) |
| `pairs.json` | 8 cặp câu giả |
| `requirements.txt` | SDK đã ghim phiên bản |
| `tests/test_tools.py` | Các bài kiểm tra ngoại tuyến cho mã trợ giúp và dữ liệu |
| `tests/test_lab.py` | Các bài kiểm tra ngoại tuyến cho tập lệnh, dùng SDK giả |
| `tests/test_docs.py` | Các bài kiểm tra ngoại tuyến để giữ cho README và mã luôn đồng bộ |

## Tài liệu tham khảo

* [Tạo embedding văn bản bằng Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [Foundry Local là gì?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Tài liệu tham khảo SDK Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Bài học 14: Embedding](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->