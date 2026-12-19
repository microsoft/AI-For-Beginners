# Sử dụng Microsoft Foundry trên đám mây (Phần bổ sung tùy chọn)

> **Đã xác thực trực tiếp với một dự án Foundry có triển khai GlobalStandard gpt-5.4-mini, ngày 2026-12-11**, chỉ với một triển khai gốc. **Chưa xác thực trực tiếp:** kết nối dự án, các mô hình khác, chỉ có vai trò Foundry User, giới hạn HTTP 429, đối số công cụ sai định dạng và mọi hệ thống ngoài Windows với Python 3.13 (xem [Những gì chúng tôi đã kiểm thử và chưa kiểm thử](#what-we-tested-and-what-we-did-not)).
>
> **Phần bổ sung này cần có gói đăng ký Azure và có thể phát sinh chi phí** (xem [Chi phí](#cost)). Nếu bạn chưa có gói đăng ký, hãy bắt đầu với [Foundry Local](../X2-FoundryLocal/README.md), chạy mô hình trên máy tính của bạn mà không cần tài khoản.

Chào mừng! Trong phần lớn khóa học, mã của bạn chạy trên máy tính của chính bạn. Phần bổ sung tùy chọn này cho biết điều gì thay đổi khi mô hình chạy trên **đám mây**, trong một **dự án Microsoft Foundry** mà bạn hoặc giảng viên sở hữu. Bạn sẽ gửi yêu cầu đầu tiên, tìm hiểu cách mô hình kết nối với dự án, tạo và gọi một **tác tử prompt**, rồi chạy cùng 20 câu hỏi gắn nhãn qua hai tuyến của **Microsoft Agent Framework**, để bạn có thể so sánh các tuyến bằng một bộ tiêu chí cố định.

Không bài học nào khác phụ thuộc vào bài này, vì vậy bạn có thể bỏ qua lúc này và quay lại bất cứ khi nào muốn.

| Phần | Tệp | Việc bạn sẽ làm |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Tìm hiểu mô hình nào nằm sau tên triển khai của bạn, rồi gửi một prompt ngắn, giả lập |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Tìm hiểu hai cách mô hình kết nối với dự án và liệt kê những gì dự án của bạn có (chỉ đọc) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Tạo tác tử prompt có phiên bản với tên dùng một lần, gọi tác tử rồi xóa đi |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Chạy cùng các câu hỏi và cùng bộ tiêu chí qua hai tuyến Agent Framework, rồi so sánh kết quả |
| 5 (tùy chọn) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Chạy cùng các câu hỏi khi có và không có một **kỹ năng tác tử**, chỉ gồm văn bản nhỏ, rồi xem khi nào mô hình tải kỹ năng đó |

## Bạn sẽ học được gì

* Dự án Foundry, điểm cuối dự án và triển khai mô hình là gì
* Cách đăng nhập bằng Microsoft Entra ID thay vì khóa API và bạn cần vai trò nào
* Cách gửi yêu cầu đến Responses API bằng Azure AI Projects SDK và cách kiểm tra mô hình thực sự đứng sau tên triển khai
* Sự khác nhau giữa triển khai gốc và kết nối dự án đến mô hình trong một tài nguyên khác
* Cách tạo, gọi và xóa tác tử prompt có phiên bản
* Tác tử do ứng dụng sở hữu khác với tác tử do dịch vụ quản lý như thế nào khi dùng cùng tác vụ và cùng bộ tiêu chí
* Cách chấm điểm câu trả lời bằng bộ tiêu chí cố định, nêu mẫu số và tự xem xét một lỗi
* Kỹ năng tác tử là gì, kỹ năng đó đến với mô hình theo từng bước ra sao và cách xem xét kỹ năng trước khi tin tưởng (phần 5 tùy chọn)
* Chi phí của yêu cầu đầu tiên, một lượt chạy tác tử và toàn bộ bài học trước khi bạn chạy chúng

## Microsoft Foundry là gì?

**Microsoft Foundry** là nền tảng đám mây của Microsoft để xây dựng ứng dụng và tác tử AI. Bạn tổ chức công việc trong một **dự án**. Dự án lưu trữ **các triển khai mô hình**, các tác tử và kết nối đến những tài nguyên khác, đồng thời có một địa chỉ web duy nhất gọi là **điểm cuối dự án**. Mã của bạn đăng nhập bằng **Microsoft Entra ID**, dịch vụ đăng nhập bảo vệ tài khoản Azure của bạn; dịch vụ sẽ quyết định tài khoản được phép làm gì thông qua một **vai trò**.

Một số thuật ngữ được dùng trong phần bổ sung này:

| Thuật ngữ | Ý nghĩa ở đây |
|---|---|
| Dự án Foundry | không gian làm việc trong gói đăng ký Azure của bạn, lưu trữ các triển khai, tác tử và kết nối |
| điểm cuối dự án | địa chỉ web của dự án, có dạng `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Đây không phải bí mật, nhưng đừng đăng công khai |
| triển khai mô hình | bản sao có tên của một mô hình mà dự án có thể gọi. Người tạo chọn tên, vì vậy tên triển khai chỉ là biệt danh, không chứng minh đó là mô hình nào |
| Responses API | định dạng yêu cầu mà các tập lệnh dùng để gửi prompt và nhận câu trả lời. Trên điểm cuối dự án, định dạng này tương thích với OpenAI Responses API |
| Microsoft Entra ID | dịch vụ đăng nhập của Microsoft. Bạn đăng nhập một lần bằng `az login`, rồi các tập lệnh dùng lại phiên đăng nhập đó. Không dùng khóa API |
| vai trò | tập hợp quyền trong Azure. Vai trò có ít quyền nhất cho phần bổ sung này là **Foundry User** (xem [Vai trò bạn cần](#the-role-you-need-foundry-user)) |
| mã thông báo | một đoạn văn bản ngắn, gần bằng một từ ngắn hoặc một phần của từ. Mô hình đọc và tạo mã thông báo, dịch vụ thường tính phí theo mã thông báo |
| tác tử prompt | mô hình, chỉ dẫn và công cụ tùy chọn được lưu trong dự án dưới một tên và số phiên bản |
| công cụ | một hàm thông thường mà mô hình có thể *yêu cầu* mã của bạn chạy. Ở đây, đó là thao tác tra cứu chỉ đọc một bài học trong khóa học |
| Microsoft Agent Framework | thư viện nguồn mở của Microsoft để xây dựng tác tử bằng Python và .NET. Phần bổ sung này dùng gói Python của thư viện |

Tên Foundry đã thay đổi theo thời gian. Các trang và ảnh chụp màn hình cũ có thể ghi *Azure AI Foundry* hoặc *Azure AI Studio*, và tên các vai trò cũng đã được đổi. Cổng Foundry có nút bật/tắt **Foundry mới** . Hãy bật nút này vì các bước bên dưới áp dụng cho cổng mới.

## Foundry Local hay dự án Foundry được lưu trữ?

Cả hai tuyến đều dùng từ *Foundry*, , nhưng đó là hai thứ khác nhau. Foundry Local chạy mô hình trên máy tính của bạn. Dự án Foundry được lưu trữ chạy mô hình trên đám mây.

| | Foundry Local ([phần bổ sung còn lại](../X2-FoundryLocal/README.md)) | Dự án Foundry được lưu trữ (phần bổ sung này) |
|---|---|---|
| Nơi mô hình chạy | trên máy tính của bạn | trên đám mây, trong khu vực Azure của triển khai |
| Những gì bạn cần | không cần tài khoản, khóa hay thanh toán | gói đăng ký Azure, dự án Foundry, triển khai mô hình và một vai trò |
| Chi phí | không mất phí dịch vụ. Tài nguyên xử lý và ổ đĩa của máy tính bạn sẽ được sử dụng | thường tính phí theo mã thông báo, vì vậy mỗi lần chạy đều tốn chi phí |
| Đăng nhập | không cần | Microsoft Entra ID (`az login`) |
| Mô hình nào | mô hình bạn chọn và tải xuống | mô hình đứng sau tên triển khai của bạn. Tên không xác định được danh tính mô hình, nên tập lệnh 01 đọc lại thông tin này |
| Văn bản của bạn được gửi đi đâu | prompt và câu trả lời được xử lý trên máy tính của bạn | prompt được gửi đến dịch vụ. Chỉ dùng dữ liệu giả lập hoặc dữ liệu đã được cho phép |
| Ai duy trì mô hình luôn sẵn sàng | bạn, dưới dạng một tệp trên ổ đĩa | dịch vụ và chủ sở hữu triển khai. Mô hình sẽ bị ngừng cung cấp theo lịch đã công bố |
| Điều gì có thể xảy ra | tệp tải xuống lớn, máy tính chậm | sự cố đăng nhập hoặc vai trò, giới hạn hạn ngạch (HTTP 429), triển khai bị thiếu hoặc đã ngừng cung cấp, hóa đơn bất ngờ |
| Phù hợp để | học mà không cần tài khoản | dự án chung của lớp, tác tử được dịch vụ lưu trữ và thực hành những thói quen cần thiết cho các dự án thực tế |

Nếu đây là lần đầu bạn làm quen với những nội dung này, hãy học [phần bổ sung Foundry Local](../X2-FoundryLocal/README.md) trước tiên. Đây là bước khởi đầu: không cần gói đăng ký và dạy các ý tưởng về chấm điểm được dùng lại trong phần bổ sung này.

Bạn cũng có thể gọi trực tiếp mô hình được lưu trữ thông qua địa chỉ của tài nguyên Azure chứa mô hình đó mà không cần dự án. Tuyến này không có tác tử, đánh giá hay công cụ nền tảng Foundry, nên phần bổ sung này không sử dụng; chúng tôi cũng chưa kiểm thử tuyến đó.

## Ai sở hữu những gì?

Tập lệnh 01 là trường hợp đơn giản nhất: mã của bạn gửi prompt thẳng đến một triển khai trong dự án và không lưu gì ngoài phản hồi (xem [Chi phí](#cost)). Tập lệnh 03 và 04 bổ sung *tác tử*, và từ *tác tử* có thể mang hai nghĩa khác nhau. Hãy đọc bảng này trước khi chạy tập lệnh 04:

| | Tuyến 1: do ứng dụng sở hữu (`Agent` + `FoundryChatClient`) | Tuyến 2: do dịch vụ quản lý (`FoundryAgent`) |
|---|---|---|
| Đây là gì | một `Agent` đối tượng tồn tại trong tiến trình Python của bạn và gọi triển khai | ứng dụng khách cho một tác tử được lưu trong dự án, gắn với một tên và số phiên bản |
| Ai sở hữu chỉ dẫn và bộ tiêu chí | tập lệnh của bạn | phiên bản tác tử đã lưu (tập lệnh 04 tạo một tác tử dùng một lần từ cùng nội dung văn bản) |
| Ai khai báo công cụ | tập lệnh của bạn | phiên bản tác tử đã lưu |
| Ai chạy hàm | tập lệnh của bạn | tập lệnh của bạn. Dịch vụ không chạy `lookup_lesson`hàm đó; dịch vụ yêu cầu mã của bạn chạy hàm |
| Mô hình nào | triển khai có tên được chỉ định trong `FOUNDRY_MODEL_DEPLOYMENT` | mô hình (hoặc kết nối) được lưu trong phiên bản tác tử. Agent Framework không nhận thiết lập mô hình cho tuyến này |
| Những gì được lưu trong dự án | phản hồi, được lưu trong 30 ngày theo mặc định | tác tử và các phiên bản của tác tử, cùng với phản hồi |
| Những gì bạn phải dọn dẹp | không có gì bạn đã tự tạo | tác tử dùng một lần. Các tập lệnh xóa tác tử trong một `finally` khối |
| Những gì bạn phải trả phí | mã thông báo mô hình | mã thông báo mô hình (một lượt chạy tác tử được tính phí dựa trên các lệnh gọi mô hình và mọi công cụ; phần bổ sung này không dùng công cụ phía dịch vụ) |

* **Mỗi câu hỏi bắt đầu mới** ở cả hai tuyến. Trong một câu hỏi, yêu cầu tiếp theo sau khi gọi công cụ tham chiếu yêu cầu trước đó bằng ID của yêu cầu đó: cả hai tuyến đều gửi `previous_response_id` cho yêu cầu tiếp theo đó. Lần chạy trực tiếp của chúng tôi xác nhận dịch vụ thực tế chấp nhận yêu cầu tiếp theo này trong tập lệnh 03 và cả hai tuyến của tập lệnh 04.
* Một `Agent` trong tiến trình Python của bạn **không phải** là tác tử do Foundry lưu trữ. Triển khai tác tử được lưu trữ và xây dựng hệ thống gồm nhiều tác tử nằm ngoài phạm vi của phần bổ sung này.
* Các tập lệnh không dùng API Assistants cũ (threads và runs) và không dùng tính năng chỉ có trong bản xem trước.

## Trước khi bắt đầu

Trong lớp học, giảng viên thường chuẩn bị dự án, triển khai và vai trò. Nếu tự học, [hướng dẫn nhanh của Microsoft về thiết lập tài nguyên Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) sẽ chỉ cho bạn cách thực hiện.

| Những gì bạn cần | Chi tiết |
|---|---|
| Một gói đăng ký Azure | của bạn, của trường hoặc của giảng viên. Phần bổ sung này có thể phát sinh chi phí, vì vậy hãy đọc [Chi phí](#cost) trước |
| Một dự án Foundry | được tạo trên cổng Foundry tại [ai.azure.com](https://ai.azure.com) khi nút bật/tắt **Foundry mới** đang bật. Bạn cần điểm cuối dự án của dự án đó |
| Một triển khai mô hình trong dự án đó | một triển khai có mô hình hỗ trợ Responses API và gọi công cụ, trong khu vực bạn có hạn ngạch. Phần bổ sung này không đề xuất mô hình nào: hãy hỏi giảng viên nên dùng triển khai nào. Mô hình cần tiếp tục khả dụng ít nhất sáu tháng sau khi lớp học kết thúc, vì vậy hãy kiểm tra ngày ngừng cung cấp |
| Đăng nhập Microsoft Entra | Azure CLI, đã đăng nhập bằng `az login` ([cài đặt Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Một vai trò | **Foundry User** trên dự án hoặc tài nguyên Foundry của bạn (xem bên dưới) |
| Python | từ 3.11 đến 3.14. Các tập lệnh sẽ dừng và hiển thị thông báo nếu phiên bản nằm ngoài phạm vi này. Lần chạy trực tiếp của chúng tôi dùng Python 3.13.14 trên Windows. Các kiểm thử ngoại tuyến của chúng tôi chạy đạt trên Windows với Python 3.11, 3.12, 3.13 và 3.14 |
| Dung lượng đĩa | khoảng 110 MB cho các gói Python |
| Thời gian | đo một lần trên Windows, nên không đảm bảo: tập lệnh 01 mất khoảng 10 giây, tập lệnh 03 khoảng 24 giây (trong đó, thời gian tạo tác tử mất khoảng 11 giây), tập lệnh 04 với `--limit 5` khoảng 36 giây và toàn bộ tập lệnh 04 khoảng 78 giây. Đăng nhập có thể mất thêm khoảng một giây trong khi thư viện đăng nhập thử các nguồn thông tin xác thực khác trước khi dùng `az login` phiên. Lần khởi chạy đầu tiên của mỗi tập lệnh có thể lâu hơn vì Python tải các gói lớn (30 đến 60 giây trong một số lần chạy ngoại tuyến của chúng tôi trên máy tính Windows đang bận) |

Nếu bạn chưa thiết lập Python cho khóa học, hãy bắt đầu với [Cách chạy mã](../../0-course-setup/how-to-run.md).

### Vai trò bạn cần: Foundry User

**Foundry User** là vai trò có ít quyền nhất mà Microsoft Learn đề xuất cho những người xây dựng và kiểm thử tác tử, đồng thời sử dụng mô hình đã triển khai. Hãy yêu cầu vai trò này, không yêu cầu Owner hoặc Contributor. **Chúng tôi chưa xác minh rằng chỉ riêng Foundry User là đủ (CHƯA XÁC MINH):** tài khoản chúng tôi dùng trong lần chạy trực tiếp cũng có các vai trò rộng hơn, nên lần chạy đó không cho biết chỉ riêng Foundry User có thể làm gì.

* **Tên:** Foundry User trước đây có tên là **Azure AI User** cho đến khi Microsoft đổi tên các vai trò Foundry. Các quyền không thay đổi. Các trang cũ và một số nơi trong cổng có thể vẫn hiển thị tên cũ trong khi quá trình đổi tên đang được triển khai.
* **Phạm vi:** trang về vai trò của Microsoft cho biết cần gán vai trò này trên **tài nguyên Foundry**, và phần tổng quan về SDK cho biết cần gán trên **dự án Foundry**. Hãy yêu cầu cấp quyền trên dự án; nếu đăng nhập hoặc gọi vẫn thất bại, hãy yêu cầu cấp quyền trên tài nguyên. Chúng tôi chưa xác minh phạm vi nào là đủ cho mọi lệnh gọi trong phần bổ sung này.
* **Vai trò này không thể làm gì:** tạo dự án hoặc tài khoản, quản lý triển khai mô hình hay phát hành tác tử. Phần bổ sung này không cần thực hiện những việc đó.
* **Các thao tác tra cứu chỉ đọc:** các tập lệnh 01 và 04 đọc thông tin chi tiết của triển khai, còn phần 2 liệt kê các triển khai và kết nối. Những thao tác tra cứu này hoạt động trong lần chạy trực tiếp của chúng tôi, nhưng tài khoản có các vai trò rộng hơn, nên chúng tôi chưa xác minh rằng chỉ riêng Foundry User có thể đọc chúng. Nếu thao tác tra cứu bị từ chối, tập lệnh cho biết danh tính mô hình là `UNVERIFIED` và tiếp tục với triển khai bạn đã chỉ định. Tập lệnh không bao giờ chuyển sang một triển khai khác.
* **Ai cấp quyền:** chủ sở hữu dự án hoặc tài nguyên. Trong cổng thông tin Foundry, chủ sở hữu mở mục **Quản lý**, rồi chọn **Chi tiết dự án**, rồi chọn **Người dùng**, rồi chọn **Thêm người dùng**.
* **Trong các tập lệnh:** Microsoft Learn khuyên dùng ID định nghĩa của vai trò thay vì tên vai trò trong thời gian triển khai đổi tên. Phần bổ sung này không gán vai trò nào bằng mã, nên không cần dùng cả hai.

Các tập lệnh không bao giờ dùng khóa API. Khóa bỏ qua bước kiểm tra vai trò, vì vậy chúng tôi chỉ dùng Microsoft Entra ID. Trang về [vai trò](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) có thông tin chi tiết.

### Khu vực và hạn ngạch

Một triển khai nằm trong một khu vực Azure, và không phải mô hình nào cũng được cung cấp ở mọi khu vực. Mỗi triển khai sử dụng **hạn ngạch**: một giới hạn được đặt theo từng đăng ký, khu vực và mô hình, đo bằng số token mỗi phút. Nếu nhiều học viên dùng chung một triển khai, hoặc bạn chạy tập lệnh 04 nhiều lần liên tiếp, dịch vụ có thể trả về **HTTP 429** (quá nhiều yêu cầu). Khi đó, tập lệnh sẽ báo "Giới hạn tốc độ hoặc hạn ngạch (HTTP 429)". Hãy đợi một phút rồi chạy lại, hoặc yêu cầu giảng viên cấp thêm hạn ngạch. Để chạy ít hơn, hãy dùng `python 04_agent_framework.py --limit 5`. Có thể cần một vai trò khác để xem hạn ngạch, vì vậy hãy hỏi giảng viên.

Đọc thêm trên các trang của Microsoft về [hạn ngạch](https://learn.microsoft.com/azure/foundry/how-to/quota) và [tính khả dụng theo khu vực](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Chi phí

> **Chạy các tập lệnh này không miễn phí.** Chúng tôi đã đo số lượng yêu cầu và token một lần trong một lần chạy trực tiếp, nhưng không nêu giá và không thể cho biết chi phí bằng tiền là bao nhiêu. Hãy dùng phần này để ước tính trước khi chạy bất cứ thứ gì.

* Các loại triển khai tiêu chuẩn tính phí **theo token**: số token trong lời nhắc cộng với số token trong câu trả lời. Một loại triển khai *được cấp phát* tính phí theo giờ cho dung lượng được dành riêng, bất kể có xử lý yêu cầu hay không. Tập lệnh 01 in loại triển khai của bạn.
* Một lần chạy tác tử được tính phí cho các lệnh gọi mô hình, cộng với mọi công cụ mà dịch vụ chạy. Phần bổ sung này không dùng công cụ phía dịch vụ.
* Chúng tôi không nêu giá vì giá phụ thuộc vào mô hình, khu vực và loại triển khai. Hãy dùng [hướng dẫn ước tính chi phí](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) cùng bảng giá của riêng bạn.

| Tập lệnh | Số yêu cầu được gửi (ít nhất) | Trong đó, số lệnh gọi mô hình (ít nhất) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| danh sách trong phần 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (toàn bộ 20 câu hỏi) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (toàn bộ 20 câu hỏi) | 41 | 40 |

*Yêu cầu* bao gồm các thao tác tra cứu chỉ đọc và các lệnh tạo, xóa một tác tử. *Lệnh gọi mô hình* là các yêu cầu Responses sử dụng token. Số lượng là **mức tối thiểu**: giả định rằng mô hình gọi công cụ một lần cho câu hỏi dùng công cụ và không bao giờ gọi cho câu hỏi gán nhãn. Nếu mô hình gọi công cụ thường xuyên hơn, tập lệnh sẽ gửi thêm yêu cầu, đến một giới hạn cố định. Trong lần chạy trực tiếp của chúng tôi, toàn bộ tập lệnh 04 đã gửi 49 yêu cầu, trong đó có 45 lệnh gọi mô hình, vì ở Tuyến 2, mô hình đã gọi công cụ cho một câu hỏi gán nhãn. Với tập lệnh 05, mức tối thiểu là một lần tra cứu triển khai cộng với một lệnh gọi mô hình cho mỗi câu hỏi trong mỗi lần chạy trong hai lần chạy. Mỗi khi mô hình tải kỹ năng hoặc đọc một trong các tệp của kỹ năng, lần chạy B sẽ gửi thêm một lệnh gọi mô hình (tối đa thêm 3 lần cho mỗi câu hỏi), và mỗi lệnh gọi đó lặp lại nội dung văn bản của kỹ năng, nên số token đầu vào tăng lên. Trong lần chạy trực tiếp duy nhất của chúng tôi, `--limit 5` đã thực hiện 13 lệnh gọi mô hình (5 trong lần chạy A và 8 trong lần chạy B), và lần chạy B đọc 6.706 token đầu vào so với 624 trong lần chạy A.

Một lần chạy đầy đủ tập lệnh 04 sử dụng khoảng 10.000 đến 15.000 token. Đây là ước tính sơ bộ dựa trên kích thước lời nhắc. Trong lần chạy trực tiếp duy nhất của chúng tôi, tổng số đo được là khoảng 12.400 token cho cả hai tuyến. Tập lệnh 04 in tổng số thực tế khi chạy xong.

* Dữ liệu chi phí có thể mất từ 8 đến 24 giờ mới xuất hiện trong Azure. Ngân sách trong Azure Cost Management gửi cảnh báo nhưng không ngăn chi tiêu. Xem [Quản lý chi phí](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Xóa những gì bạn không còn cần (xem [Bước 9](#step-9-clean-up)).

## Các bước

Chạy mọi lệnh từ thư mục này (`lessons/X-Extras/X3-Foundry`), trong cùng một cửa sổ terminal.

### Bước 1: Tạo môi trường ảo và cài đặt các gói

Một **môi trường ảo** là một thư mục riêng chứa các gói Python. Dùng môi trường này giúp các gói tránh xa `ai4beg` môi trường của khóa học.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS hoặc Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` ghim chính xác các phiên bản mà chúng tôi đã kiểm thử. Có các bản phát hành mới hơn và chúng tôi chưa kiểm thử chúng. Nếu nâng cấp, trước tiên hãy chạy các bài kiểm thử ngoại tuyến (xem [Chạy bài kiểm thử ngoại tuyến](#run-the-offline-tests)).

### Bước 2: Đăng nhập

```text
az login
```

Một cửa sổ trình duyệt sẽ mở ra. Hãy chọn tài khoản có vai trò **Foundry User** Nếu bạn thuộc nhiều đối tượng thuê (tổ chức), hãy thêm `--tenant <your-tenant-id>` để chọn đúng đối tượng thuê.

Các tập lệnh dùng `DefaultAzureCredential`, công cụ này tìm thông tin đăng nhập trên máy tính của bạn, bao gồm cả `az login` phiên. Công cụ thử lần lượt nhiều nguồn, trong đó nguồn đầu tiên là một nhóm `AZURE_` biến môi trường. Nếu bạn đặt các biến như vậy cho công việc khác, công cụ có thể đăng nhập bằng danh tính đó thay thế. Nếu gặp lỗi quyền bất ngờ, hãy xóa các biến đó khỏi terminal này rồi chạy `az account show` để xem tài khoản nào `az login` đang được sử dụng.

### Bước 3: Đặt hai biến môi trường

Một **biến môi trường** là một thiết đặt có tên mà terminal truyền cho các chương trình bạn khởi chạy từ đó. Các tập lệnh đọc thiết đặt từ hai biến sau:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS hoặc Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Thay từng chỗ giữ chỗ, kể cả dấu ngoặc nhọn.

* **`FOUNDRY_PROJECT_ENDPOINT`:** mở [ai.azure.com](https://ai.azure.com) với nút bật **New Foundry** , chọn dự án của bạn và sao chép điểm cuối dự án từ trang chào mừng của dự án. Một số trang gọi trang đó là *Trang chủ* hoặc *Tổng quan*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** tên *của triển khai, không phải tên mô hình. Tìm trong* Tạo dựng **rồi chọn**, Mô hình **trên một số trang là** (Tạo dựng **rồi chọn**, Triển khai **Tên các mục trong menu có thể thay đổi; nếu không tìm thấy, hãy hỏi giảng viên.**)Đây là hai thiết đặt duy nhất mà các tập lệnh đọc. Thư viện đăng nhập cũng đọc các biến riêng của nó

biến `AZURE_` xem Bước 2 (. Các tập lệnh không đọc tệp)nào, và cả hai thiết đặt đều không có giá trị mặc định. Đó là chủ ý: tập lệnh không bao giờ có thể dùng mô hình mà bạn chưa chọn. Nếu thiếu thiết đặt, tập lệnh sẽ dừng và thông báo cho bạn. Đừng đưa khóa vào các biến này và đừng đưa chúng vào kho mã. Bạn phải đặt lại chúng trong mỗi cửa sổ terminal mới. `.env` Bước 4: Gửi phản hồi đầu tiên

### Tập lệnh thực hiện hai việc:

```text
python 01_first_response.py
```

Nó

1. tra cứu **triển khai của bạn** chỉ đọc (và in thông tin mà dự án cho biết nằm sau tên đó: nhà phát hành, mô hình, phiên bản, loại triển khai và các chức năng. Tên triển khai chỉ là biệt danh, vì vậy hãy đọc báo cáo này trước khi tin vào bất kỳ câu trả lời nào. Báo cáo không thể hiển thị đám mây, khu vực hoặc chính sách nâng cấp: hãy kiểm tra các thông tin đó trong cổng thông tin, đồng thời kiểm tra) ngày ngừng hỗ trợ [của mô hình.](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Nó gửi một lời nhắc ngắn, giả định ("Hãy giải thích perceptron là gì trong một câu.") cùng với `responses.create`và in câu trả lời, tên mà dịch vụ báo cáo trong `Model:` dòng (trong lần chạy trực tiếp của chúng tôi, đó là tên triển khai; hãy đọc báo cáo triển khai ở phía trên để biết mô hình thực sự), độ trễ và số lượng token. Độ trễ bao gồm cả lần đăng nhập đầu tiên của bạn.

Chi phí: 2 yêu cầu, 1 lệnh gọi mô hình. Nếu thao tác tra cứu bị từ chối, tập lệnh cho biết danh tính mô hình là **CHƯA XÁC MINH** và gửi lời nhắc đến triển khai bạn đã chỉ định. Tập lệnh không bao giờ thử một triển khai khác.

### Bước 5: Tìm hiểu về kết nối mô hình (tùy chọn)

Mở [`02_model_connections.md`](02_model_connections.md). Phần A là hướng dẫn dành cho giảng viên thiết lập kết nối. Phần B là bài tập chỉ đọc dành cho học viên: bạn sao chép một tập lệnh ngắn vào `list_models.py` rồi chạy để liệt kê các triển khai và kết nối của dự án (chỉ có tên, mô hình và loại, không có địa chỉ hay khóa).

```text
python list_models.py
```

Chi phí: 2 yêu cầu, không có lệnh gọi mô hình.

### Bước 6: Tạo, gọi và xóa tác tử lời nhắc

```text
python 03_prompt_agent.py
```

Tập lệnh tạo một tác tử lời nhắc với tên dùng một lần, duy nhất (`ai4beg-disposable-` theo sau là 12 ký tự ngẫu nhiên), đọc lại phiên bản đã lưu để cho biết mô hình (hoặc kết nối) mà tác tử dùng, đặt một câu hỏi gán nhãn và một câu hỏi dùng công cụ, rồi xóa tác tử trong một khối `finally` để việc dọn dẹp vẫn chạy ngay cả khi có lỗi. Chi phí: 6 yêu cầu, 3 lệnh gọi mô hình. Trong lần chạy trực tiếp của chúng tôi, việc tạo tác tử mất khoảng 11 giây, vì vậy đừng dừng tập lệnh khi đang chờ.

### Bước 7: So sánh hai tuyến Agent Framework

Trước tiên hãy thử chạy quy mô nhỏ, sau đó chạy đầy đủ:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` chỉ hỏi N câu đầu tiên trong số 20 câu hỏi. Cả hai tuyến đều nhận cùng câu hỏi, cùng hướng dẫn và cùng bộ chấm điểm, nên mọi khác biệt là do bên nào sở hữu tác tử (xem [Ai sở hữu nội dung nào?](#who-owns-what)). Tuyến 2 tạo một tác tử dùng một lần, được ghim theo tên và phiên bản, rồi xóa tác tử khi kết thúc. Nếu mô hình hoặc kết nối bạn chỉ định không khả dụng, hoặc xảy ra lỗi khác, tập lệnh sẽ dừng và hiển thị thông báo rõ ràng. Tập lệnh không chuyển sang mô hình khác.

Tập lệnh cũng kiểm tra đường dẫn công cụ. Công cụ `lookup_lesson`, chỉ chấp nhận chuỗi dài từ 1 đến 60 ký tự; các đối số không phù hợp sẽ không bao giờ được truyền cho hàm.

### Bước 8: Chạy cùng câu hỏi khi có và không có kỹ năng tác tử (tùy chọn)

```text
python 05_agent_skill.py --limit 5
```

Một **kỹ năng tác tử** là một thư mục có tệp mang tên `SKILL.md`: một mô tả ngắn ở đầu và hướng dẫn ở bên dưới. Định dạng này là một đặc tả mở (đặc tả Agent Skills, được liên kết từ trang Agent Framework trong mục [Tài liệu tham khảo](#references)), và Microsoft Agent Framework đọc các thư mục như vậy từ ổ đĩa của bạn. Kỹ năng trong thư mục này là [`skills/support-triage/`](skills/support-triage/SKILL.md): văn bản thuần có lời khuyên phân xử khi đồng hạng cho năm nhãn. Tập lệnh in từng bước:

1. **Khám phá..** Mã của bạn đọc thư mục. Mô hình chỉ được cung cấp tên và mô tả của kỹ năng.
2. **Tải..** Khi câu hỏi phù hợp, mô hình yêu cầu kỹ năng theo tên (bằng `load_skill` công cụ). Mã của bạn trả về văn bản của `SKILL.md`. Mã của bạn chạy công cụ, không phải dịch vụ.
3. **Đọc thêm.** Mô hình có thể yêu cầu một tệp bổ sung trong thư mục (bằng `read_skill_resource` công cụ).

Lần chạy A chỉ dùng tiêu chí chấm điểm của khóa học. Lần chạy B dùng cùng tiêu chí, cùng câu hỏi và cùng bộ chấm điểm, đồng thời có thêm kỹ năng. Tập lệnh in cả hai điểm số cùng mẫu số, số câu hỏi khiến mô hình tải kỹ năng, cũng như số yêu cầu và token bổ sung mà kỹ năng tiêu tốn. Mô hình có thể không bao giờ tải kỹ năng; nếu vậy, tập lệnh sẽ thông báo. **Một lần chạy với 5 hoặc 20 câu hỏi không thể chứng minh kỹ năng có ích**, và kỹ năng làm tăng số token cùng số yêu cầu.

**Không có gì được lưu trong dự án của bạn.** Tuyến 1 do ứng dụng quản lý, vì vậy skill nằm trong tiến trình Python của bạn và tập lệnh không tạo agent, skill hay đối tượng nào khác trong dự án. Không có gì cần xóa. Phần bổ sung này không sử dụng tính năng skill phía dịch vụ của Foundry, được Microsoft Learn mô tả là bản xem trước; hỗ trợ skill được dùng ở đây nằm trong gói ổn định `agent-framework-core` mà bạn đã cài đặt, vì vậy `requirements.txt` không có thay đổi nào.

Tập lệnh chạy phần đánh giá ngoại tuyến bên dưới trên thư mục trước khi gửi bất kỳ yêu cầu nào và dừng lại nếu skill không vượt qua đánh giá.

#### Đánh giá Skill trước khi sử dụng

Skill là văn bản mà mô hình sẽ làm theo, vì vậy hãy xem nó như mã bạn tải xuống. Chỉ sử dụng skill từ những nguồn bạn tin cậy và đọc mọi tệp. Tài liệu Agent Framework cũng đưa ra lời khuyên tương tự. Danh sách kiểm tra được `skill_review.py` áp dụng tự động:

* Tên thư mục trùng với `name` trong `SKILL.md` (chữ thường, chữ số và dấu gạch nối đơn, tối đa 64 ký tự), và `description` có mặt, tối đa 1024 ký tự.
* Chỉ có các trường trong đặc tả Agent Skills. `allowed-tools`, vốn phê duyệt trước các công cụ, sẽ bị từ chối.
* Chỉ có các tệp `.md` và `.txt` , tối đa 10 tệp, mỗi tệp 8.000 byte và tổng cộng 20.000 byte. Không có tập lệnh, tệp ẩn, liên kết hay byte bất thường.
* Không có địa chỉ web và khối mã. Skill chỉ có văn bản thì không có cả hai.
* Không có cách diễn đạt nào cố giành quyền kiểm soát từ ứng dụng, chẳng hạn như "bỏ qua các chỉ dẫn trước đó" hoặc "tiết lộ chỉ dẫn của bạn".
* Mọi tệp được `SKILL.md` đề cập đều tồn tại.

Sau đó **bạn** đọc văn bản: nội dung chỉ nói về những gì phần mô tả nêu không? Có yêu cầu mô hình làm, che giấu hoặc gửi bất cứ thứ gì không? Tập lệnh không thể đánh giá điều đó. Tập lệnh tắt lời nhắc xác nhận cho hai công cụ skill chỉ đọc; việc này chỉ phù hợp với thư mục đã vượt qua đánh giá này. Skill có tập lệnh cần bật lời nhắc, và phần bổ sung này không cung cấp skill nào như vậy.

### Bước 9: Dọn dẹp

* Tập lệnh 03 và 04 xóa agent mà chúng tạo. Tập lệnh 05 không tạo gì trong dự án của bạn. Dù vậy, hãy mở danh sách agent của dự án trong cổng Foundry, tìm các tên bắt đầu bằng `ai4beg-disposable-`, rồi xóa những agent còn lại. Nếu không tìm thấy danh sách, hãy hỏi giảng viên.
* Microsoft Learn cho biết dữ liệu phản hồi được lưu giữ theo mặc định trong 30 ngày, và các tập lệnh không xóa dữ liệu đó. Bạn có thể [xóa phản hồi đã lưu bằng ID của nó](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Nếu bạn chỉ tạo một nhóm tài nguyên cho bài học này, hãy nhờ chủ sở hữu xóa nhóm đó; thao tác này sẽ xóa mọi thứ bên trong. Chỉ làm việc này khi không còn thứ gì khác ở đó, vì xóa nhóm tài nguyên cũng sẽ xóa các triển khai trong nhóm.
* Đóng cửa sổ terminal để xóa các biến môi trường khỏi cửa sổ đó.

## Cách đọc kết quả

Mỗi tập lệnh 01, 03, 04 và 05 đều in một dòng **Đã xác thực trực tiếp** trước tiên (dòng này cho biết những gì đã và chưa được chạy trực tiếp). Sau đó:

* **Báo cáo triển khai** (của tập lệnh 01 và phần đầu của tập lệnh 04) hiển thị nhà phát hành, mô hình, phiên bản, loại triển khai và các khả năng. Nếu dòng này ghi **CHƯA XÁC MINH**, thì danh tính mô hình chưa được xác nhận: hãy kiểm tra triển khai trong cổng thông tin và ghi lại những gì bạn tìm thấy.
* **`Score: N of M correct; ...`** luôn hiển thị mẫu số. Tiếp theo là **bảng nhầm lẫn** . Mỗi hàng là nhãn mong đợi, còn mỗi cột là nội dung mô hình trả lời, vì vậy một con số nằm ngoài đường chéo là một lỗi.
* **`Review one error by hand`** cho biết câu trả lời sai đầu tiên để bạn có thể đọc (xem [Bài tập đánh giá](#evaluation-exercise)).
* **`Usage`:** trong tập lệnh 03, *cuộc gọi* đếm số yêu cầu gửi đến mô hình. Trong tập lệnh 04, *câu hỏi* đếm số lần chạy agent, bao gồm cả câu hỏi dùng công cụ, nên nhiều hơn số câu hỏi được gắn nhãn một câu. Số token bao gồm mọi yêu cầu, kể cả yêu cầu bổ sung sau khi gọi công cụ.
* **`Tool check`** hiển thị các đối số mô hình đã gửi, kết quả và dòng cuối cho biết `The answer contains the lesson path the tool returned: yes` hoặc `no`. Một `no` có thể có nghĩa là mô hình chưa từng gọi công cụ, hoặc đã bỏ qua kết quả.
* **`Side by side`** (tập lệnh 04) đặt hai tuyến cạnh nhau: điểm số, các câu trả lời không phải nhãn, độ trễ trung bình, số token và dòng công cụ.
* Trong Tuyến 2, Agent Framework ghi một thông báo rằng các khai báo công cụ không được gửi kèm yêu cầu agent. Điều này là bình thường: phiên bản đã lưu vốn khai báo công cụ, còn mã của bạn chỉ chạy lệnh gọi đó.
* **Tập lệnh 05** in điểm số kèm mẫu số, mức sử dụng và `Model calls counted from the responses`, được đọc từ các phản hồi chứ không phải ước tính. Lần chạy B bổ sung `The model loaded the skill for N of M questions` và các lệnh gọi công cụ skill, chẳng hạn như `load_skill(support-triage)`. Nếu dòng này ghi `The model never called a skill tool`, skill không có tác dụng trong lần chạy đó. Bảng đặt cạnh nhau cho thấy skill tốn bao nhiêu lệnh gọi mô hình và token.

## Bài tập đánh giá

Tập lệnh 04 cũng là một bài đánh giá nhỏ. Bạn đo mức độ chính xác khi mỗi tuyến gán nhãn câu hỏi, đồng thời thực hành báo cáo kết quả trung thực. Các câu hỏi là bộ cố định gồm 20 câu giả định trong [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), bốn câu cho mỗi nhãn: `setup`, `notebook`, `concept`, `ethics` và `other`. Đây là cùng tệp với phần bổ sung Foundry Local, vì vậy sau này bạn có thể so sánh hai phần.

1. **Dự đoán trước.** Trước khi chạy tập lệnh 04, hãy ghi lại số câu trong 20 câu mà bạn dự đoán mỗi tuyến sẽ trả lời đúng, và nhãn nào bạn nghĩ sẽ thường bị nhầm nhất.
2. **Chạy tập lệnh.** Chạy `python 04_agent_framework.py --limit 5`, rồi chạy toàn bộ.
3. **Đọc quy tắc chấm điểm.** Điểm số được tính bằng Python thuần, không có mô hình nào tham gia. Lấy câu trả lời của mô hình, chuyển thành chữ thường, chỉ giữ lại từ đầu tiên (chỉ gồm chữ cái), rồi so sánh với **nhãn chuẩn**, , tức câu trả lời mà chúng ta đã xác định là đúng trước khi bất kỳ mô hình nào nhìn thấy câu hỏi. Nếu từ đó không phải một trong năm nhãn, hoặc câu trả lời để trống, thì được tính là `invalid`. Nếu đó là nhãn khác, thì đó là câu trả lời sai.
4. **Ghi mẫu số.** Báo cáo theo dạng "N trên 20", không bao giờ chỉ ghi phần trăm. Nếu bạn dùng `--limit`, N sẽ nhỏ hơn.
5. **Đọc bảng nhầm lẫn.** Tìm con số lớn nhất nằm ngoài đường chéo.
6. **Tự xem xét một lỗi.** Tập lệnh 04 in câu trả lời sai đầu tiên của mỗi tuyến, nếu có. Hãy quyết định đó là *lỗi của mô hình*, một *nhãn có thể tranh luận* (mà một người cũng có thể chọn nhãn của mô hình), hay là *vấn đề của bộ chấm điểm*. Ví dụ, câu trả lời "Tôi nghĩ đây là câu hỏi về thiết lập" được chấm là `invalid` vì từ đầu tiên là "tôi". Mô hình có thể đúng, nhưng bộ chấm điểm rất nghiêm ngặt.
7. **Xem độ trễ và mức sử dụng.** So sánh độ trễ trung bình và số token của hai tuyến. Lần gọi đầu tiên bao gồm cả quá trình đăng nhập, còn câu hỏi dùng công cụ tốn thêm một yêu cầu, vì vậy hãy cân nhắc kỹ các con số này. Công cụ cũng có thể khiến mô hình chệch khỏi nhiệm vụ gán nhãn: trong lần chạy trực tiếp của chúng tôi, một câu trả lời của Tuyến 2 bị chấm là `invalid` vì mô hình đã gọi `lookup_lesson` khi đang làm câu hỏi gán nhãn và trả lời bằng một đường dẫn bài học thay vì một nhãn.
8. **Ghi lại.** Ghi lại điểm số kèm mẫu số, mô hình và phiên bản trong báo cáo triển khai, loại triển khai, ngày tháng và mọi thay đổi bạn đã thực hiện đối với chỉ dẫn. Đừng ghi điểm số mà lần chạy của chính bạn không in ra. README này cố ý không có điểm số nào.

Hãy nhớ hai giới hạn. Chênh lệch một hoặc hai câu trả lời giữa các tuyến không cho biết tuyến nào tốt hơn: 20 câu hỏi là quá ít, và mô hình có thể trả lời khác nhau mỗi lần. Các tập lệnh cũng không bật tính năng theo dõi hoặc đánh giá phía dịch vụ. Foundry cung cấp cả hai tính năng. Nếu giảng viên muốn bạn thử chúng, hãy dùng dữ liệu giả định hoặc dữ liệu đã được đồng ý sử dụng, xóa thông tin cá nhân trước và giữ quy mô lần chạy nhỏ. Đừng dùng mô hình làm người chấm điểm ở đây, vì chúng ta muốn có điểm số mà bạn có thể tự kiểm tra.

Bài tập tùy chọn:

* Chạy toàn bộ tập lệnh hai lần mà không thay đổi gì. Điểm số có thay đổi không? Điều đó cho bạn biết gì về một lần chạy đơn lẻ?
* Trước khi chạy, hãy ước tính số token và chi phí dựa trên bảng [Chi phí](#cost) và bảng giá của bạn. Một ngày sau, hãy so sánh ước tính với Azure Cost Management.
* Thêm một từ khóa vào bài học trong `LESSONS` trong `foundry_common.py`, để `lookup_lesson` tìm được một chủ đề bạn quan tâm. Sau đó chạy các bài kiểm tra ngoại tuyến.

## Sử dụng có trách nhiệm

* **Văn bản của bạn rời khỏi máy tính.** Lời nhắc được gửi đến một dịch vụ đám mây. Chỉ gửi văn bản giả định hoặc đã được đồng ý sử dụng, tuyệt đối không gửi bí mật hay dữ liệu cá nhân. 20 câu hỏi ở đây đều là giả định.
* **Điểm số trên 20 câu hỏi không phải là điểm chuẩn.** Hãy báo cáo kèm mẫu số, phiên bản mô hình, loại triển khai, ngày tháng và mọi thay đổi bạn đã thực hiện đối với chỉ dẫn.
* **Kiểm tra văn bản của mô hình, kể cả sau khi gọi công cụ.** Công cụ trả về một đường dẫn bài học từ bảng cố định, nhưng câu xung quanh đường dẫn đó vẫn là nội dung của mô hình.
* **Skill là văn bản mà mô hình làm theo.** Chỉ dùng skill mà bạn tin cậy, đọc mọi tệp trước khi sử dụng, và giữ tập lệnh cùng lời nhắc phê duyệt ở trạng thái tắt trừ khi bạn đã xem xét những gì chúng chạy (xem [Đánh giá Skill trước khi sử dụng](#review-a-skill-before-you-use-it)). Skill không đảm bảo câu trả lời chính xác: nó cũng có thể làm tăng số token, chi phí và lỗi mới.
* **Công cụ cần có biện pháp bảo vệ.** `lookup_lesson` chỉ nhận một chuỗi ngắn, đọc bảng cố định trong bộ nhớ và không bao giờ truy cập tệp hay mạng. Đối số không hợp lệ sẽ không chạy. Chỉ cấp công cụ cho mô hình khi bạn sẵn sàng chạy bất kỳ đối số nào mà nó gửi.
* **Không để bí mật trong tệp.** Các tập lệnh sử dụng Microsoft Entra ID, không dùng khóa. Hãy để khóa, token và các tệp `.env` ở ngoài git. Điểm cuối dự án không phải là bí mật, nhưng đừng đăng nó trong các vấn đề công khai.
* **Chi phí và hạn mức dùng chung.** Mọi người có thể gọi một triển khai đều dùng chung hạn mức và hóa đơn của triển khai đó. Hãy báo cho giảng viên trước khi chạy tập lệnh 04 trong lớp và xóa những gì bạn tạo.
* **Đặc quyền tối thiểu.** Sử dụng Foundry User và tuyệt đối không chia sẻ tài khoản Owner.
* **Mô hình sẽ ngừng hoạt động.** Một triển khai đang hoạt động hôm nay có thể ngừng hoạt động vào ngày đã công bố. Hãy kiểm tra [lịch ngừng hoạt động](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) trước khi xây dựng dựa trên một mô hình.

Để tìm hiểu thêm về cách xây dựng AI có trách nhiệm, hãy xem bài học [Đạo đức AI](../../7-Ethics/README.md).

## Khắc phục sự cố

Khi dịch vụ trả lời bằng lỗi, các tập lệnh cố ý chỉ in phần giải thích ngắn. Chúng không bao giờ in điểm cuối, nội dung yêu cầu hay văn bản lỗi thô của bạn, và phần giải thích kết thúc bằng câu "Không thử mô hình, kết nối hay điểm cuối nào khác."

| Thông báo bạn thấy | Ý nghĩa | Cách xử lý |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (hoặc tương tự đối với `FOUNDRY_MODEL_DEPLOYMENT`) | thiếu một thiết lập trong terminal này | thực hiện [Bước 3](#step-3-set-two-environment-variables) trong cùng cửa sổ |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | môi trường ảo chưa được kích hoạt hoặc quá trình cài đặt chưa hoàn tất | thực hiện lại [Bước 1](#step-1-create-a-virtual-environment-and-install-the-packages) và kích hoạt môi trường trong cửa sổ này |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | phiên bản Python của bạn nằm ngoài phạm vi được hỗ trợ | tạo môi trường ảo bằng Python 3.11 đến 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 hoặc 403, hoặc không tìm thấy thông tin đăng nhập | chạy `az login`, nhờ chủ sở hữu kiểm tra vai trò của bạn, và kiểm tra xem có biến `AZURE_` nào còn sót lại không (Bước 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | điểm cuối hoặc tên triển khai không đúng | sao chép lại cả hai từ cổng thông tin. Tên đó là tên triển khai, không phải tên mô hình |
| `The service rejected the request (HTTP 400). ...` | triển khai có thể bị thiếu, không khả dụng hoặc không dùng được cho lệnh gọi này. Trong lần chạy trực tiếp của chúng tôi, một `<connection-name>/<model-name>` tham chiếu bịa đặt cũng nhận được câu trả lời này | hãy hỏi giảng viên và kiểm tra xem mô hình có hoạt động với Responses API và công cụ hay không |
| `Rate or quota limit (HTTP 429). ...` | đã dùng hết hạn mức của triển khai | đợi một phút rồi chạy lại, dùng `--limit 5`, hoặc yêu cầu thêm hạn mức |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | yêu cầu không nhận được phản hồi | kiểm tra mạng, mọi VPN hoặc proxy đang dùng, và điểm cuối dự án |
| thông báo cho biết *kết nối* thay vì *triển khai* | bạn đặt `FOUNDRY_MODEL_DEPLOYMENT` thành kết nối dự án, nhưng kết nối đó bị thiếu, không khả dụng hoặc không được phép | đọc [`02_model_connections.md`](02_model_connections.md). Tập lệnh dừng lại và không chuyển sang triển khai gốc |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | tra cứu không nhận được câu trả lời có thể sử dụng. HTTP 404 nghĩa là dự án của bạn không có triển khai với tên đó. HTTP 401 hoặc 403 nghĩa là tài khoản của bạn có thể không được phép đọc các triển khai | quy trình vẫn tiếp tục. Với lỗi 404, hãy kiểm tra tên. Với lỗi 401 hoặc 403, hãy hỏi giảng viên. Dù thế nào, hãy kiểm tra triển khai trong cổng thông tin và ghi lại những gì bạn tìm thấy |
| `Stopped during <stage>.` | tập lệnh 04 nêu tên bước mà tập lệnh đã dừng, sau đó giải thích nguyên nhân như trên | khắc phục nguyên nhân, rồi chạy lại |
| `The skill folder failed the offline review, so no request was sent (N problems)` | tập lệnh 05 phát hiện sự cố trong `skills/support-triage/`, chẳng hạn như tên đã thay đổi, liên kết hoặc tập lệnh. Không có gì được gửi đến dịch vụ | đọc từng sự cố được in ra, sửa tệp hoặc khôi phục tệp bằng `git checkout -- skills`. Đừng tắt các bước kiểm tra |
| `The model never called a skill tool, so the skill had no effect on this run.` | mô hình chỉ trả lời dựa trên rubric, điều này được phép. Kỹ năng được cung cấp nhưng không bắt buộc | không có gì bị hỏng. Hãy xem điểm số như kết quả chạy không dùng kỹ năng. Thử lại hoặc đọc câu hỏi để xem câu hỏi có phù hợp với mô tả kỹ năng hay không |
| `WARNING: could not delete the disposable agent '<name>' ...` | quá trình dọn dẹp không thành công, vì vậy tác nhân có thể vẫn còn tồn tại | xóa tác nhân đó trong cổng thông tin Foundry. Các tác nhân từ phần bổ sung này có tên bắt đầu bằng `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (tập lệnh 04) hoặc `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (tập lệnh 03) | mô hình đã trả lời mà không dùng công cụ | đôi khi mô hình làm vậy. Hãy chạy lại và báo cáo đúng kết quả. Mô hình không bao giờ gọi công cụ không phù hợp với bài thực hành này |
| `N answers did not end normally: ...` | dịch vụ đã dừng một số câu trả lời giữa chừng, vì vậy điểm số có thể thấp hơn thực tế | đọc lý do được in ra và thử lại |
| Agent Framework ghi nhật ký thông báo về các khai báo công cụ (Lộ trình 2) | đúng như dự kiến, xem [Cách đọc kết quả](#how-to-read-the-output) | không cần làm gì |
| PowerShell từ chối chạy `Activate.ps1` | việc thực thi tập lệnh bị hạn chế trên máy tính của bạn | chạy Python trực tiếp từ môi trường: `.venv\Scripts\python.exe 01_first_response.py` |
| lần khởi động đầu tiên chậm | các gói có dung lượng lớn | hãy chờ. Trong một số lần chạy ngoại tuyến của chúng tôi, mỗi lần khởi động mất từ 30 đến 60 giây trên máy tính Windows đang bận. Trong lần chạy trực tiếp, tập lệnh 01 mất tổng cộng khoảng 10 giây |

## Những gì chúng tôi đã kiểm thử và chưa kiểm thử

| Nội dung | Trạng thái | Chi tiết |
|---|---|---|
| Các kiểm thử ngoại tuyến trong `tests/` | **Đã thực thi** | tất cả đều đạt trên Windows với Python 3.11, 3.12, 3.13 và 3.14: trên phiên bản 3.13.14 trong môi trường phòng thí nghiệm của chúng tôi, còn các phiên bản khác trong môi trường ảo mới được tạo từ `requirements.txt`. Chúng kiểm tra cấu trúc yêu cầu, bộ chấm điểm, các rào chắn bảo vệ công cụ, quá trình dọn dẹp và README này bằng một dịch vụ giả lập. Một kiểm thử, so sánh tập dữ liệu với phần bổ sung Foundry Local, sẽ bị bỏ qua nếu thiếu thư mục đó |
| Tập lệnh 01, phản hồi đầu tiên | **Đã thực thi đầy đủ** | một lần chạy trực tiếp trên dự án Foundry có triển khai GlobalStandard gpt-5.4-mini, ngày 2026-12-11, bằng triển khai gốc: 2 yêu cầu, 1 lần gọi mô hình, khoảng 10 giây, trạng thái phản hồi `completed`. Báo cáo triển khai khớp với triển khai đó và `Model:` dòng này in tên triển khai |
| Danh sách trong phần 2 của `02_model_connections.md` | **Đã thực thi đầy đủ** | 2 yêu cầu chỉ đọc. Danh sách triển khai hiển thị triển khai của chúng tôi cùng với mô hình, phiên bản và loại; danh sách kết nối thì trống. Tài khoản có các vai trò rộng hơn Foundry User, vì vậy điều này không cho biết chỉ riêng Foundry User có thể đọc được những gì |
| Tập lệnh 03, tác nhân lời nhắc | **Đã thực thi đầy đủ** | 6 yêu cầu, 3 lần gọi mô hình, khoảng 24 giây (việc tạo tác nhân mất khoảng 11 giây). Phiên bản được lưu đã dùng triển khai đó, lượt gọi công cụ khứ hồi hoạt động, tác nhân đã bị xóa và lần tra cứu sau đó không tìm thấy tác nhân nào của chúng tôi còn sót lại |
| Tập lệnh 04 với `--limit 5` | **Đã thực thi (kiểm tra nhanh)** | 18 yêu cầu, 14 lần gọi mô hình, khoảng 36 giây. Cả hai lộ trình đều trả lời đúng 4 trên 5 câu |
| Tập lệnh 04, cả 20 câu hỏi | **Đã thực thi đầy đủ** | 49 yêu cầu, 45 lần gọi mô hình (bảng chi phí đưa ra mức tối thiểu), khoảng 78 giây, khoảng 12.400 token. Lộ trình 1 trả lời đúng 18 trên 20 câu và Lộ trình 2 đúng 17 trên 20 câu, với một câu trả lời `invalid` đáp án (xem [Bài tập đánh giá](#evaluation-exercise)). Đây chỉ là một lần chạy: điểm số không cho biết lộ trình nào tốt hơn |
| Tập lệnh 05 với `--limit 5` | **Đã thực thi (kiểm tra nhanh)** | một lần chạy trực tiếp trên Python 3.13.14 với loại triển khai tương tự, ngày 2026-12-12, khoảng 32 giây: 13 lần gọi mô hình (5 ở lượt chạy A, 8 ở lượt chạy B) cộng thêm lần tra cứu triển khai; sau đó không còn gì trong danh sách tác nhân của dự án. Mô hình đã tải kỹ năng cho 3 trong số 5 câu hỏi. Cả hai lượt chạy đều trả lời đúng 4 trên 5 câu và mắc cùng một lỗi, vì vậy lượt chạy này không cho biết kỹ năng có giúp ích hay không. Lượt chạy B dùng 6.706 token đầu vào so với 624 ở lượt chạy A. Tập lệnh 05 với cả 20 câu hỏi đã **không được chạy** |
| Tên triển khai sai hoặc tham chiếu kết nối tự bịa | **Đã thực thi** | tên triển khai không tồn tại trả về HTTP 404 và một `<connection-name>/<model-name>` tham chiếu tự bịa trả về HTTP 400 (không tìm thấy kết nối). Các tập lệnh 01, 03 và 04 dừng lại với các thông báo trong [Khắc phục sự cố](#troubleshooting). Tập lệnh 03 vẫn xóa tác nhân của nó, còn tập lệnh 04 không thử Lộ trình 2 hay mô hình khác |
| Một kết nối dự án thực và phần A của `02_model_connections.md` | **Chưa chạy** | dự án của chúng tôi không có kết nối, vì vậy chỉ thử tham chiếu tự bịa |
| Chỉ có Foundry User làm vai trò | **Chưa xác minh** | tài khoản chúng tôi dùng cho lần chạy trực tiếp cũng có các vai trò rộng hơn. Khuyến nghị trong Microsoft Learn là bằng chứng duy nhất cho thấy Foundry User là đủ |
| Đối số công cụ sai định dạng, chạy trực tiếp | **Chưa chạy** | chúng tôi không thể khiến mô hình thực gửi các đối số đó. Các kiểm thử ngoại tuyến xác nhận rằng chúng không bao giờ chạy công cụ |
| HTTP 429 (hạn ngạch) | **Chưa chạy** | cần có một triển khai với hạn ngạch thấp |
| Mọi mô hình hoặc loại triển khai khác | **Chưa chạy** | lần chạy trực tiếp chỉ dùng một triển khai |
| Kiểm tra vòng đời của mô hình trong lần chạy trực tiếp của chúng tôi | **Bị từ chối** | vào ngày 2026-12-11, bước kiểm tra vòng đời của khóa học (`etc/model-preflight`) đã từ chối triển khai này làm mẫu dài hạn. Microsoft Learn cung cấp ngày ngừng hoạt động của mô hình (2027-09-21) nhưng không có ngày ngừng hỗ trợ; chính sách của Microsoft quy định giai đoạn ngừng hỗ trợ, sau đó chỉ khách hàng hiện tại mới có thể sử dụng mô hình, bắt đầu 12 tháng sau khi ra mắt, vào khoảng ngày 2027-03-17. Mốc này nằm trong khoảng sáu tháng mà khóa học yêu cầu. Chúng tôi cũng chưa đọc chính sách nâng cấp của triển khai. Vì vậy, phần bổ sung không nêu tên mô hình để bạn triển khai: hãy chạy bước kiểm tra trên mô hình bạn chọn |
| Mọi nội dung khác mô tả hành vi khi chạy trực tiếp | **Chưa chạy** | được lấy từ Microsoft Learn và mã nguồn của gói đã cài đặt |
| Các tập lệnh chạy trên dự án thực bằng Python 3.11, 3.12 và 3.14 | **Chưa chạy** | chúng tôi đã chạy các kiểm thử ngoại tuyến trên những phiên bản đó, nhưng chưa chạy các tập lệnh. Lần chạy trực tiếp của chúng tôi dùng Python 3.13.14 trên Windows |
| macOS và Linux | **Chưa chạy** | các lệnh bash được chuyển thể từ lệnh PowerShell và chưa được chạy thử |
| Các bước trên cổng thông tin và tên vai trò | **Chưa chạy** | được lấy từ Microsoft Learn theo cách chúng tôi diễn giải. Chúng tôi chưa thao tác trên cổng thông tin và tên menu có thể thay đổi |
| Các bản phát hành gói mới hơn | **Chưa chạy** | có các bản phát hành mới hơn những bản được ghim trong `requirements.txt`. Chỉ nâng cấp sau khi chạy lại các kiểm thử ngoại tuyến |

## Chạy các kiểm thử ngoại tuyến

Các kiểm thử trong `tests/` không cần tài khoản, đăng nhập hay mạng. Chúng dùng thông tin xác thực giả và dịch vụ giả trong cùng một tiến trình, đồng thời kiểm tra mọi yêu cầu mà các tập lệnh tạo ra: đường dẫn endpoint, các trường trong phần nội dung, việc tuyến Responses của dự án không mang theo `api-version`, lược đồ công cụ và phiên bản tác nhân được ghim. Chúng cũng kiểm tra bộ chấm điểm, các rào chắn bảo vệ công cụ và quá trình dọn dẹp, đồng thời xác nhận README này và `02_model_connections.md` khớp với mã: các thông báo được trích dẫn, bảng chi phí, các phiên bản được ghim và tập lệnh liệt kê trong phần 2.

```text
python -m unittest discover -s tests
```

Chạy lệnh này từ thư mục hiện tại khi môi trường ảo đang hoạt động. Trong các lần chạy của chúng tôi, lệnh mất khoảng 8 giây trên máy tính ít tải và vài phút trên máy rất bận, chủ yếu vì Python tải các gói lớn. Bạn sẽ thấy `OK` ở cuối. Một kiểm thử so sánh tập dữ liệu với bản sao trong phần bổ sung Foundry Local sẽ bị bỏ qua nếu thiếu thư mục đó.

Các kiểm thử đạt cho thấy *mã* tạo ra các yêu cầu như mong đợi. Điều đó **không** cho thấy dịch vụ Foundry thực chấp nhận chúng: lần chạy trực tiếp trong bảng phía trên là bước kiểm tra riêng và chỉ bao gồm những gì bảng nêu.

## Các tệp trong thư mục này

| Tệp | Nội dung |
|---|---|
| `README.md` | bài học này |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | tra cứu một triển khai, sau đó gửi một lời nhắc qua Responses API |
| [`02_model_connections.md`](02_model_connections.md) | hướng dẫn giảng viên và bài tập chỉ đọc dành cho người học về triển khai gốc và kết nối dự án |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | tạo, gọi và xóa một tác nhân lời nhắc dùng một lần |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | chạy cùng một bộ câu hỏi qua hai lộ trình Agent Framework và so sánh chúng |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | tùy chọn: chạy cùng bộ câu hỏi với và không có kỹ năng tác nhân chỉ dùng văn bản |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | các bước kiểm tra ngoại tuyến cho thư mục kỹ năng (chỉ dùng thư viện chuẩn, không cần mạng). Tập lệnh 05 chạy bước này trước khi gửi bất kỳ yêu cầu nào |
| [`skills/`](skills/support-triage/SKILL.md) | kỹ năng mà tập lệnh 05 sử dụng: `support-triage/SKILL.md` và `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | các hàm trợ giúp dùng chung cho các tập lệnh: hướng dẫn, bộ chấm điểm, công cụ và thông báo lỗi. Tệp này không gọi mạng |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 câu hỏi tự tạo với nhãn đáp án chuẩn, cùng một tệp với phần bổ sung Foundry Local |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | các phiên bản gói chính xác mà chúng tôi đã kiểm thử |
| `tests/` | các kiểm thử ngoại tuyến |

## Tài liệu tham khảo

* [Thiết lập tài nguyên Microsoft Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Kiểm soát quyền truy cập dựa trên vai trò cho Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Tổng quan về Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Hướng dẫn bắt đầu nhanh Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Hướng dẫn bắt đầu nhanh về tác nhân lời nhắc](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Các mô hình được kết nối](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry làm nhà cung cấp mô hình](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: kỹ năng tác nhân](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), liên kết đến đặc tả Agent Skills mở
* [Hạn ngạch](https://learn.microsoft.com/azure/foundry/how-to/quota) và [khả năng cung cấp theo khu vực](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Các loại triển khai](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) và [tính phí thông lượng được cấp phát](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Khái niệm về thanh toán](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [ước tính chi phí](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) và [quản lý chi phí](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Lịch ngừng hoạt động của mô hình](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Cài đặt Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Bước tiếp theo

* Đọc [`02_model_connections.md`](02_model_connections.md) nếu bạn đã bỏ qua phần đó.
* Tìm hiểu cách mô hình trên máy tính của bạn so sánh với mô hình này qua [Foundry Local](../X2-FoundryLocal/README.md).
* Hãy đọc bài học [Đạo đức AI](../../7-Ethics/README.md)của khóa học, và duy trì các thói quen từ bài tập Đánh giá: hãy báo cáo mẫu số, tự kiểm tra thủ công một lỗi và tuyệt đối không bịa ra điểm số.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->