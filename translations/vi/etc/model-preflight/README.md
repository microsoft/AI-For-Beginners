# Kiểm tra trước mô hình

Hai bước kiểm tra nhỏ giúp người đóng góp chứng minh bằng bằng chứng có ngày tháng rằng
mô hình có thể được sử dụng trong bài học. Chạy một bước trước khi mẫu phụ thuộc vào mô hình
được hợp nhất hoặc phát hành, và lưu kết quả cùng với yêu cầu kéo.

| Công cụ | Câu hỏi cần trả lời | Tệp |
|---|---|---|
| Kiểm tra trước vòng đời | Mô hình đám mây này, ở đúng phiên bản, khu vực và loại triển khai này, có còn được cung cấp sau sáu tháng dương lịch kể từ ngày đánh giá không? | `lifecycle_preflight.py` |
| Kiểm tra trước Foundry Local | Có thể dùng bí danh Foundry Local này trong bài học trên máy có SDK được ghim phiên bản không? | `foundry_local_preflight.py` |

Cả hai công cụ chỉ dùng thư viện chuẩn Python. Mỗi công cụ là một tập hợp các
hàm thuần nhận ngày tham chiếu và dữ liệu rồi trả về quyết định kèm
lý do, cùng một giao diện dòng lệnh mỏng. Kiểm tra vòng đời đọc hai tệp JSON
do bạn cung cấp và không thực hiện cuộc gọi mạng nào. Kiểm tra Foundry Local đọc
các tệp danh mục đã lưu; chỉ bước `--live` thăm dò tùy chọn mới dùng SDK đã cài đặt.
Không công cụ nào tải mô hình xuống hoặc khởi chạy dịch vụ Foundry Local.

| Mã thoát | Quyết định | Ý nghĩa |
|---|---|---|
| 0 | ĐƯỢC CHẤP NHẬN | Mọi mục đều vượt qua mọi quy tắc. |
| 1 | BỊ TỪ CHỐI | Ít nhất một quy tắc đã từ chối một mục. |
| 2 | CHƯA THỰC HIỆN | Không có gì được chứng minh: không có dữ liệu, công cụ hoặc đăng nhập. Đây không phải là thất bại cũng không phải là chấp thuận. Dòng lệnh không thể phân tích cú pháp cũng thoát với mã 2. |

Mỗi công cụ in kết quả JSON ra stdout và bản tóm tắt ngắn ra stderr. Trong
PowerShell, đọc mã thoát từ `$LASTEXITCODE`. `--output PATH` đồng thời cũng ghi
JSON vào một tệp UTF-8.

Kết quả được chấp nhận là bản ghi có ngày tháng, không phải sự bảo đảm. Nhà cung cấp có thể thay đổi
lịch trình, kể cả việc ngừng cung cấp khẩn cấp. Chạy lại bước kiểm tra trước
khi hợp nhất và trước khi phát hành, sau đó hàng tháng, cũng như ngay lập tức
sau khi có thông báo về vòng đời. Cố ý không có danh sách mô hình “an toàn”:
bằng chứng chính là quyết định. Các bước kiểm tra trước không xác minh quyền hạn, hạn mức,
kết nối hoặc khả năng hỗ trợ công cụ của một bản triển khai đám mây.

## Chạy kiểm thử

Từ thư mục gốc của kho lưu trữ:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Các kiểm thử không cần mạng, gói đăng ký Azure hay Foundry Local. Chúng sử dụng
các tệp trong `fixtures/` và đối tượng giả lập, đồng thời sẽ thất bại nếu bước kiểm tra trước mở một
kết nối mạng. Chúng chạy thành công trên Python 3.10, 3.11, 3.12, 3.13, 3.14 và 3.15.2
(chỉ chạy trên Windows, vào ngày 2026-12-12). Một số kiểm thử ghi các `scratch-*`
thư mục tồn tại trong thời gian ngắn bên cạnh các tệp kiểm thử rồi xóa chúng; hãy xóa mọi thư mục còn sót lại sau khi
lần chạy bị gián đoạn.

## Kiểm tra trước vòng đời

### Quyết định điều gì

Với mỗi mẫu được phát hành, bước kiểm tra trước lấy bộ giá trị gồm mô hình, phiên bản chính xác,
vị trí, loại triển khai và chính sách nâng cấp, rồi đối chiếu với một bản ghi vòng đời.
Các phụ thuộc ẩn (một bộ chấm điểm, mô hình công cụ, định nghĩa tác tử hoặc một
bộ định tuyến) đều phải tuân theo cùng quy tắc, và một phụ thuộc không đạt sẽ khiến mẫu bị từ chối. Tên
triển khai hoặc biến môi trường không phải là danh tính mô hình: hãy ghi rõ
nó phân giải thành gì.

Mốc giới hạn là ngày tham chiếu cộng sáu tháng dương lịch, giới hạn ở ngày cuối
tháng: 2026-12-11 cho ra 2027-06-11 và 2026-08-31 cho ra 2027-02-28. Một
mẫu chỉ được chấp nhận khi cả ngày ngừng dùng và ngày ngừng cung cấp đều
muộn hơn mốc giới hạn. Mốc thời gian trùng với ngày giới hạn sẽ bị từ chối. Sau khi
ngừng cung cấp, các yêu cầu tới mô hình sẽ trả về `410 Gone`.

Công cụ mặc định từ chối khi không đủ dữ liệu. Việc từ chối thuộc một trong hai loại:

| Loại | Khi nào | Người đóng góp có thể làm gì |
|---|---|---|
| bị loại trừ | Bằng chứng cho thấy mô hình không phù hợp: đang ở giai đoạn xem trước, cũ, sắp ngừng dùng, đã ngừng dùng hoặc đã ngừng cung cấp; có mốc thời gian nằm trong khoảng xét; hoặc có chính sách nâng cấp hay bản triển khai có thể chuyển sang phiên bản khác. | Chọn một mô hình khác. |
| chưa xác minh | Bằng chứng bị thiếu, lỗi thời, mâu thuẫn hoặc đề cập khu vực, loại triển khai hay phiên bản khác; hoặc ngày tháng chỉ là cận dưới không muộn hơn mốc giới hạn. | Sửa bằng chứng hoặc chỉ cung cấp bài thực hành cục bộ. |

### Cận dưới và giai đoạn

Một bản ghi có thể đánh dấu ngày là cận dưới, nghĩa là “không sớm hơn”. Một cận dưới
muộn hơn mốc giới hạn thì đạt; cận dưới trùng hoặc sớm hơn mốc đó sẽ chưa được xác minh vì
không biết ngày thực tế có muộn hơn hay không. Chỉ cho phép cận dưới khi
bản ghi ghi rõ `cloud` là `public` và `fine_tuned` là `false`. Việc
nhà phát hành tuân theo vòng đời ngoại lệ hay không là quyết định của người đánh giá, không phải của
công cụ.

Không suy ra cận dưới chỉ từ phép tính theo chính sách. Ngày ngừng cung cấp đã công bố của
phiên bản `gpt-5.2` là 2027-06-08, sớm hơn ba ngày so với `2025-12-11` ngày phiên bản cộng 18 tháng
, vì vậy ngày tính từ (2027-06-11)chính sách có thể muộn hơn ngày thực tế. Chỉ ghi cận dưới khi có tài liệu
bảo đảm điều đó, và nêu tên tài liệu ấy trong bằng chứng.
Chỉ

hoặc `GenerallyAvailable` (mới đạt. API Models cũng có thể báo cáo `GA`) , điều mà bước kiểm tra trước xem là chưa xác minh: xác nhận giai đoạn trong
`Stable`lịch ngừng cung cấp và ghi lại
cùng với bằng chứng. `GenerallyAvailable` Thông tin đầu vào

### Hai tệp JSON. Các dữ liệu mẫu trong

minh họa mọi trường. `fixtures/lifecycle/` Danh mục là một đối tượng có danh sách

; `samples` danh sách thuần cũng được chấp nhận (, mỗi mục là một)mục nhập cho từng mẫu được phát hành:
Trường

| Ý nghĩa | Tệp sổ tay, tập lệnh hoặc bài học sử dụng mô hình. |
|---|---|
| `sample_path` | Không bắt buộc. Nhà phát hành mô hình. |
| `publisher` | Tên mô hình theo cách nhà cung cấp công bố. |
| `model` | Phiên bản chính xác đã được đánh giá. |
| `version` | và giá trị rỗng sẽ bị từ chối. `latest`, `default`, `auto` Khu vực Azure của bản triển khai. |
| `location` | SKU của bản triển khai, ví dụ |
| `deployment_type` | cũng được chấp nhận `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` . Chính sách có thể chuyển bản triển khai sang phiên bản khác sẽ bị từ chối.)Không bắt buộc. Phiên bản mà bản triển khai hiện đang cung cấp. Giá trị khác với |
| `resolved_version` | sẽ bị từ chối vì bí danh đã chuyển đổi. `version` Không bắt buộc. Các phụ thuộc ẩn, mỗi phụ thuộc có một |
| `dependencies` | và các trường bộ giá trị tương tự, ví dụ như mô hình bộ chấm điểm. `role` Dữ liệu vòng đời là một đối tượng có danh sách |

; `records` danh sách thuần cũng được chấp nhận (và)
Trường `authenticated`:

| Ý nghĩa | Bộ giá trị mà bản ghi mô tả. Bản ghi về khu vực hoặc loại triển khai khác không phải là bằng chứng cho trường hợp này. |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Cần có cả hai để cho phép cận dưới: |
| `cloud`, `fine_tuned` | và `public` hoặc `false`. |
| `stage` | `GenerallyAvailable` thì đạt. `GA` và `Preview` bị loại trừ, cũng như `Legacy` và `Deprecating`, `Deprecated` Một ngày như `Retired`. |
| `deprecation_date`, `retirement_date` | hoặc ngày giờ. Giá trị bị thiếu hoặc không hợp lệ sẽ chưa được xác minh. `2027-06-08` khi ngày chỉ là cận dưới. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` Văn bản nêu nguồn của từng ngày. Bắt buộc. |
| `deprecation_evidence`, `retirement_evidence` | Ít nhất một nguồn: liên kết tài liệu hoặc lệnh đã chạy. |
| `sources` | Ngày UTC đọc dữ liệu. Nếu lần kiểm tra cũ hơn ngày tham chiếu quá một tháng dương lịch thì dữ liệu đã lỗi thời. |
| `checked_utc` | Do người dùng tự khai báo: bước kiểm tra trước không thể xác minh điều này. |
| `authenticated` | nghĩa là dữ liệu được xuất mà không đăng nhập; đây không phải là bằng chứng và lần chạy ở trạng thái CHƯA THỰC HIỆN. `false` Chạy công cụ |

### Truyền

để kết quả giống nhau vào mọi ngày; bỏ qua tùy chọn này `--reference-date` để dùng ngày hôm nay theo UTC.
Danh mục kiểm thử hồi quy chứa

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  ACCEPTED  example-samples/eligible/chat-basic.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
  ACCEPTED  example-samples/eligible/chat-with-grader.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
Decision: ACCEPTED (2 accepted, 0 rejected)
```

phiên bản `gpt-5.2` phiên bản `2025-12-11`, `gpt-4o-mini`
và một mô hình Mistral chỉ có thông tin về ngày ngừng dùng trong chú thích `2024-07-18` của lịch trình. Cả ba đều bị từ chối vào ngày đó:
Dữ liệu được xuất mà không đăng nhập không phải là bằng chứng. Lần chạy ở trạng thái CHƯA

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_regression.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-5.2-retires-inside-window.ipynb  gpt-5.2 2025-12-11
      - deprecation_not_after_cutoff (unverified): the deprecation lower bound 2026-12-11 is on or before the cutoff 2027-06-11, so the real date is not shown to be later
      - retirement_not_after_cutoff (excluded): the retirement on 2027-06-08 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-4o-mini-already-deprecated.ipynb  gpt-4o-mini 2024-07-18
      - stage_not_ga (excluded): stage 'Deprecating' is no longer generally available
      - unknown_deprecation_date (unverified): the deprecation date is missing or is not a valid date
      - retirement_not_after_cutoff (excluded): the retirement on 2027-04-14 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/mistral-document-ai-2512-footnote.ipynb  mistral-document-ai-2512 1
      - deprecation_not_after_cutoff (excluded): the deprecation on 2026-12-15 is on or before the cutoff 2027-06-11
      - retirement_not_after_cutoff (excluded): the retirement on 2027-02-15 is on or before the cutoff 2027-06-11
Decision: REJECTED (0 accepted, 3 rejected)
```

THỰC HIỆN và không gọi mạng:
Để đánh giá các mẫu của riêng bạn, hãy trỏ cùng lệnh đó tới các tệp của bạn:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Danh mục trống, tệp bị thiếu hoặc không đọc được, và tệp vòng đời không có

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

bản ghi cũng đều ở trạng thái CHƯA THỰC HIỆN vì không có gì được kiểm tra.
Đọc kết quả

### Mỗi mẫu có một bản ghi đánh giá trong danh sách JSON

. Dán `review_records` bản ghi đó vào yêu cầu kéo.
Trường bản ghi đánh giá

| Khóa JSON | Đường dẫn mẫu |
|---|---|
| Mô hình và phiên bản | `sample_path` |
| và | `model`, `version` Vị trí `resolved_version` |
| và | `location` Giai đoạn `deployment_type` |
| Bằng chứng cho cả hai mốc thời gian | `stage` |
| và | `deprecation.evidence` , mỗi mốc có `retirement.evidence`và `date` hoặc `basis` (`exact` Nguồn `lower_bound`) |
| Ngày kiểm tra theo UTC | `sources` |
| Người đánh giá | `checked_utc` |
| Mốc giới hạn | `reviewer` |
| Quyết định | `cutoff` |
| và | `decision`, `rejection_kind` Lần đánh giá tiếp theo `reasons` |
| : một tháng sau ngày tham chiếu, hoặc sớm hơn khi một mốc thời gian sắp đi vào khoảng xét. Chỉ mẫu được chấp nhận mới có mục này. | `next_review`Khóa cấp cao nhất |

luôn là `network_calls` . Đây là hằng số, không phải một `0`phép đo: các kiểm thử bảo vệ xác nhận rằng không công cụ nào nhập mô-đun mạng
và một lần chạy không mở socket.
Thu thập dữ liệu chỉ đọc

### Dùng các nguồn chỉ đọc và nêu tên chúng trong

Lịch ngừng cung cấp mô hình và chính sách ngừng cung cấp trên Microsoft Learn: `sources`:

- và
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  Danh sách mô hình theo khu vực
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Models - List, API 2024-10-01 (, cung cấp thông tin)và
  `lifecycleStatus` , ngày ngừng cung cấp: `deprecation.inference`Truy vấn Azure CLI
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  đọc siêu dữ liệu mô hình theo khu vực. Cấu trúc đầu ra chưa được xác minh cho `az cognitiveservices model list --location <region>`
  công cụ này, vì vậy hãy chép các giá trị vào JSON theo cách thủ công và nêu lệnh
  là nguồn.
  Theo tài liệu tham khảo về quyền của Learn, để liệt kê mô hình cần có

và để liệt kê bản triển khai cần có
`Microsoft.CognitiveServices/locations/models/read` . Vai trò tích hợp sẵn
Reader có `Microsoft.CognitiveServices/accounts/deployments/read`trên mặt phẳng điều khiển, nên đáp ứng cả hai quyền. Thông tin này lấy từ
tài liệu; chưa được chạy trên gói đăng ký nào. `*/read` Không bao giờ đưa khóa, mã thông báo, ID đối tượng thuê hoặc gói đăng ký hay điểm cuối vào các tệp này.
Các kiểm thử quét các tệp trong thư mục này để tìm GUID, đường dẫn tài nguyên Azure và

tên máy chủ điểm cuối, mã thông báo bearer, chuỗi giống khóa và đường dẫn hồ sơ người dùng,
nhưng không thể quét các tệp của riêng bạn.
Xác thực bản triển khai dùng chung
giảng viên

### Bản triển khai dùng chung là bản mà cả lớp truy cập thông qua kết nối dự án hoặc (cổng kết nối. Các bước này chỉ đọc siêu dữ liệu:)

Bản triển khai dùng chung là bản mà cả lớp truy cập thông qua kết nối dự án hoặc
cổng kết nối. Các bước này chỉ đọc siêu dữ liệu:

1. Đọc tên model, phiên bản và nhà phát hành của triển khai (`properties.model`),
   SKU của nó (`sku.name`) và tùy chọn nâng cấp của nó (`properties.versionUpgradeOption`).
   Tài liệu tham khảo Deployments - List (API 2024-10-01) mô tả chúng:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Lệnh Azure CLI để liệt kê các triển khai chưa được xác minh ở đây.
2. Viết một mục kiểm kê. `deployment_type` là tên SKU. Đặt
   phiên bản bạn đã xem xét vào `version` và phiên bản mà triển khai hiện đang cung cấp
   vào `resolved_version`; nếu không khớp, mục đó sẽ bị từ chối. Chính sách nâng cấp phải là
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` và
   `OnceCurrentVersionExpired` có thể chuyển triển khai sang phiên bản khác, còn
   triển khai không có phiên bản chỉ định rõ ràng sẽ nhận giá trị mặc định có thể thay đổi.
3. Liệt kê các phụ thuộc ẩn (bộ chấm điểm, mô hình công cụ, định nghĩa tác tử,
   bộ định tuyến) dưới dạng `dependencies`.
4. Khi một kết nối dự án hoặc cổng nằm trước mô hình, hãy kiểm tra
   cả hai đầu và phiên bản backend thực tế. Kết nối hoạt động không đồng nghĩa với việc mô hình được
   phê duyệt.
5. Chạy lại kiểm tra trước khi triển khai sau mọi thay đổi về phiên bản, khu vực hoặc SKU, sau khi có
   thông báo từ nhà cung cấp và hàng tháng.

## Kiểm tra trước Foundry Local

### Những gì được kiểm tra

Các bước kiểm tra chạy theo thứ tự này. Python và SDK lấy từ môi trường, các bước kiểm tra danh mục lấy từ hai tệp danh mục đã lưu, còn bước thăm dò được thực hiện trực tiếp:
Các bước kiểm tra chạy theo thứ tự này. Python và SDK lấy từ môi trường, các bước kiểm tra danh mục lấy từ hai tệp danh mục đã lưu, còn bước thăm dò được thực hiện trực tiếp:

1. Python là phiên bản 3.11 đến 3.14, phạm vi của SDK được ghim phiên bản.
2. Phiên bản đã cài đặt của `foundry-local-sdk` chính xác là bản phát hành được ghim phiên bản.
3. Bí danh có trong danh mục. Không thay thế bằng model khác.
4. Bí danh và biến thể CPU của nó lấy từ nguồn `Public` có
   `apache-2.0` hoặc `MIT` giấy phép, và biến thể CPU có liệt kê kích thước tải xuống. Thông tin về
   kích thước được báo cáo để người học có thể xem trước khi tải xuống.
5. Bài học về tác tử yêu cầu cờ gọi công cụ trong danh mục phải là true. Cờ false
   và trường hợp danh mục không báo cáo cờ này đều không đủ điều kiện.
6. Bước thăm dò phải đạt. Một model được chấp nhận dựa trên những gì nó thực hiện chứ không phải dựa vào một cờ: model
   có thể báo cờ là true nhưng vẫn không vượt qua được lượt gọi công cụ khứ hồi. Bài học trò chuyện
   cần một câu trả lời ngắn, còn bài học về tác tử cần một lượt gọi công cụ khứ hồi.

Nếu không có `--live` thì không thể thăm dò, vì vậy kết quả tốt nhất là NOT EXECUTED
(`probe_not_run`, hoặc `sdk_not_installed` khi thiếu SDK). Chỉ bước thăm dò đạt mới được
ACCEPTED. Trường hợp bị từ chối luôn được ưu tiên hơn lý do NOT EXECUTED và cả hai
đều được liệt kê.

Ở đây, bí danh không tồn tại sẽ bị từ chối. Trong một bài học, hãy phân giải bí danh trong mã vào
thời điểm chạy và bỏ qua kèm thông báo rõ ràng; tuyệt đối không thay bằng model khác.

### Lưu danh mục

Công cụ đọc danh mục từ hai tệp được lưu bằng CLI Foundry Local:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Lần chạy đầu tiên của CLI đó sẽ khởi động dịch vụ Foundry Local và có thể tải xuống
các nhà cung cấp thực thi. Kiểm tra trước không bao giờ chạy CLI. Windows PowerShell 5.1
ghi dữ liệu theo UTF-16 khi chuyển hướng đầu ra bằng `>`; công cụ chỉ đọc UTF-8 và báo lỗi
`catalog_unreadable` thay vì tự đoán.

### Chạy công cụ

Một bài học về tác tử dùng bí danh có cờ trong danh mục là false:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen3-embedding-0.6b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen3-embedding-0.6b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen3-embedding-0.6b-generic-cpu:1, download 495 MB, licence apache-2.0, tool flag False
  - tool_flag_false: the catalog says this alias does not support tool calling
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: REJECTED
```

Ngày kiểm tra là ngày hiện tại theo UTC. Máy này không có Foundry Local, vì vậy
trường hợp bị từ chối được liệt kê cùng với lý do NOT EXECUTED. Bí danh vượt qua
mọi bước kiểm tra danh mục trên máy không có Foundry Local sẽ ở trạng thái NOT EXECUTED; điều này
không bao giờ là lỗi và cũng không bao giờ kích hoạt tải xuống:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python và SDK

| Python | SDK đã cài đặt | Kết quả |
|---|---|---|
| 3.11 đến 3.14 | `foundry-local-sdk` 2.4.1 | Tiếp tục kiểm tra danh mục. |
| 3.11 đến 3.14 | Bất kỳ phiên bản nào khác | REJECTED, `sdk_outside_pin`. |
| 3.11 đến 3.14 | Không có | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 trở lên hoặc thấp hơn 3.11 | Bất kỳ phiên bản nào | REJECTED, `python_version_unsupported`. |

Ghim phiên bản SDK trong requirements của bài học như sau:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Các wheel 2.4.1 và 2.5.0 khai báo `Requires-Python: <3.15,>=3.11`. Nếu không có
dấu chỉ báo, pip trên Python 3.15 sẽ âm thầm phân giải về dòng 1.2.x cũ (1.2.4 đã được
ghi nhận) thay vì báo lỗi. Có dấu chỉ báo này, pip sẽ báo lỗi rõ ràng. Không bao giờ chạy
`pip install foundry-local`: tên đó là một chỗ giữ chỗ của bên thứ ba không liên quan.
Cài đặt từ nguồn gói đã được tổ chức của bạn phê duyệt. Kiểm tra trước nghiêm ngặt hơn
pip ở điểm `==`này: phiên bản phát hành trước, phát hành sau hoặc phiên bản cục bộ như
`2.4.1+cpu` sẽ `sdk_outside_pin`.

Các kiểm thử nhanh được ghi lại khi chọn phiên bản ghim cho thấy luồng
công cụ thời tiết chính thức trả lời chính xác với `qwen2.5-0.5b` trên SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
và 2.4.1, còn SDK 2.5.0 thì từ chối. Hãy chạy bước thăm dò trực tiếp trước khi thay đổi
phiên bản ghim.

### Thăm dò trực tiếp

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Với `--live` và không có tệp danh mục, danh sách bí danh và biến thể được lấy từ
SDK đã cài đặt. Khi có cả hai tệp danh mục, các tệp này cung cấp danh mục còn SDK
chỉ được dùng cho bước thăm dò. `--cache-dir` trỏ SDK đến bộ nhớ đệm model.

- Biến thể phải có sẵn trong bộ nhớ đệm cục bộ. Biến thể chưa được lưu vào bộ nhớ đệm sẽ bị
  bỏ qua (NOT EXECUTED, `probe_skipped`) và không bao giờ được tải xuống.
- Bài học trò chuyện đạt yêu cầu khi câu trả lời có từ 1 đến 40 từ.
- Bài học về tác tử đạt yêu cầu khi hoàn tất một lượt gọi khứ hồi với công cụ chỉ đọc,
  `lookup_course_topic`: model phải gọi công cụ, dùng đúng tên và
  đối số hợp lệ, tra cứu phải tìm thấy chủ đề, và câu trả lời cuối cùng phải
  sử dụng kết quả.
- Nội dung lỗi của bước thăm dò bị cắt còn 500 ký tự. Nội dung này có thể chứa đường dẫn cục bộ, vì vậy
  hãy đọc trước khi chia sẻ.
- Kiểm tra trước không bao giờ gọi các hàm SDK để tải xuống model hoặc
  nhà cung cấp thực thi, đăng ký model hoặc khởi động dịch vụ web. Một bài kiểm thử sẽ thất bại nếu
  một trong những tên đó xuất hiện trong mã.
- Luồng trực tiếp chưa được chạy với SDK thực. Xem phần cuối tệp này.

### Vòng đời model cục bộ

Không tìm thấy chính sách vòng đời hoặc ngừng sử dụng Foundry Local. Hãy ghi "không tìm thấy thông báo
nào" cùng ngày tháng và các nguồn đã kiểm tra trong pull request, rồi
kiểm tra lại trước khi phát hành và hàng tháng. Kiểm tra trước không thể làm việc này thay
bạn. Nó chỉ có thể phát hiện khi một bí danh không còn trong danh mục (`alias_missing`).

Một `phi-3` bí danh sẽ thêm cảnh báo `older_family`: hãy ưu tiên một họ model mới hơn trong các
mẫu mới. Đây là ưu tiên về tính cập nhật, không phải thông báo ngừng sử dụng, và cảnh báo
không bao giờ làm thay đổi quyết định.

## Quy tắc và kiểm thử

Mỗi quy tắc, lý do NOT EXECUTED và cảnh báo đều có một bài kiểm thử tên là `test_` cùng với
mã của nó. Một bài kiểm thử bảo vệ trong `tests/test_guards.py` sẽ thất bại khi các bảng này và
mã không khớp nhau.

### Quy tắc vòng đời

| Quy tắc | Loại | Ý nghĩa | Kiểm thử |
|---|---|---|---|
| `inventory_incomplete` | chưa xác minh | Thiếu đường dẫn mẫu, model, vị trí hoặc loại triển khai. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | chưa xác minh | Phiên bản trống, là latest, default hoặc auto, chứ không phải phiên bản chính xác đã được xem xét. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | loại trừ | Phiên bản triển khai được phân giải khác với phiên bản đã xem xét. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | loại trừ | Chính sách nâng cấp có thể chuyển triển khai sang phiên bản khác. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | chưa xác minh | Không ghi nhận chính sách nâng cấp. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | chưa xác minh | Không có hồ sơ vòng đời cho model và phiên bản. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | chưa xác minh | Hồ sơ áp dụng cho vị trí khác nên không có bằng chứng cho vị trí này. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | chưa xác minh | Hồ sơ áp dụng cho loại triển khai khác nên không có bằng chứng cho loại này. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | chưa xác minh | Hai hồ sơ cho cùng một bộ giá trị không thống nhất về giai đoạn hoặc ngày tháng. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | loại trừ | Giai đoạn là bản xem trước. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | loại trừ | Giai đoạn là cũ/di sản. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | loại trừ | Giai đoạn là sắp ngừng, đã ngừng hoặc đã nghỉ hưu. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | chưa xác minh | Giai đoạn chưa phổ biến rộng rãi và không thuộc loại mà kiểm tra trước nhận biết (ví dụ Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | chưa xác minh | Ngày ngừng hỗ trợ bị thiếu hoặc không phải ngày tháng hợp lệ. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | chưa xác minh | Ngày nghỉ hưu bị thiếu hoặc không phải ngày tháng hợp lệ. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | loại trừ | Ngày ngừng hỗ trợ vào hoặc trước ngày chốt (chưa xác minh nếu ngày tháng chỉ là cận dưới). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | loại trừ | Ngày nghỉ hưu vào hoặc trước ngày chốt (chưa xác minh nếu ngày tháng chỉ là cận dưới). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | chưa xác minh | Cận dưới chỉ hợp lệ với đám mây công cộng và model chưa được tinh chỉnh. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | chưa xác minh | Mốc thời gian không có nội dung bằng chứng cho biết ngày tháng được lấy từ đâu. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | chưa xác minh | Hồ sơ không liệt kê nguồn nào. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | chưa xác minh | Thiếu ngày kiểm tra UTC, ngày này không hợp lệ hoặc muộn hơn ngày tham chiếu. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | chưa xác minh | Ngày kiểm tra cũ hơn ngày tham chiếu hơn một tháng dương lịch. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | loại trừ hoặc chưa xác minh khi phụ thuộc là | Một phụ thuộc ẩn (bộ chấm điểm, mô hình công cụ, định nghĩa tác tử, bộ định tuyến) không vượt qua cùng các quy tắc. | `LifecycleRuleTests.test_ineligible_dependency` |

### Vòng đời: NOT EXECUTED

| Lý do | Loại | Ý nghĩa | Kiểm thử |
|---|---|---|---|
| `no_inventory` | chưa thực thi | Danh mục kiểm kê không liệt kê mẫu nào được phát hành nên không có gì được kiểm tra. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | chưa thực thi | Không có hồ sơ vòng đời nên không thể đưa ra bằng chứng. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | chưa thực thi | Dữ liệu vòng đời được xuất mà không đăng nhập; đây không phải bằng chứng. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | chưa thực thi | Thiếu tệp dữ liệu, tệp không phải JSON UTF-8 hoặc có cấu trúc không đúng. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Quy tắc Foundry Local

| Quy tắc | Loại | Ý nghĩa | Kiểm thử |
|---|---|---|---|
| `python_version_unsupported` | bị từ chối | Python nằm ngoài phiên bản 3.11 đến 3.14, phạm vi của SDK được ghim phiên bản. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | bị từ chối | foundry-local-sdk đã cài đặt không đúng chính xác bản phát hành được ghim phiên bản. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | bị từ chối | Bí danh không có trong danh mục. Không thay thế bằng model khác. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | bị từ chối | Bản ghi bí danh hoặc biến thể CPU của nó không lấy từ nguồn Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | bị từ chối | Thiếu giấy phép hoặc giấy phép không phải apache-2.0 hay MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | bị từ chối | Bí danh không có biến thể CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | bị từ chối | Biến thể CPU không liệt kê kích thước tải xuống. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | bị từ chối | Bài học tác tử cần gọi công cụ, nhưng cờ trong danh mục là false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | bị từ chối | Bài học tác tử cần gọi công cụ, nhưng danh mục không có cờ này. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | bị từ chối | Đã chạy phép thăm dò và mô hình không vượt qua, bất kể cờ có giá trị gì. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: CHƯA THỰC THI

| Lý do | Loại | Ý nghĩa | Kiểm thử |
|---|---|---|---|
| `sdk_not_installed` | chưa thực thi | foundry-local-sdk chưa được cài đặt, vì vậy không có Foundry Local ở đây. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | chưa thực thi | Không có dữ liệu danh mục. Hãy truyền cả hai tệp danh mục hoặc dùng --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | chưa thực thi | Thiếu tệp danh mục, tệp không phải JSON UTF-8 hoặc có cấu trúc không đúng. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | chưa thực thi | Không yêu cầu phép thăm dò trực tiếp. Hãy truyền --live cùng biến thể đã được lưu trong bộ nhớ đệm. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | chưa thực thi | Biến thể không có trong bộ nhớ đệm mô hình cục bộ; bước kiểm tra trước này không bao giờ tải xuống. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | chưa thực thi | Không thể mở môi trường chạy trực tiếp. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: cảnh báo

| Cảnh báo | Loại | Ý nghĩa | Kiểm thử |
|---|---|---|---|
| `older_family` | cảnh báo | Dòng phi-3 đã cũ; các mẫu mới nên ưu tiên dòng mới hơn. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | cảnh báo | Phép thăm dò đã hoàn tất nhưng thao tác đóng SDK không thành công. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Các trường hợp khác và kiểm thử tương ứng

| Trường hợp | Kiểm thử |
|---|---|
| Một bộ giá trị đủ điều kiện có bằng chứng, với cả hai mốc thời gian đều muộn hơn, được chấp nhận | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Mốc thời gian trùng ngày giới hạn bị từ chối | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Cận dưới muộn hơn ngày giới hạn một ngày được chấp nhận | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Mốc thời gian nào nằm trong khoảng thời gian đều khiến mẫu bị từ chối | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Ngày giới hạn được chặn ở ngày cuối tháng | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` phiên bản 2025-12-11 ngừng hoạt động vào 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` phiên bản 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Một thông báo ngừng hỗ trợ chỉ được nêu trong chú thích cuối trang | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Mỗi dữ liệu kiểm thử bị từ chối kích hoạt quy tắc riêng của nó | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Một bộ chấm điểm đã ngừng hỗ trợ sẽ từ chối mẫu | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Bản xuất không xác thực là CHƯA THỰC THI | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Mọi kết quả vòng đời đều báo cáo không có lệnh gọi mạng | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Bài học trò chuyện chỉ được chấp nhận sau khi vượt qua phép thăm dò | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Bài học tác tử chỉ được chấp nhận sau một lượt trao đổi công cụ thành công | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Máy không có Foundry Local sẽ ở trạng thái CHƯA THỰC THI và không mở gì cả | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Lượt chạy trực tiếp không đụng đến biến thể chưa được lưu trong bộ nhớ đệm | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Dữ liệu kiểm thử

Tất cả dữ liệu kiểm thử là JSON ngoại tuyến, có `description`. Không dữ liệu nào chứa tenant,
gói đăng ký, tên triển khai, khóa hoặc endpoint.

| Dữ liệu kiểm thử | Nội dung |
|---|---|
| `lifecycle/records.json` | Các bản ghi vòng đời. Tệp `gpt-5.2`, `gpt-4o-mini` và `mistral-document-ai-2512` chứa các giá trị lấy từ danh sách mô hình theo khu vực và lịch ngừng hoạt động vào ngày 2026-12-11 (thời điểm `gpt-5.2` ngừng hỗ trợ là một cận dưới). Mọi `example-*` bản ghi đều là DỮ LIỆU TỔNG HỢP. |
| `lifecycle/records_unauthenticated.json` | Một lần thử xuất dữ liệu khi chưa đăng nhập. |
| `lifecycle/inventory_eligible.json` | Các mẫu TỔNG HỢP được chấp nhận vào ngày 2026-12-11. |
| `lifecycle/inventory_regression.json` | Ba mẫu hồi quy, tất cả đều bị từ chối vào ngày 2026-12-11. |
| `lifecycle/inventory_rejections.json` | Các mẫu TỔNG HỢP, mỗi mẫu kích hoạt một quy tắc. |
| `lifecycle/inventory_empty.json` | Không có mẫu nào: CHƯA THỰC THI. |
| `foundry_local/aliases.json` | Cấu trúc của `foundry model list -o json`: chín bản ghi được sao chép từ một bản xuất thực tế và ba bản TỔNG HỢP `example-*` ghi cho các quy tắc về nguồn, giấy phép và kích thước. |
| `foundry_local/variants.json` | Cấu trúc của `foundry model list --variants -o json`, với cùng tỷ lệ giữa dữ liệu thực tế và TỔNG HỢP. |
| `foundry_local/environments.json` | Các tổ hợp Python và SDK được nêu tên, bao gồm Python 3.15 cùng SDK 2.5.0 và 1.2.4. Đây là mô tả, không phải trình thông dịch thực tế. |
| `foundry_local/probe_results.json` | Kết quả thăm dò được dùng làm đối tượng giả lập kiểm thử. Hai lần thất bại được ghi nhận từ SDK 2.5.0; các dạng vượt qua và chưa lưu trong bộ nhớ đệm được tạo dựng. |

Các đường dẫn trong danh mục là phần giữ chỗ, không phải tệp trong kho lưu trữ này.
Ngày tháng trong các bản ghi thực tế được đọc vào 2026-12-11 và sẽ trở nên lỗi thời: hãy làm mới
chúng từ các nguồn trước khi dựa vào đó để đưa ra quyết định mới.

## Những điều chưa được xác minh

- Phép thăm dò Foundry Local trực tiếp chưa được chạy với SDK thực. Các bài kiểm thử
  chỉ kiểm tra phép thăm dò này thông qua SDK giả lập (`tests/_fake_sdk.py`).
- Chưa xác minh được liệu việc khởi tạo SDK hoặc liệt kê danh mục của SDK có tạo ra
  các yêu cầu mạng hay không. Hãy xem `--live` là có thể sử dụng mạng.
- Cách danh mục SDK ánh xạ tới `Public` nguồn chưa được xác minh. Trong một
  lượt chạy được ghi nhận, SDK liệt kê 52 bí danh trong khi CLI liệt kê 53, nhưng không có
  `deepseek-r1-1.5b`. Danh mục trực tiếp báo cáo bí danh đó là `alias_missing` còn bản xuất
  của CLI là `no_cpu_variant`. Cả hai đều từ chối.
- Các dạng đầu ra của `az cognitiveservices model list` và của lệnh
  liệt kê các lượt triển khai chưa được xác minh.
- Các lần thất bại được ghi nhận sử dụng SDK 2.5.0, không phải phiên bản 2.4.1 đã ghim. Phép thăm dò
  `lookup_course_topic` chưa được chạy trên phiên bản 2.4.1.
- Giả định mỗi bí danh có một biến thể CPU: biến thể đầu tiên được liệt kê.
- Ngày giờ không có độ lệch múi giờ được hiểu là UTC.
- Các bài kiểm thử rào chắn là công tắc phát hiện lỗi, không phải bằng chứng. Chúng kiểm tra phần nhập và tên, nhưng
  không thể chứng minh rằng không có đường dẫn mã nào truy cập mạng.
- Các bài kiểm thử chỉ được chạy trên Windows, với Python từ 3.10 đến 3.15.2. Trường hợp Python 3.15
  của bước kiểm tra trước Foundry Local được xác thực bằng môi trường được mô tả,
  chứ không phải bằng SDK trên trình thông dịch 3.15 thực tế, vì SDK đã ghim không
  hỗ trợ 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->