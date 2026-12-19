# Trình kiểm tra khả năng tương thích Python

Dùng thư mục này để trả lời một câu hỏi trước khi bạn thay đổi phiên bản Python trong
khóa học: **liệu mọi tệp yêu cầu trong một lane có thể được cài đặt từ wheel trên
phiên bản Python đó?**

Trình kiểm tra truy vấn bộ phân giải của pip. Nó không bao giờ cài đặt gói, không bao giờ biên dịch
bất cứ thứ gì từ mã nguồn và không bao giờ chạy mã notebook. Vì vậy, máy tính chỉ có một Python
vẫn có thể đánh giá Python 3.11, 3.12, 3.13, 3.14 và 3.15 trên Windows và
Linux. Python đích chỉ là một con số được cung cấp cho pip.

> **Bản nháp để người bảo trì xem xét.** Không có gì trong thư mục này chạy trong CI. Quy trình
> trong `ci-draft/` được cố ý giữ bên ngoài `.github/` .

## Thư mục này có gì

| Đường dẫn | Mục đích |
|---|---|
| `check_lane.py` | Trình kiểm tra. Nó chỉ dùng thư viện chuẩn của Python. |
| `lanes.json` | Định nghĩa lane, bộ yêu cầu, nền tảng và danh sách dự kiến sẽ thất bại. |
| `fixtures/` | Các lần chạy bộ phân giải đã ghi lại, nhờ đó các bài kiểm thử và `--from-fixtures` có thể chạy ngoại tuyến. |
| `tests/` | Bài kiểm thử đơn vị ngoại tuyến. Chúng không bao giờ khởi chạy pip. |
| `ci-draft/lane-checks.yml` | Bản nháp quy trình GitHub Actions, chưa hoạt động. |

## Chạy một lane

1. Từ thư mục gốc của kho lưu trữ, tạo một môi trường nhỏ cho trình kiểm tra. Dùng
   Python 3.10 trở lên: bài kiểm thử đơn vị chạy được trên 3.10, 3.11, 3.12, 3.13, 3.14
   và 3.15; các phiên bản cũ hơn chưa được thử. Không cần cài đặt Python của lane.
   trước đó.

   ```powershell
   python -m venv .venv-compat
   ```

   Trên Linux hoặc macOS, dùng `python3 -m venv .venv-compat`, rồi chạy
   `./.venv-compat/bin/python` ở bất cứ nơi nào các lệnh bên dưới hiển thị
   `.\.venv-compat\Scripts\python.exe`. Trình kiểm tra cần tùy chọn `--report`
   của pip và chỉ được thử nghiệm với pip 26.1 và 26.3, vì vậy hãy dùng pip 26 trở lên.

2. Kiểm tra một lane hoặc tất cả các lane:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Đọc dòng trạng thái của từng tệp yêu cầu ((xem bảng bên dưới)). Mã
   thoát là `0` nếu mọi tệp đều được phân giải hoặc là trường hợp dự kiến thất bại, `1`
   nếu việc kiểm tra lane thất bại, và `2` nếu có vấn đề với công cụ,
   chỉ mục hoặc `lanes.json`. Một `2` không phải là bằng chứng về lane: hãy chạy lại.

pip đọc chỉ mục gói từ **cấu hình pip của chính bạn**. Trình kiểm tra
không chấp nhận tùy chọn chỉ mục, không bao giờ in địa chỉ chỉ mục và không bao giờ
ghi địa chỉ đó vào tệp. Đừng thêm địa chỉ chỉ mục, mã thông báo hoặc thông tin xác thực vào bất kỳ
tệp nào trong thư mục này.

## Đọc kết quả

| Trạng thái | Ý nghĩa |
|---|---|
| `RESOLVES` | pip tìm thấy wheel cho mọi gói trên phiên bản Python và nền tảng này. |
| `NO WHEEL FOR <platform>` | Ít nhất một yêu cầu không có wheel có thể cài đặt. Các dòng nêu trở ngại cho biết tên gói, phiên bản và lý do (ví dụ `Requires-Python`, không có wheel cho thẻ này hoặc chỉ có bản phát hành ứng viên). |
| `CONFLICT` | Mọi gói đều có wheel, nhưng không thể đáp ứng đồng thời tất cả các phiên bản ghim. Các gói xung đột sẽ được nêu tên. |
| `EXPECTED-FAIL` | Bộ này thất bại như `lanes.json` đã dự kiến và lý do được in ra. |
| `UNEXPECTED-PASS` | Một bộ được liệt kê là dự kiến thất bại nay đã phân giải thành công. Hãy xóa bộ đó khỏi `expected_fail` và ăn mừng. |
| `ERROR` | Công cụ hoặc chỉ mục gặp sự cố (hết thời gian chờ, lỗi HTTP). Hãy chạy lại. |

Bảng gói liệt kê từng gói đã phân giải cùng phiên bản và thẻ wheel.
Dấu `*` đánh dấu gói được ghi trong tệp yêu cầu. Các gói còn lại được
kéo vào dưới dạng phần phụ thuộc.

Trở ngại được đánh dấu `(needed by <package>)` là phần phụ thuộc mà pip gặp phải thông qua
một gói khác. Ghi chú của pip về các bản phát hành bị bỏ qua không nêu tên dự án mà
từng bản phát hành thuộc về, vì vậy trình kiểm tra không dùng ghi chú đó cho trở ngại kiểu này,
hoặc cho bất kỳ trở ngại nào được tìm thấy khi chạy nhiều yêu cầu. Trình kiểm tra báo
`no-wheel` trừ khi chính pip cho biết gói đó cần một phiên bản
Python khác. Trình kiểm tra chỉ dùng ghi chú khi hỏi pip về một yêu cầu
riêng lẻ. Đó là lý do `--no-diagnose`, vốn bỏ qua các lần chạy với một yêu cầu riêng lẻ đó,
hiển thị gói có bản phát hành mới nhất cần một phiên bản Python khác dưới dạng `no-wheel`.

Để có bức tranh đầy đủ cho một phiên bản Python, hãy kiểm tra trực tiếp một tệp yêu cầu:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Để điền một ma trận gồm nhiều phiên bản Python và nền tảng (việc này mất một lúc;
`--record` lưu từng ô, còn `--reuse` bỏ qua những ô đã được lưu):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Dùng `--list` để xem mọi bộ yêu cầu, nền tảng và lane.

## Cách hoạt động

Với mỗi ô (một bộ yêu cầu, một phiên bản Python, một nền tảng) trình kiểm tra chạy

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

và đọc báo cáo JSON từ đầu ra của pip. Không có gì được cài đặt, và
báo cáo (chứa các địa chỉ tải xuống) được lược bỏ trong bộ nhớ, vì vậy những
địa chỉ đó không bao giờ được ghi vào tệp.

- **Vì sao việc này nhẹ nhàng:** chỉ mục cung cấp siêu dữ liệu gói, nên pip không
  tải xuống các wheel lớn để phân giải chúng.
- **Vì sao `--only-binary=:all:`:** khóa học không nên biên dịch gói trên máy tính xách tay của
  người học. Gói chỉ có bản phát hành mã nguồn được tính là “không có wheel”.
- **Marker môi trường:** trình kiểm tra cho pip biết những giá trị `sys_platform`,
  `os_name` và các giá trị tương tự nào áp dụng cho nền tảng đích. Chỉ những marker
  được liệt kê trong `allowed_marker_overrides` mới có thể bị ghi đè.
- **Các dòng bị bỏ qua:** nếu marker riêng của một dòng là sai trên phiên bản Python đích (chẳng hạn
  ví dụ `foundry-local-sdk>=2.5.0; python_version < "3.15"` được kiểm tra trên 3.15),
  pip bỏ qua dòng đó mà không báo lỗi. Trình kiểm tra in ra một `note:` cho mỗi dòng
  bị bỏ qua, để marker không vô tình che giấu một wheel bị thiếu. Để khiến
  pip báo lỗi rõ ràng, hãy giữ một giới hạn dưới thông thường và không đặt marker.
- **Tìm nguyên nhân:** khi cả tệp thất bại, trình kiểm tra kiểm tra từng
  yêu cầu riêng lẻ, loại bỏ những yêu cầu thất bại rồi phân giải lại phần còn lại.
  Nhờ vậy, một lần chạy lane có thể nêu tên nhiều trở ngại (và một xung đột thực sự
  được phân biệt với trường hợp thiếu wheel).
- **Bản phát hành tiền phát hành:** nếu chỉ có thể cài đặt bản tiền phát hành, trạng thái
  là `NO WHEEL` trừ khi bộ yêu cầu đề nghị `pre` trong `lanes.json`.

### Nền tảng

| Tên trong `lanes.json` | Ý nghĩa |
|---|---|
| `win_amd64` | Windows trên x86-64. |
| `manylinux2014_x86_64` | Linux với thẻ wheel phổ biến cũ nhất. |
| `manylinux_2_28_x86_64` | Linux với glibc hiện hành. Hãy dùng nền tảng này cho các lane Linux: NumPy 2.3 trở lên chỉ phát hành `manylinux_2_27` và `manylinux_2_28` wheel, vì vậy `manylinux2014_x86_64` hiển thị nhầm kết quả “không có wheel” cho các gói đó. |
| `macosx_14_0_arm64` | macOS trên Apple silicon. |

## Thay đổi một lane

Mọi thứ nằm trong `lanes.json`.

1. Để thêm một bộ yêu cầu, thêm một mục bên dưới `requirement_sets`. Trỏ mục đó
   đến một tệp (`"file": "requirements.txt"`), đến `pip:` danh sách của tệp conda
   (`"file": "environment.yml", "section": "pip"`)hoặc liệt kê các dòng trực tiếp
   (`"inline": ["numpy>=2"]`).
2. Để dùng bộ đó trong một lane, thêm tên của nó vào `sets`của lane. Các bộ đó phải phân giải thành công.
3. Để ghi nhận một vấn đề đã biết, chuyển bộ đó sang `expected_fail` cùng với các
   gói và lý do dài ít nhất một câu:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Chạy lại lane. Khi một trở ngại được khắc phục, bạn sẽ thấy `UNEXPECTED-PASS`,
   đây là dấu hiệu để cập nhật `lanes.json` và kế hoạch.

## Ghi lại các lần chạy để dùng cho bài kiểm thử

Các fixture là câu trả lời của bộ phân giải đã loại bỏ mọi địa chỉ. Với mỗi lần chạy pip,
một fixture lưu các dòng yêu cầu, mã thoát, văn bản lỗi của pip và
báo cáo đã lược bỏ: tên gói, phiên bản, tên tệp wheel và trạng thái gói đó có được
yêu cầu, bị thu hồi hay bị giới hạn bởi `Requires-Python`. Fixture không bao giờ lưu địa chỉ tải
xuống, mã băm tệp, địa chỉ chỉ mục hoặc đường dẫn cục bộ. Hãy ghi lại chúng
sau khi bạn thay đổi `lanes.json` hoặc một tệp yêu cầu:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Phát lại mà không cần pip hay mạng:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Fixture bị “cũ” khi các dòng yêu cầu, phiên bản Python,
nền tảng hoặc các giá trị ghi đè marker đã thay đổi. Trình kiểm tra sẽ báo điều đó thay vì
đoán.

## Chạy bài kiểm thử

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Các bài kiểm thử chạy ngoại tuyến. Chúng cũng kiểm tra để bảo đảm không tệp nào được phát hành chứa URL,
liên kết tải xuống, mã băm tệp hoặc đường dẫn cục bộ.

## Những điều trình kiểm tra không thể cho biết

- **Gói Conda.** `pytorch`, `torchvision` và `opencv` trong các tệp conda
  không phải là gói pip và không được kiểm tra. Bộ
  `conda-pins-proxy` chỉ hỏi pip về các phiên bản ghim tương tự
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` vân vân). Các bản dựng conda
  được tạo riêng, vì vậy hãy xem bộ đó là gợi ý chứ không phải bằng chứng.
- **Liệu mã có chạy được hay không.** Một bộ đã phân giải thành công vẫn có thể gặp lỗi khi nhập hoặc lúc chạy
  . Dùng `etc/notebook-tests` để chạy notebook.
- **Thực tế ở upstream.** Kết quả mô tả chỉ mục gói mà pip của bạn
  được cấu hình để sử dụng. Có thể tồn tại wheel mới hơn trên một chỉ mục khác, và một chỉ mục
  có thể cập nhật chậm hơn registry công khai.
- **CI công khai.** Các runner do GitHub lưu trữ dùng registry công khai. Một lần chạy thành công
  ở đó cho thấy registry công khai cung cấp những gì. Điều đó không chứng minh chỉ mục
  trên máy của bạn cung cấp cùng các tệp.
- **Gói được cài đặt từ Git.** Các dòng yêu cầu chứa URL hoặc đường dẫn sẽ bị
  từ chối có chủ đích, để tệp yêu cầu không thể chuyển hướng trình kiểm tra sang một chỉ mục khác.

Nếu dừng lần chạy giữa chừng, hãy xóa thư mục `.compat-check-work` mà nó để lại
hoặc chọn một vị trí khác bằng `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->