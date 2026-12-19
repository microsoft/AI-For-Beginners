# Chạy mô hình ngôn ngữ nhỏ trên máy tính của bạn với Foundry Local

Chào mừng! Phần bổ sung tùy chọn này hướng dẫn bạn cách chạy một **mô hình ngôn ngữ** (một chương trình đọc văn bản và tạo văn bản) hoàn toàn **trên máy tính của chính bạn**. Phần học bắt buộc không cần tài khoản, khóa hay thanh toán; mô hình cũng chỉ được tải xuống khi bạn đồng ý.

Bạn sẽ giao cho mô hình hai nhiệm vụ nhỏ. Đầu tiên, mô hình phân loại 20 câu hỏi giả định về hỗ trợ khóa học thành năm nhãn, rồi bạn sẽ **chấm điểm** các câu trả lời bằng những quy tắc Python thông thường. Thứ hai, mô hình trả lời một câu hỏi bằng cách yêu cầu một hàm tra cứu nhỏ, chỉ đọc (một **công cụ**) cho biết bài học nào đề cập đến một chủ đề. Mô hình rất nhỏ sẽ mắc nhiều lỗi, và đó chính là mục đích của bài học này: bạn sẽ đo lường các lỗi, tự đọc một số lỗi và quyết định có thể tin tưởng mô hình đến mức nào.

Không có bài học nào khác phụ thuộc vào bài này, vì vậy bạn có thể bỏ qua và quay lại bất cứ lúc nào.

## Bạn sẽ học được gì

* Foundry Local là gì và cách chạy mô hình bằng Python SDK của nó
* Cách xem thông tin về mô hình (kích thước, giấy phép, thiết bị) *trước khi* đồng ý tải xuống
* Cách gửi một tin nhắn trò chuyện và đọc câu trả lời, số lượng token cũng như thời gian thực hiện
* Cách chấm điểm mô hình trên 20 câu hỏi có nhãn, và vì sao điểm số cần có *mẫu số* (“6 trên 20”, chứ không chỉ là phần trăm)
* Cách tự xem lại một câu trả lời sai và quyết định đó là lỗi của mô hình, nhãn còn có thể tranh luận hay vấn đề ở bộ chấm điểm
* Cách để mô hình gọi công cụ một cách an toàn: kiểm tra đối số, chạy hàm chỉ đọc, gửi kết quả lại

## Foundry Local là gì?

**Foundry Local** là một môi trường chạy của Microsoft để chạy mô hình AI trên thiết bị của bạn. Nó cung cấp Python **SDK** (bộ công cụ phát triển phần mềm: gói cho phép mã của bạn sử dụng nó), danh mục các mô hình được chuẩn bị cho máy tính thông thường và khả năng tự động tận dụng phần cứng của bạn, với CPU làm phương án dự phòng. Mỗi mô hình có thể có một số *biến thể*. Biến thể là một bản dựng của mô hình dành cho một loại phần cứng: bộ xử lý (CPU), card đồ họa (GPU) hoặc bộ xử lý thần kinh (NPU). Bài học này luôn yêu cầu biến thể CPU để mọi người học đều chạy cùng một kiểu.

Với SDK, mô hình chạy **bên trong chương trình Python của bạn**, nên bạn không cần khởi chạy một máy chủ riêng. Foundry Local cũng có công cụ dòng lệnh (vẫn đang ở giai đoạn xem trước) và một máy chủ web cục bộ tùy chọn. Bài học này không dùng cả hai.

Quyền riêng tư có được bảo đảm không? Tài liệu của Microsoft cho biết lời nhắc và câu trả lời được xử lý trên thiết bị, nhưng Foundry Local vẫn có thể dùng mạng để tải mô hình và thành phần xuống cũng như phục vụ chẩn đoán tùy chọn. Công cụ này không cần đăng ký Azure. Chạy cục bộ giúp văn bản của bạn ở lại trên máy tính, nhưng không bảo đảm mô hình chính xác hay vô hại, vì vậy hãy đọc mục Sử dụng có trách nhiệm trước khi dùng mô hình cho việc thực tế.

Một số thuật ngữ được dùng trong bài học này:

| Từ | Ý nghĩa ở đây |
|---|---|
| mô hình | tệp số lớn biến văn bản của bạn thành câu trả lời |
| bí danh | tên ngắn của một mô hình trong danh mục, chẳng hạn như `qwen2.5-0.5b` (có nghĩa là `0.5b` khoảng nửa tỷ số có thể điều chỉnh, rất nhỏ so với các mô hình đứng sau những dịch vụ trò chuyện lưu trữ) |
| token | một mẩu văn bản nhỏ, thường là một từ ngắn hoặc một phần của từ |
| nhãn chuẩn | câu trả lời mà chúng ta đã xác định là đúng *trước khi* bất kỳ mô hình nào nhìn thấy câu hỏi |
| mẫu số | tổng số dùng làm căn cứ cho điểm: trong “6 trên 20”, mẫu số là 20 |
| công cụ | một hàm thông thường mà mô hình có thể *yêu cầu* mã của bạn chạy |

## Trước khi bắt đầu

| Bạn cần gì | Chi tiết |
|---|---|
| Python | 3.11 đến 3.14, phạm vi mà SDK được ghim phiên bản khai báo hỗ trợ. Chúng tôi chạy bài học với mô hình thực trên Python 3.13.14 và chạy kiểm thử đơn vị trên mọi phiên bản trong phạm vi này (xem [Những gì chúng tôi đã kiểm thử và chưa kiểm thử](#what-we-tested-and-what-we-did-not)) |
| Dung lượng đĩa | khoảng 300 MB cho các gói Python, cộng thêm 822 MB cho mô hình chúng tôi đã kiểm thử sau khi bạn đồng ý tải xuống |
| Bộ nhớ | trong các lần chạy của chúng tôi, tập lệnh dùng tối đa khoảng 1,6 GB |
| Thời gian | dành ra vài phút. Trong các lần chạy của chúng tôi, SDK mất 20 đến 36 giây để khởi động và toàn bộ bài học mất 97 giây (lần chạy tập lệnh nhanh nhất của chúng tôi) đến 213 giây (lần chạy notebook) trên máy tính đang bận |
| Tài khoản, khóa hoặc thanh toán | không cần |
| Đã kiểm thử trên | máy tính xách tay Windows 11 x64, chạy mô hình trên CPU (xem Sự khác biệt giữa các nền tảng) |

Nếu bạn chưa thiết lập Python cho khóa học, hãy bắt đầu với [Cách chạy mã](../../0-course-setup/how-to-run.md).

## Cài đặt

Mở cửa sổ dòng lệnh trong thư mục này (`lessons/X-Extras/X2-FoundryLocal`) và tạo một **môi trường ảo**. Đó là một thư mục gói riêng, giúp bài học này không làm thay đổi các môi trường Python khác của bạn.

Trên Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

Trên macOS hoặc Linux (chúng tôi chỉ kiểm thử các lệnh Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` phải in ra phiên bản từ 3.11 đến 3.14. Nếu thay vào đó bạn dùng môi trường conda của khóa học, hãy chạy `python --version` ở đó, vì SDK này không cài đặt được trên các phiên bản cũ hơn hoặc mới hơn. `pip install -r requirements.txt` sau đó cài đặt SDK cùng những thành phần cần thiết; đây là bước cài đặt duy nhất. Bạn không cần cài công cụ dòng lệnh Foundry Local.

Tập lệnh không cần gì thêm. Để chạy **notebook** từ một môi trường ảo mới, môi trường đó cũng cần kernel notebook: hãy chạy `pip install ipykernel` ở đó (chúng tôi đã chạy notebook bằng `ipykernel` 7.4.0), hoặc dùng môi trường conda của khóa học, vốn đã có sẵn thành phần này.

### Vì sao dùng chính xác phiên bản SDK này?

`requirements.txt` chỉ chứa một dòng: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** cố ý ghim một phiên bản. Chúng tôi chọn phiên bản mới nhất vượt qua các bước kiểm tra, chứ không phải phiên bản mới nhất hiện có: vào ngày 2026-12-11, 2.5.0 là phiên bản mới nhất trên chỉ mục gói mà chúng tôi dùng. Trong một phép thử công cụ nhỏ không thuộc thư mục này (một công cụ thời tiết, rồi một yêu cầu thứ hai gửi kết quả của công cụ trở lại), phiên bản 2.4.1 đã dùng kết quả trong câu trả lời, nhưng phiên bản 2.5.0 thực hiện cùng lệnh gọi công cụ rồi trả lời “Tôi xin lỗi, nhưng tôi không thể hỗ trợ yêu cầu đó.” Chúng tôi chạy phép thử này trên 2.4.1 và 2.5.0 vào ngày 2026-12-11. Các bước kiểm tra trước đó với 2.2.1, 2.3.0, 2.3.1 và 2.4.0 cũng cho câu trả lời đúng, nhưng chúng tôi không thử lại các phiên bản đó. Trò chuyện thông thường hoạt động trên 2.5.0. Phép thử chỉ dùng một mô hình rất nhỏ nên chúng tôi không thể khẳng định các mô hình lớn hơn có bị ảnh hưởng hay không; chúng tôi cũng không chạy tập lệnh của bài học này trên 2.5.0. Chúng tôi ghim phiên bản 2.4.1. Nếu sau này muốn dùng SDK mới hơn, hãy chạy lại kiểm thử đơn vị và bước dùng công cụ trước khi tin cậy phiên bản đó.
* **`; python_version < "3.15"`** là một *ký hiệu*. Nó yêu cầu pip chỉ dùng dòng này trên Python cũ hơn 3.15, vì siêu dữ liệu của chính SDK cho biết SDK hỗ trợ Python 3.11 đến 3.14. Trên Python 3.15, pip in ra `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` và không cài đặt gì; sau đó tập lệnh sẽ dừng với thông báo rõ ràng (xem Khắc phục sự cố).
* Gói có tên là **`foundry-local-sdk`**. Một gói có tên `foundry-local` (mà không có `-sdk`) không phải SDK này, vì vậy đừng cài đặt nó.

### Kiểm tra bước cài đặt (Không tải mô hình nào xuống)

```powershell
python foundry_local_labeller.py --list
```

Thao tác này khởi chạy Foundry Local, in ra các mô hình mà bài học này có thể dùng và không tải mô hình nào xuống. Trong các lần chạy của chúng tôi, lần khởi động đầu tiên mất 20 đến 36 giây. Danh sách được giới hạn có chủ ý: mô hình phải ghi giấy phép là `apache-2.0` hoặc `mit`, phải có biến thể CPU và phải là mô hình văn bản dùng cho trò chuyện hoặc lập trình.

*Ví dụ lần chạy ngày 2026-12-11, máy tính xách tay Windows 11 x64, Python 3.13.14, SDK 2.4.1 (trích đoạn: ba dòng đầu ra thực tế của lệnh `--list` , bỏ qua các dòng còn lại):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Mỗi dòng hiển thị bí danh, kích thước tải xuống, SDK có tìm thấy mô hình trong thư mục đã kiểm tra hay không (`downloaded`), và danh mục có cho biết mô hình hỗ trợ gọi công cụ hay không. Thông tin cuối cùng là tuyên bố của nhà phát hành, không phải bằng chứng; vì vậy bài học kiểm tra bằng một lượt trao đổi thực tế trong mục “Để mô hình gọi công cụ”. Chúng tôi chỉ kiểm thử `qwen2.5-0.5b`. Các dòng còn lại giúp bạn xem danh mục của mình cung cấp những gì.

Ở đây `downloaded=no` được in ra dù mô hình đã có trên máy tính đó, vì chúng tôi chưa cho tập lệnh biết vị trí của các mô hình. Các mục “Xem trước khi tải xuống” và “Khắc phục sự cố” giải thích lý do.

## Xem trước khi tải xuống

Mô hình là một tệp lớn, vì vậy bài học không bao giờ được tải xuống mà bạn không hay biết. Bài học này không bao giờ làm vậy. Khi thiếu mô hình, tập lệnh luôn in thông tin trước rồi dừng; chỉ tải xuống nếu bạn thêm `--consent-download` (trong notebook, nếu bạn đổi `I_CONSENT_TO_DOWNLOAD` thành `True`).

| Tình huống | Điều gì xảy ra |
|---|---|
| Mô hình đã có trên máy tính | Không cần tải xuống và bài học tiếp tục |
| Thiếu mô hình và bạn chưa đồng ý | Tập lệnh in thông tin, cho biết không có gì được tải xuống rồi dừng với mã thoát 2 |
| Thiếu mô hình và bạn đã thêm `--consent-download` | Tập lệnh tải mô hình xuống, in một dòng cho mỗi 10 phần trăm tiến độ rồi tiếp tục |

Thông tin gồm bí danh, biến thể chính xác, thiết bị, kích thước tải xuống, giấy phép và thư mục nơi lưu tệp. Sau đây là những gì chúng tôi thấy trên máy tính có thư mục mô hình mặc định của SDK đang trống:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Ví dụ lần chạy ngày 2026-12-11, máy tính xách tay Windows 11 x64, Python 3.13.14, SDK 2.4.1, bí danh qwen2.5-0.5b (đầu ra thực tế, mã thoát 2, không tải gì xuống):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Hãy đọc thông tin này trước khi đồng ý. Kiểm tra xem bạn có đủ dung lượng đĩa và có chấp nhận dùng kết nối mạng hay không, đồng thời đọc giấy phép của mô hình. Giấy phép được liệt kê là tuyên bố của nhà phát hành, vì vậy hãy đọc giấy phép thực tế trước khi xây dựng bất cứ thứ gì dựa trên mô hình. Để đồng ý:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Chúng tôi không thực hiện tải xuống, vì mô hình đã có sẵn trên máy tính được sử dụng; do đó không có đầu ra tải xuống thực tế để trình bày. Kiểm thử đơn vị dùng mô hình giả để kiểm tra logic quyết định.

Nếu bạn đã tải mô hình bằng công cụ dòng lệnh Foundry Local, SDK có thể tìm ở thư mục khác với thư mục công cụ đó sử dụng. Quả đúng như vậy trên máy tính của chúng tôi: SDK cho biết `cached: False` cho đến khi chúng tôi thêm `--cache-dir <folder with your downloaded models>`. Lệnh `foundry cache location` của công cụ dòng lệnh hiển thị thư mục của nó.

## ✍️ Ví dụ: [Gắn nhãn câu hỏi và gọi công cụ bằng Foundry Local](X2-FoundryLocal.ipynb)

Mở [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) notebook và chạy từng ô một. Chọn kernel (môi trường Python) mà bạn đã chạy `pip install -r requirements.txt`trong đó. Notebook giải thích từng bước khi thực hiện và đã lưu đầu ra của một lần chạy thực tế để bạn có thể so sánh kết quả. Không tải mô hình nào xuống trừ khi bạn thay đổi `I_CONSENT_TO_DOWNLOAD`.

Thích dùng cửa sổ dòng lệnh hơn? Chạy cùng bài học dưới dạng tập lệnh từ thư mục này:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Tùy chọn | Chức năng |
|---|---|
| `--alias` | Bí danh mô hình cần dùng. Đây là tùy chọn bắt buộc và không có giá trị mặc định. `qwen2.5-0.5b` là bí danh mà chúng tôi *đã kiểm thử*, không phải là đề xuất |
| `--list` | Liệt kê các mô hình mà bài học này có thể dùng rồi dừng |
| `--cache-dir` | Thư mục chứa các mô hình bạn đã tải xuống. Bỏ qua để dùng thư mục mặc định của SDK |
| `--consent-download` | Đồng ý tải mô hình xuống nếu chưa có |
| `--system-prompt-file` | Dùng lời nhắc hệ thống riêng của bạn từ một tệp văn bản thay cho lời nhắc tích hợp sẵn |
| `--limit N` | Chỉ dùng N câu hỏi đầu tiên. Khi đó điểm số dùng N làm mẫu số |
| `--skip-tool` | Bỏ qua lượt trao đổi với công cụ |
| `--results-json` | Ghi các câu trả lời thô, thời gian và điểm số vào một tệp JSON |
| `--questions` | Sử dụng một tệp câu hỏi có nhãn khác |

Script thoát với mã 0 khi hoàn tất, mã 1 khi có lỗi và mã 2 khi bỏ qua (ví dụ: một bí danh không có trong danh mục, hoặc một mô hình chưa được tải xuống mà không có sự đồng ý).

`qwen2.5-0.5b` là một mô hình rất nhỏ thuộc một thế hệ cũ. Một mô hình nhỏ mới hơn có thể hoạt động tốt hơn, nhưng chúng tôi chưa thử mô hình nào khác; mỗi mô hình mới sẽ cần quyết định tải xuống riêng và các bước kiểm tra riêng.

Các kết quả bên dưới đến từ những lần chúng tôi chạy script và sổ tay. Tất cả đều là kết quả thật, và không có gì được chỉnh sửa, ngoại trừ những chỗ có ghi "trích đoạn".

> **Ví dụ chạy ngày 2026-12-11, máy tính xách tay Windows 11 x64 (Intel Core Ultra 9 285H, bộ nhớ 63 GB; mô hình chạy trên CPU; máy được dùng chung với các chương trình khác và đang bận vào thời điểm đó), Python 3.13.14, `foundry-local-sdk` 2.4.1, bí danh `qwen2.5-0.5b`.** Mô hình đã có sẵn trên máy tính này và chúng tôi trỏ `--cache-dir` đến nó. Thời gian của bạn sẽ khác.

## Một lần hoàn tất hội thoại

Một **lần hoàn tất hội thoại** gồm một câu hỏi và một câu trả lời. Script tải mô hình vào bộ nhớ (9,2 giây trong lần chạy sổ tay) và yêu cầu mô hình giải thích perceptron trong một câu, giới hạn câu trả lời ở 80 token để máy tính chậm không phải chờ một bài luận dài.

*Ví dụ chạy ngày 2026-12-11, SDK 2.4.1, bí danh `qwen2.5-0.5b` (lần chạy script, trích đoạn):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Điều cần lưu ý:

* Câu trả lời dừng giữa chừng một câu. `finish: length` cho biết giới hạn 80 token đã kết thúc câu trả lời, chứ không phải mô hình tự dừng. `finish: stop` có nghĩa là mô hình đã tự hoàn tất.
* Chúng tôi yêu cầu *một* câu, nhưng nhận được vài câu. Các mô hình nhỏ thường bỏ qua hướng dẫn về độ dài.
* Trôi chảy không đồng nghĩa với chính xác. "Phân loại nhị phân" nghĩa là có hai lớp, nhưng câu trả lời lại nói "hai hoặc nhiều nhóm". Văn bản mượt mà có thể che giấu lỗi, đó là lý do phần còn lại của bài học chấm điểm câu trả lời thay vì tin vào vẻ ngoài của chúng.
* Nhiệt độ bằng 0, nghĩa là mô hình luôn chọn token tiếp theo có xác suất cao nhất, vì vậy cùng một câu hỏi sẽ cho cùng một câu trả lời. Điều đó khiến kết quả *có thể lặp lại*. Nhưng không khiến kết quả trở nên đúng.

## Gắn nhãn cho câu hỏi và chấm điểm câu trả lời

`support_questions.json` có 20 **câu hỏi giả định** mà người học có thể gửi cho khóa học này, không sử dụng dữ liệu của người học thật. Mỗi câu hỏi có một nhãn chuẩn. Có năm nhãn (`setup`, `notebook`, `concept`, `ethics` và `other`) và mỗi nhãn có bốn câu hỏi. Một chương trình luôn đoán cùng một *nhãn* sẽ trả lời đúng 4 trong 20 câu, và nếu đoán ngẫu nhiên thì trung bình cũng vậy (một phần năm). Mô hình cần vượt qua mốc đó để cho thấy nó có ích.

Lời nhắc **hệ thống** là chỉ dẫn mà mô hình đọc trước mỗi câu hỏi. Đây là lời nhắc có sẵn:

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Mỗi câu hỏi được gửi đến mô hình dưới dạng `Question: <the question>` theo sau bởi `Label:`, trong một phiên trò chuyện mới, để câu hỏi này không bao giờ thấy câu hỏi khác. Mỗi câu trả lời được giới hạn ở 16 token.

Mô hình không phải lúc nào cũng trả lời bằng một từ duy nhất, gọn gàng, nên bộ chấm điểm rất nghiêm ngặt và đơn giản. `normalise_answer` loại bỏ khoảng trắng ở hai đầu, chuyển câu trả lời thành chữ thường và giữ lại **chuỗi chữ cái liên tiếp đầu tiên**. Vì vậy `Setup.` và `**Setup**` trở thành `setup`, còn `I think this is about ethics` trở thành `i`, vốn không phải là nhãn. Câu trả lời trống hoặc không thuộc một trong năm nhãn được tính là **không hợp lệ**. Câu trả lời đó sai, và vẫn được tính trong tổng số 20 câu. Bạn có thể không đồng tình với quy tắc này. Đây là quy tắc do *chúng tôi* đặt ra, và một quy tắc khác sẽ cho điểm số khác.

`score_labels` so sánh các câu trả lời đã chuẩn hóa với nhãn chuẩn. Nó trả về số câu đúng, tổng số câu (mẫu số), số câu trả lời không hợp lệ và một **bảng nhầm lẫn**: mỗi hàng ứng với một nhãn chuẩn, mỗi cột ứng với một câu trả lời, vì vậy câu trả lời đúng nằm trên đường chéo. Chương trình không in tỷ lệ phần trăm, vì tỷ lệ phần trăm tính trên 20 câu tạo cảm giác chính xác hơn thực tế.

*Ví dụ chạy ngày 2026-12-11, SDK 2.4.1, bí danh `qwen2.5-0.5b` (lần chạy script với lời nhắc có sẵn, trích đoạn):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

Cách đọc kết quả:

* Mô hình trả lời đúng **6 trong 20 câu** , so với 4 trong 20 câu nếu luôn đoán một nhãn. Tốt hơn hai câu **không phải là** bằng chứng cho thấy đây là một bộ phân loại tốt; với chỉ 20 câu, một hoặc hai câu trả lời có thể làm thay đổi kết quả.
* Mô hình **không bao giờ** trả lời `concept` hoặc `other`. Mô hình trả lời `notebook` 8 lần và `ethics` 7 lần, vậy 15 trong số 20 câu trả lời chỉ dùng hai từ đó.
* 3 trong số 20 câu trả lời **không hợp lệ**: `activation`, `convolutions` và `language` là những từ được chép từ câu hỏi, chứ không phải nhãn.
* Câu trả lời ngắn (tổng cộng 37 token hoàn tất cho cả 20 câu trả lời), nhưng chỉ dẫn và câu hỏi được gửi lại trong mỗi lần gọi. Đó là lý do có 2636 token lời nhắc.
* Thời gian được đo trên một máy tính bận và dùng chung. Cùng 20 câu hỏi mất 70,21 giây trong lần chạy script này và 84,74 giây trong lần chạy sổ tay, lần chạy này cũng cho cùng 20 câu trả lời thô.

### Ghi nhận trung thực về một lần thay đổi lời nhắc

Sau lần chạy đầu tiên, chúng tôi thử **một** thay đổi trong lời nhắc: dòng cuối, `Reply with the label only: one lowercase word and nothing else.`, được đổi thành `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Sau đây là tất cả các lần chạy chúng tôi đã thực hiện:

| Lần chạy (script hoặc sổ tay) | Lời nhắc | Số câu đúng | Số câu không hợp lệ | Thời gian cho 20 lần gọi |
|---|---|---|---|---|
| Script | Có sẵn | 6 trong 20 câu | 3 trong 20 câu | 70,21 giây |
| Sổ tay | Có sẵn | 6 trong 20 câu | 3 trong 20 câu | 84,74 giây |
| Script | Đã đổi dòng cuối | 7 trong 20 câu | 4 trong 20 câu | 47,83 giây |

* Dòng được thay đổi làm thay đổi **15 trong số 20 câu trả lời** (chỉ có 5 câu giữ nguyên sau khi chuẩn hóa), nhưng điểm số chỉ tăng một câu (từ 6 lên 7 trong 20 câu) và số câu trả lời không hợp lệ tăng từ 3 lên 4. Thay đổi khiến điểm số tăng một câu trong tổng số 20 là nhiễu, không phải tiến bộ.
* Điểm mù của mô hình đã thay đổi. Với lời nhắc có sẵn, mô hình không bao giờ trả lời `concept` hoặc `other`. Với dòng đã thay đổi, mô hình không bao giờ trả lời `setup` hoặc `notebook`.
* Chúng tôi chỉnh sửa lời nhắc *sau khi* đọc các lỗi của mô hình trên chính 20 câu hỏi này, nên kết quả 7 trong 20 **không phải là ước tính công bằng** về cách lời nhắc đã thay đổi sẽ hoạt động với các câu hỏi mới. Cùng những người viết cũng đã soạn câu hỏi và lời nhắc. Hãy xem tất cả những con số này là bài tập trên lớp, không phải phép đo chuẩn.

## Xem xét kỹ một lỗi

Điểm số không cho biết *vì sao* câu trả lời sai, vì vậy phần gắn nhãn của script kết thúc bằng danh sách mọi câu hỏi không được tính là trả lời đúng (14 trong 20 câu ở lần chạy phía trên), kèm câu trả lời thô. Bạn hãy tự đọc một vài câu. Sau đây là một bước được xem xét từng bước.

*Ví dụ chạy ngày 2026-12-11, SDK 2.4.1, bí danh `qwen2.5-0.5b` (lần chạy script, trích đoạn: 2 trong số 14 mục):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Phân tích mẫu cho q17**

1. **Đọc câu hỏi.** Câu hỏi nêu tên một sổ tay bài học cụ thể và một ô trong đó. Lời nhắc nói rằng `notebook` có nghĩa là "một vấn đề hoặc câu hỏi về việc chạy một sổ tay bài học cụ thể", vì vậy nhãn chuẩn phù hợp với lời nhắc.
2. **Đọc các định nghĩa khác trong lời nhắc.** `setup` là "cài đặt hoặc cấu hình phần mềm, môi trường, kernel, phần cứng hoặc không gian làm việc trên đám mây". Định nghĩa liệt kê *kernel*, và kernel liên tục khởi động lại khi tải hình ảnh có thể là vấn đề về bộ nhớ, vốn liên quan đến phần cứng. Lời nhắc có thể chỉ theo cả hai hướng.
3. **Đưa ra kết luận.** Đây là một **nhãn chuẩn có thể tranh luận** cùng với các định nghĩa nhãn chồng lấn. Đây không phải lỗi rõ ràng của mô hình: người đọc thứ hai có thể hợp lý chọn `setup`.
4. **Quyết định cách xử lý.** Giữ nguyên nhãn chuẩn như đã ghi. Thay đổi nhãn sau khi thấy câu trả lời của mô hình sẽ làm điểm số tăng vì lý do không chính đáng. Nếu muốn thay đổi nhãn hoặc định nghĩa, hãy làm điều đó *trước* một lần chạy, rồi chấm điểm lại cả 20 câu hỏi.

**Không phải lỗi nào cũng giống trường hợp này.** Đọc q03, "Sự khác biệt giữa quá khớp và thiếu khớp là gì?", câu này được chấm `ethics`. Dù đọc câu hỏi theo cách nào thì `ethics` cũng không đúng, nên đây là lỗi rõ ràng của mô hình. Phân loại lỗi theo dạng sẽ cho bạn biết nhiều hơn chỉ nhìn vào điểm số. Và nếu nhãn chuẩn của q17 là `setup`, lần chạy đầu tiên sẽ được 7 trong 20 thay vì 6: một nhãn có thể tranh luận cũng đủ làm thay đổi điểm số một câu, cho thấy 20 câu hỏi cung cấp được rất ít thông tin.

## Để mô hình gọi một công cụ

Một **công cụ** (còn gọi là một *lệnh gọi hàm*) là một hàm Python thông thường mà mô hình có thể yêu cầu mã của bạn chạy. Bản thân mô hình không chạy bất cứ thứ gì: nó ghi tên một công cụ cùng một số đối số, còn **mã của bạn quyết định** có chạy công cụ đó hay không. Công cụ trong bài học này là `lookup_lesson(topic)`. Công cụ này được cố ý thiết kế nhỏ gọn và an toàn: nó chỉ đọc một bảng được viết bên trong `foundry_local_labeller.py`, không mở tệp, không dùng mạng và trả về tiêu đề cùng đường dẫn của một bài học hoặc một `error`.

Quá trình khứ hồi gồm bốn bước:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Đừng bao giờ tin các đối số do mô hình cung cấp.** Chúng được gửi đến dưới dạng văn bản, mà văn bản có thể trống, quá dài, sai kiểu hoặc thậm chí không phải JSON. `run_tool_call` kiểm tra tên công cụ và các đối số *trước khi* tra cứu được thực hiện: chỉ có đúng một khóa, `topic`, chứa một chuỗi dài từ 1 đến 60 ký tự. Chúng tôi tự tạo ra các lời gọi này (đây không phải đầu ra của mô hình):

*Ví dụ chạy ngày 2026-12-11, SDK 2.4.1 (lần chạy sổ tay; không có mô hình nào tham gia vào khối này):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Giờ là quá trình khứ hồi thật với mô hình. Chúng tôi *buộc* bước đầu tiên bằng `ToolChoice.REQUIRED`, để bản minh họa luôn hiển thị một lần gọi công cụ.

*Ví dụ chạy ngày 2026-12-11, SDK 2.4.1, bí danh `qwen2.5-0.5b` (lần chạy script):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

Điều cần lưu ý:

* **Quá trình khứ hồi đã hoạt động.** Mô hình đã ghi `{"topic":"perceptron"}`, mã của chúng tôi kiểm tra yêu cầu đó, chạy tra cứu rồi gửi kết quả lại. Vì chúng tôi buộc bước đầu tiên, lần chạy này không cho biết liệu mô hình có tự chọn dùng công cụ hay không. Chúng tôi chưa kiểm tra điều đó.
* **Đối chiếu văn bản cuối cùng với kết quả của công cụ.** Câu đầu tiên khớp với tiêu đề `Perceptron` và thư mục `lessons/3-NeuralNetworks/03-Perceptron/` (mô hình đã bỏ tên tệp `README.md`). Câu thứ hai **không** đến từ công cụ, vốn chỉ trả về tiêu đề và đường dẫn. Mô hình tự thêm câu đó, nhưng câu này không nói lên nhiều điều. Kết quả của công cụ có thể hỗ trợ một phần câu trả lời mà không hỗ trợ toàn bộ câu trả lời.
* **`True` ở dòng cuối là một phép kiểm tra yếu.** Phép kiểm tra này chỉ cho biết câu trả lời có nhắc đến thư mục hoặc đường dẫn của bài học hay không. Nó không cho biết mọi khẳng định trong câu trả lời đều được hỗ trợ.

## Bài tập

Mỗi bài tập chỉ sử dụng sổ tay, script và thư mục này, không cần tải thêm gì.

1. **Xem xét kỹ một lỗi.** Chọn một câu hỏi trong danh sách lỗi của bạn mà *không phải* q17. Ghi lại câu hỏi, nhãn chuẩn, câu trả lời thô và kết luận của bạn: *lỗi của mô hình*, *nhãn chuẩn có thể tranh luận*, *bộ chấm điểm quá nghiêm* hoặc *lời nhắc chưa rõ*. Nếu chọn "nhãn chuẩn có thể tranh luận", hãy cho biết bạn sẽ gán nhãn nào và vì sao. Mẫu:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Vượt qua mốc cơ sở?** So sánh điểm số của mô hình với điểm số "luôn đoán một nhãn" là 4 trong 20 câu. Với chỉ 20 câu hỏi, liệu chênh lệch đó có đủ lớn để nói lên điều gì không? Bạn cần tìm hiểu thêm điều gì?
3. **Thay đổi prompt, rồi kiểm tra một cách công bằng.** Sao chép system prompt vào tệp văn bản của riêng bạn, thay đổi cách diễn đạt và chạy tập lệnh với `--system-prompt-file`. Ghi lại mọi cách diễn đạt bạn thử. Nếu tinh chỉnh cách diễn đạt trong khi xem 20 câu hỏi này, điểm số mới không còn là ước tính công bằng nữa. Hãy viết 5 đến 10 **câu hỏi mới** có nhãn chuẩn *trước khi* chạy chúng, và báo cáo cả hai điểm số cùng mẫu số tương ứng.
4. **Dạy công cụ một từ mới.** Công cụ chưa biết từ "neuron", vì vậy `lookup_lesson("neuron")` trả về lỗi. Trong `foundry_local_labeller.py`, hãy thêm `"neuron"` vào các từ khóa của mục Perceptron trong `LESSONS` bảng, gọi `lookup_lesson("neuron")` và kiểm tra xem giờ đây nó có trả về bài học Perceptron hay không. Sau đó chạy các bài kiểm thử đơn vị từ thư mục này: `python -m unittest discover -s tests`. Chúng không cần SDK hay mô hình. Cuối cùng, đổi từ khóa của bạn thành `"Neuron"` một từ viết hoa chữ cái đầu và chạy lại các bài kiểm thử. Bài kiểm thử nào thất bại, và vì sao thao tác tra cứu cũng thất bại? (Gợi ý: thao tác tra cứu chuyển chủ đề thành chữ thường trước khi so sánh.)

## Sử dụng có trách nhiệm

* **Một mô hình có nửa tỷ tham số không phải là bộ phân loại tốt.** Điểm số ở trên là bằng chứng cho điều đó. Đây cũng là điểm số trên 20 câu hỏi giả định do chính những người viết prompt soạn ra, vì vậy hãy xem đây là bài tập trên lớp chứ không phải phép đo chuẩn. Đừng dùng một mô hình như thế này để quyết định bất cứ điều gì về người thật, kể cả tin nhắn của người học ngoài đời.
* **Kiểm tra nội dung mô hình trả lời, ngay cả sau khi gọi công cụ.** Văn bản cuối cùng trong "Để mô hình gọi một công cụ" có một khẳng định mà công cụ chưa từng trả về. Hãy đối chiếu câu trả lời với kết quả của công cụ trước khi nhắc lại.
* **Dùng dữ liệu giả định hoặc dữ liệu đã được đồng ý cho phép.** Đừng dán tin nhắn của người học ngoài đời, dữ liệu cá nhân hoặc bất kỳ thông tin mật nào vào mô hình, trừ khi bạn có quyền làm vậy và biết văn bản sẽ được gửi đến đâu. Chạy cục bộ giúp giữ *mô hình* trên máy tính của bạn. Bài học yêu cầu SDK không gửi dữ liệu đo từ xa không thiết yếu, nhưng chúng tôi không kiểm tra lưu lượng mạng, nên không thể đảm bảo rằng không có gì rời khỏi máy tính của bạn. Việc tải mô hình xuống có sử dụng mạng.
* **Thiết lập rào chắn cho công cụ.** Xác thực nội dung mô hình gửi đến, chỉ cung cấp những gì cần thiết, giữ công cụ ở chế độ chỉ đọc trừ khi có người phê duyệt, và ghi nhật ký những gì đã chạy. `lookup_lesson` chỉ đọc một bảng cố định và không làm gì khác.
* **Kiểm tra giấy phép.** Bài học chỉ chấp nhận các mô hình có siêu dữ liệu cho biết giấy phép là `apache-2.0` hoặc `mit`. Siêu dữ liệu chỉ là tuyên bố của nhà phát hành, vì vậy hãy đọc giấy phép của mọi mô hình trước khi dựa vào nó.
* **Nêu rõ những gì bạn đã đo lường.** Luôn báo cáo điểm số cùng mẫu số, mô hình, phiên bản SDK và prompt; đồng thời cho biết liệu bạn có thay đổi prompt sau khi xem các lỗi hay không.

## Khắc phục sự cố

Những điều dưới đây đều bình thường khi bạn thử điều gì đó mới, và không điều nào là lỗi do bạn gây ra.

| Điều bạn thấy | Nguyên nhân | Cách xử lý |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Hoặc pip in ra `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Phiên bản Python của bạn mới hơn phạm vi mà SDK hỗ trợ | Tạo môi trường ảo mới bằng Python 3.11 đến 3.14 rồi cài đặt lại |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK không có trong môi trường chạy mã. Trong notebook, đó là môi trường của kernel chứ không phải môi trường của terminal | Cài các gói phụ thuộc vào môi trường đó rồi khởi động lại kernel |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Bí danh bị viết sai hoặc danh mục của bạn không liệt kê bí danh đó | Chạy `--list` và sao chép một bí danh từ kết quả. Không có mô hình nào được tải xuống |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Đây là bước xác nhận đồng ý, không phải lỗi | Đồng ý với `--consent-download`, hoặc đọc hàng tiếp theo |
| `cached: False` hoặc `downloaded=no`, nhưng bạn đã tải mô hình xuống rồi | SDK đã tìm trong một thư mục khác với thư mục chứa mô hình | Thêm `--cache-dir <folder with your downloaded models>` (vào notebook, đặt `CACHE_DIR`) |
| Bạn đã thay đổi `CACHE_DIR` trong notebook nhưng không có gì thay đổi | SDK đã chạy trong kernel này và giữ nguyên thiết lập đầu tiên | Khởi động lại kernel rồi chạy lại các ô từ đầu |
| Lần khởi chạy đầu tiên chậm, hoặc toàn bộ lần chạy mất vài phút | Trong các lần chạy của chúng tôi, SDK mất 20 đến 36 giây để khởi động; máy tính đang bận sẽ chậm hơn | Hãy chờ và đóng những chương trình không cần thiết. Trong các lần chạy của chúng tôi, tập lệnh dùng khoảng 1,6 GB bộ nhớ ở mức cao nhất |
| Câu trả lời dừng giữa chừng và hiển thị `finish: length` | Giới hạn token đã kết thúc câu trả lời | Tăng `max_output_tokens`, hoặc chấp nhận câu trả lời đó như bước gán nhãn cố ý làm |
| Điểm số của bạn khác với các ví dụ ở đây | Phiên bản SDK, tệp mô hình, phần cứng hoặc prompt khác có thể cho ra câu trả lời khác | So sánh các con số *cùng mẫu số tương ứng*, và so sánh dạng lỗi, chứ không phải điểm số chính xác |
| Sau khi tự nâng cấp SDK, bước dùng công cụ trả lời "Xin lỗi, nhưng tôi không thể hỗ trợ yêu cầu đó." | Đó là điều chúng tôi thấy trong một thử nghiệm nhỏ với SDK 2.5.0 (xem "Vì sao chọn chính xác phiên bản SDK này?") | Quay lại phiên bản đã ghim, hoặc chạy lại bước dùng công cụ và các bài kiểm thử đơn vị trước khi tin tưởng phiên bản mới |
| Bước dùng công cụ dừng với lỗi có nhắc đến `multi-call assistant turn` (tập lệnh in ra `FAILED: FoundryLocalException: ...`) | Mô hình yêu cầu hai lần gọi công cụ trong một câu trả lời, nhưng `ask_with_tool` chỉ gửi lại kết quả của lần gọi đầu tiên, trong khi SDK cần có kết quả cho mọi lần gọi. Chúng tôi không gặp trường hợp này trong ba lần chạy bài học (hai lần chạy tập lệnh và một lần chạy notebook) | Bỏ qua bước đó bằng `--skip-tool`, hoặc thay đổi `ask_with_tool` để trả lời mọi lần gọi: một `ToolResultItem` cho mỗi mã định danh lần gọi, tất cả trong cùng một yêu cầu tiếp theo |

## Khác biệt giữa các nền tảng

Theo tài liệu của Microsoft, Foundry Local hỗ trợ Windows, macOS (với Apple silicon) và Linux. **Chúng tôi chạy bài học này trên máy tính xách tay Windows 11 x64, với mô hình chạy trên CPU.** Máy tính xách tay này cũng có bộ xử lý đồ họa (GPU) và bộ xử lý thần kinh (NPU), nhưng chúng tôi không sử dụng chúng. Chúng tôi không chạy thử trên macOS hoặc Linux, vì vậy không thể khẳng định SDK đã ghim có cài đặt được trên các hệ điều hành đó hay bí danh và biến thể CPU tương tự có trong danh mục của bạn hay không. Chạy `--list` để xem máy tính của bạn hỗ trợ những gì. Nếu thiếu một bí danh, tập lệnh sẽ dừng với thông báo rõ ràng và không tải gì xuống.

Bài học yêu cầu **biến thể CPU** của một mô hình có chủ ý, để mọi người học có cùng kiểu lần chạy. Danh mục cũng có thể cung cấp các biến thể GPU và NPU. Chúng tôi chưa thử nghiệm các biến thể đó; chúng có thể nhanh hơn hoặc hoạt động khác. Các lệnh tạo và kích hoạt môi trường ảo khác nhau giữa Windows với macOS hoặc Linux (xem phần Cài đặt), và thư mục mặc định lưu các mô hình đã tải xuống tùy thuộc vào hệ thống của bạn, vì vậy hãy thêm `--cache-dir` nếu tập lệnh không tìm thấy mô hình bạn đã tải xuống.

## Những gì đã thử nghiệm và chưa thử nghiệm

| Hạng mục | Cách thức | Trạng thái |
|---|---|---|
| Bộ chấm điểm, công cụ tra cứu, kiểm tra đối số, chuẩn hóa câu trả lời, quyết định đồng ý | 62 bài kiểm thử đơn vị dùng mô hình giả, không cần SDK hay mô hình: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Đã chạy |
| Cùng 62 bài kiểm thử đơn vị trên các phiên bản khác trong phạm vi | Cùng lệnh trên Windows 11 x64 với Python 3.11.18, 3.12.16, 3.14.10 và 3.15.2, trong các môi trường không có SDK (các bài kiểm thử không cần SDK) | Đã chạy |
| Cài SDK trên Python 3.14 | Trong môi trường ảo mới trên Python 3.14.10, `pip install -r requirements.txt` đã cài đặt `foundry-local-sdk` 2.4.1 và `onnxruntime` 1.31.0, cả hai đều được nhập thành công. 62 bài kiểm thử cũng đạt ở đó. Không tải mô hình nào | Đã chạy (kiểm tra sơ bộ) |
| Hoàn tất trò chuyện, gán nhãn 20 câu hỏi và quy trình khứ hồi với công cụ bằng mô hình thật | Tập lệnh, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (hai lần chạy, một lần có thay đổi prompt) | Đã chạy |
| Notebook | Chạy từ đầu đến cuối một lần trong kernel mới, khi mô hình đã có sẵn trên máy tính | Đã chạy |
| Nhánh xác nhận đồng ý | Tập lệnh trên máy tính mà thư mục mặc định của SDK không có mô hình | Đã chạy |
| Thông báo bỏ qua | Một bí danh không tồn tại (Python 3.13.14) và Python 3.15.2 (một lần chạy thử pip và tập lệnh, không có SDK) | Đã chạy |
| Bản thân việc tải xuống | | **Chưa chạy** (mô hình đã có sẵn trên máy tính) |
| Tập lệnh với mô hình thật trên Python 3.11, 3.12 và 3.14; cài SDK trên 3.11 và 3.12 | | **Chưa chạy** |
| macOS, Linux, các biến thể GPU và NPU | | **Chưa chạy** |
| Bất kỳ mô hình nào ngoài `qwen2.5-0.5b`; để mô hình tự chọn công cụ | | **Chưa chạy** |
| Một thử nghiệm nhỏ với công cụ trên SDK 2.4.1 và 2.5.0, không nằm trong thư mục này | Một công cụ thời tiết, sau đó là yêu cầu thứ hai gửi lại kết quả: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Đã chạy |
| SDK 2.5.0 với tập lệnh riêng của bài học này | | **Chưa chạy** (xem "Vì sao chọn chính xác phiên bản SDK này?") |

## Tiếp theo nên làm gì

Nếu muốn thử một mô hình được lưu trữ thay thế, hãy xem [phần bổ sung Microsoft Foundry](../X3-Foundry/README.md). Cách này cần đăng ký Azure và có thể phát sinh chi phí; bài học này không phụ thuộc vào nó. Để xem mô hình cục bộ chuyển câu thành vector như thế nào, hãy thử [phần bổ sung embeddings](../X4-Embeddings/README.md).

## Các tệp trong thư mục này

| Tệp | Nội dung |
|---|---|
| `README.md` | Bài học này |
| `X2-FoundryLocal.ipynb` | Notebook, có lưu kết quả của một lần chạy thực tế |
| `foundry_local_labeller.py` | Mã hỗ trợ và tập lệnh dòng lệnh: bộ chấm điểm, công cụ tra cứu và bộ chuyển đổi Foundry Local |
| `support_questions.json` | 20 câu hỏi giả định cùng nhãn chuẩn |
| `requirements.txt` | SDK đã ghim phiên bản |
| `tests/test_scorer.py` | Các bài kiểm thử đơn vị ngoại tuyến |

## Tài liệu tham khảo

* [Foundry Local là gì?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Bắt đầu với Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Tài liệu tham khảo SDK Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Tài liệu tham khảo CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (công cụ dòng lệnh đang ở giai đoạn xem trước)
* [Foundry Local trên GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->