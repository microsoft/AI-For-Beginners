# Kết nối mô hình: Triển khai gốc hay kết nối với mô hình khác?

> **Đã xác minh trực tiếp với dự án Foundry có triển khai GlobalStandard gpt-5.4-mini, ngày 2026-12-11**, chỉ dành cho Phần B: tập lệnh liệt kê đã chạy thực tế một lần. **Chưa xác minh trực tiếp:** Phần A (hướng dẫn dành cho giảng viên và các bước trên cổng thông tin), kết nối dự án thực tế và Foundry User là vai trò duy nhất. Xem [README.md](README.md) để biết toàn bộ nội dung bổ sung và phần cuối hướng dẫn này để biết những gì vẫn chưa được xác minh.

Chào mừng! Mọi bài thực hành trong thư mục này đều gửi văn bản đến một **mô hình** chạy trên đám mây. Mã của bạn không bao giờ ghi "hãy dùng tệp mô hình này". Mã gọi tên một thứ hiện có trong dự án Foundry của bạn, còn dự án sẽ xử lý phần còn lại. Hướng dẫn này giải thích hai loại tên bạn có thể dùng và giúp bạn quyết định loại nào an toàn cho một lớp học.

Hướng dẫn gồm hai phần:

* **Phần A** dành cho *giảng viên*: người chuẩn bị dự án Foundry và quyết định những mô hình mà lớp học được phép sử dụng.
* **Phần B** dành cho *người học*: một bài thực hành ngắn, **chỉ đọc** Bài này liệt kê những gì có trong dự án của bạn để bạn phân biệt hai loại tên. Bài không thay đổi gì.

Bạn có thể đọc Phần B mà không cần thực hiện Phần A, và không cần chạy tập lệnh nào để tiếp thu nội dung trên trang này.

## Hai cách đưa mô hình vào mã của bạn

Một số thuật ngữ được dùng trong hướng dẫn này:

| Thuật ngữ | Ý nghĩa trong hướng dẫn này |
|---|---|
| **triển khai** | một bản sao của mô hình được đặt tên và sẵn sàng sử dụng bên trong tài nguyên Foundry của dự án bạn. Mã của bạn dùng *tên*, do ai đó chọn, chứ không phải tên riêng của mô hình |
| **kết nối** | một liên kết được lưu trong dự án của bạn đến một thứ bên ngoài, chẳng hạn mô hình đã được triển khai trong một tài nguyên Foundry khác, trong tài nguyên Azure OpenAI hoặc phía sau cổng kết nối. Dự án lưu địa chỉ và thông tin đăng nhập, nên mã của bạn không |
| **phạm vi** | những ai có thể dùng kết nối: chỉ một (*phạm vi dự án*), hoặc mọi dự án trong cùng một tài nguyên (*phạm vi tài nguyên*) |
| **dịch vụ phụ trợ** | dịch vụ thực sự chạy mô hình phía sau một tên gọi |
| **cổng kết nối** | dịch vụ đứng trước một hoặc nhiều dịch vụ phụ trợ và cung cấp cho chúng một địa chỉ duy nhất. Azure API Management là một ví dụ |
| **bí danh** | tên mà cổng kết nối gán cho mô hình mà nó định tuyến yêu cầu đến. Phía sau bí danh, cổng kết nối quyết định dịch vụ phụ trợ nào sẽ trả lời |
| **danh tính được quản lý** | danh tính Azure cấp cho dự án của bạn để dự án có thể gọi các dịch vụ Azure khác mà không cần mật khẩu hoặc khóa |
| **chỉ đọc** | đọc thông tin và không thay đổi gì |

Nội dung bổ sung này trình bày song song hai cách:

| | Triển khai gốc | Kết nối dự án |
|---|---|---|
| Là gì | mô hình được triển khai trong tài nguyên Foundry của dự án bạn | liên kết đến một mô hình đã được triển khai ở nơi khác |
| Bạn thiết lập trong `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Với cổng kết nối, `<model-name>` là bí danh đã chọn cho kết nối |
| `01_first_response.py` | tra cứu thông tin triển khai (chỉ đọc), in ra mô hình, phiên bản và loại triển khai, rồi đặt một câu hỏi | in ghi chú, bỏ qua bước tra cứu nhưng vẫn đặt câu hỏi. Nếu dịch vụ từ chối, tập lệnh sẽ dừng và hiển thị câu trả lời đó |
| `03_prompt_agent.py` và `04_agent_framework.py` | lưu tên vào tác tử rồi đọc lại: "dùng triển khai mô hình '...'" | lưu tham chiếu rồi đọc lại: "dùng kết nối dự án '...'" (mô hình '...')" |
| Ai kiểm soát toàn bộ vòng đời của mô hình | chủ sở hữu tài nguyên Foundry của bạn | chủ sở hữu đích đến, có thể là một người hoặc nhóm khác |
| Những gì có thể thay đổi mà bạn không cần làm gì | hạn mức và ngày ngừng hoạt động của mô hình | hai yếu tố đó, cùng với khóa được luân chuyển, quyền bị thu hồi, triển khai bị xóa hoặc bí danh hiện trỏ đến một mô hình khác |

Learn gọi cách thứ hai là *mô hình được kết nối* (trước đây gọi là *mô hình được kết nối bởi quản trị viên*). Còn có những loại kết nối khác, chẳng hạn kết nối đến dịch vụ tìm kiếm, nhưng chúng không liên quan đến hướng dẫn này.

## Phần A: Hướng dẫn dành cho giảng viên

Đọc phần này trước khi yêu cầu lớp học sử dụng kết nối. Nếu bạn chỉ muốn dùng cách gốc, hãy chuyển đến Phần B.

### A1. Bắt đầu bằng triển khai gốc

Hãy dùng triển khai gốc, trừ khi có lý do không thể. Kết nối đáng để tốn thêm công sức khi mô hình bạn cần *đã được* triển khai ở nơi khác, chẳng hạn trong tài nguyên Azure OpenAI mà tổ chức của bạn đang vận hành hoặc phía sau cổng kết nối do tổ chức kiểm soát. Triển khai gốc đơn giản hơn và bạn kiểm soát toàn bộ vòng đời của nó.

### A2. Tạo kết nối (Chỉ dành cho giảng viên)

**Tập lệnh của người học tuyệt đối không được tạo hoặc thay đổi kết nối**, và sổ tay trong lớp tuyệt đối không được cấu hình hạ tầng dùng chung. Kết nối thuộc trách nhiệm của những người vận hành dự án và đích đến. Hãy tạo kết nối trong cổng thông tin Foundry (tên mục trong menu có thể thay đổi, vì vậy hãy làm theo trang Learn trong phần Tài liệu tham khảo nếu chúng không khớp):

1. Đăng nhập tại <https://ai.azure.com> và đảm bảo nút chuyển đổi **New Foundry** đang bật.
2. Mở dự án của bạn rồi chọn **Connections**. (**Models > Connections** hiển thị các kết nối mô hình.)
3. Chọn **Add connection**, rồi chọn **Model**.
4. Chọn nguồn. Với lớp học, **Microsoft Foundry**, **Azure OpenAI** và **AI Gateway** là những nguồn được hướng dẫn này đề cập. Nguồn **OpenAI** (địa chỉ tương thích với OpenAI cùng khóa) (địa chỉ tương thích với OpenAI cùng khóa) và nguồn **Serverless Model (bản xem trước)** không phải là các lựa chọn mặc định ở đây.
5. Chọn **phạm vi tối thiểu**. Dùng *phạm vi dự án*, để chỉ dự án của lớp học có thể dùng kết nối. Kết nối có *phạm vi tài nguyên* thì mọi dự án trong tài nguyên đó đều có thể dùng, có thể bao gồm cả các lớp khác.
6. Chỉ chọn **những mô hình hoặc bí danh mà lớp học cần.** Learn yêu cầu "ít nhất một mô hình hoặc bí danh hỗ trợ giao thức và công cụ của tác tử". Trong nội dung bổ sung này, điều đó có nghĩa là giao thức Responses và khả năng gọi (hàm) .
7. Cấp cho danh tính được quản lý của dự án quyền truy cập vào đích đến. Hãy yêu cầu chủ sở hữu đích đến cấp vai trò **ít quyền nhất nhưng chỉ cho phép gọi mô hình**, không bao giờ dùng Owner hoặc Contributor. Trang Learn không nêu tên vai trò cho bước này, nên hướng dẫn này cũng không nêu.

Nếu có thể lựa chọn, hãy ưu tiên Microsoft Entra ID (danh tính được quản lý của dự án) thay vì khóa. Khóa bỏ qua các bước kiểm tra vai trò và tạo thêm một bí mật cần bảo vệ. Nếu kết nối lưu giữ khóa, hãy để nguyên tại đó: đừng sao chép khóa vào tập lệnh, sổ tay, `.env` tệp hoặc kho lưu trữ này.

### A3. Quyết định có chấp nhận kết nối hay không

Kiểm tra từng hàng. Nếu bất kỳ mục kiểm tra nào không đạt, **hãy từ chối kết nối**.

| Mục kiểm tra | Từ chối nếu | Cách xác định |
|---|---|---|
| Phạm vi | phạm vi rộng hơn phạm vi của lớp học (kết nối có phạm vi tài nguyên mà các dự án khác trong tài nguyên đó có thể dùng), hoặc kết nối nằm trong dự án khác với dự án của người học | cổng thông tin hiển thị phạm vi. Mở kết nối từ dự án của người học |
| Đích đến | dự án không thể truy cập đích đến hoặc chủ sở hữu đích đến chưa cấp quyền cho danh tính được quản lý | lời nhắc kiểm thử ở A4 không thành công với thông báo đăng nhập, quyền truy cập hoặc không tìm thấy. Đừng "khắc phục" bằng khóa mà bạn chưa được cấp |
| Giao thức | mô hình hoặc bí danh được chọn không hỗ trợ giao thức **Responses** mà các bài thực hành sử dụng hoặc không hỗ trợ gọi công cụ | Bài kiểm tra riêng của Learn: gửi lời nhắc cơ bản, rồi kiểm thử gọi công cụ (A4). Với cổng kết nối, URL cơ sở kết thúc bằng `/openai/v1`, không có tên triển khai trong đường dẫn và không có `api-version` |
| Dịch vụ phụ trợ | bạn không thể xác định mô hình, phiên bản và khu vực thực tế phía sau nó, hoặc chủ sở hữu không cam kết duy trì mô hình trong ít nhất sáu tháng sau khi kết thúc lớp học | hãy hỏi chủ sở hữu đích đến bằng văn bản. Bí danh hoặc khóa bị luân chuyển có thể làm thay đổi nội dung trả lời mà không cần thay đổi gì trong dự án của bạn |
| Định tuyến | cổng kết nối tự chọn dịch vụ phụ trợ cho bạn (định tuyến không rõ ràng) hoặc chuyển sang mô hình khác khi một mô hình gặp lỗi | hãy yêu cầu cung cấp quy tắc định tuyến. Nếu có thể dùng bất kỳ dịch vụ phụ trợ nào mà bạn không thể xác minh, hãy từ chối kết nối |
| Bộ chấm điểm | một **bộ chấm điểm dựa trên mô hình** (mô hình chấm điểm câu trả lời của một mô hình khác) mà bạn thêm vào bài thực hành đánh giá cũng được truy cập thông qua một kết nối không đạt các bước kiểm tra này | điểm số của nội dung bổ sung này (khớp chính xác) được tính bằng Python thuần và không cần bộ chấm điểm. Nếu bạn thêm bộ chấm điểm, bộ này phải duy trì hoạt động trong cùng sáu tháng với mô hình được chấm điểm |
| Tính năng | một bước trong bài thực hành cần bộ nhớ tác tử, rào chắn, Foundry IQ, tối ưu hóa tác tử, tạo dữ liệu tổng hợp, âm thanh thời gian thực hoặc mô hình quyết định bằng thị giác | Learn liệt kê các tính năng này là không được hỗ trợ với mô hình được kết nối. Không đưa chúng vào lớp học |

> **Kết nối thành công không đồng nghĩa mô hình đã được phê duyệt.** Kết nối cho thấy dự án của bạn có thể truy cập một dịch vụ nào đó. Kết nối không cho biết mô hình nào sẽ trả lời, mô hình đó có còn tồn tại sau sáu tháng hay không, ai chi trả hoặc áp dụng hạn mức nào. Hướng dẫn này chưa xác minh cách tính phí cho mô hình được kết nối, vì vậy hãy hỏi chủ sở hữu đích đến.

### A4. Kiểm thử riêng một lời nhắc, rồi một công cụ

Thiết lập hai biến môi trường như trong [README.md](README.md), bước 3, nhưng dùng tham chiếu kết nối làm mô hình:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Xem đầu ra thành hai phần riêng biệt:

1. **Một lời nhắc.** Dòng `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` cho biết tác tử đã lưu tham chiếu của bạn và dự án đã trả lại tham chiếu đó. Các dòng tiếp theo hiển thị câu hỏi có nhãn, chẳng hạn `The agent answered 'setup', which counts as: setup`. Đó là một lời nhắc được trả lời thông qua kết nối.
2. **Thỏa thuận công cụ.** Các dòng `Tool call: lookup_lesson(...)` và `The answer contains the lesson path the tool returned: yes` cho biết mô hình đã yêu cầu hàm, mã của bạn kiểm tra đối số và chạy hàm, còn mô hình đã sử dụng kết quả. Mô hình có thể trả lời lời nhắc thông thường nhưng vẫn không gọi được công cụ, vì vậy đây là bước kiểm tra riêng.

Nếu một trong hai phần không thành công, kết nối chưa sẵn sàng cho lớp học. Tập lệnh gửi khoảng ba yêu cầu đến mô hình. Learn cũng đề xuất dùng Agent Playground trong cổng thông tin để thực hiện hai bước kiểm tra tương tự.

### A5. Khi gặp lỗi, hãy dừng lại

Các tập lệnh in một thông báo ngắn rồi dừng. Thông báo kết thúc bằng câu "Không thử mô hình, kết nối hoặc điểm cuối nào khác." Bạn cũng nên làm như vậy: sửa kết nối hoặc chọn một cách khác đã được phê duyệt, rồi thông báo cho người học. Tuyệt đối không:

* trỏ tập lệnh đến địa chỉ riêng của dịch vụ phụ trợ, vì như vậy sẽ đi vòng qua cổng kết nối và mọi cơ chế mà cổng này thực thi;
* sao chép khóa từ đích đến vào tập lệnh, sổ tay hoặc biến môi trường;
* chuyển tiếp mã thông báo đăng nhập riêng của người học cho mô hình được kết nối hoặc cổng kết nối (Learn cảnh báo về việc này đối với các công cụ thay mặt người dùng thực hiện hành động, và không tập lệnh nào ở đây làm điều đó);
* để mã âm thầm thử một mô hình khác khi có lỗi.

Chưa kiểm tra phản hồi thực tế của dịch vụ đối với kết nối đã bị xóa hoặc không thể truy cập. Các tập lệnh đưa ra gợi ý cụ thể cho mã trạng thái 400, 401, 403, 404 và 429, còn với mọi trạng thái HTTP khác thì hiển thị "Dịch vụ trả lời bằng HTTP ..." cùng câu kết tương tự.

### A6. Cổng kết nối và mô hình do bạn tự cung cấp: chỉ dành cho phần mở rộng của giảng viên

Cổng kết nối hoặc **mô hình do bạn tự cung cấp** (dùng mô hình do người khác lưu trữ)không thuộc quy trình dành cho người học. Nếu bổ sung cách này:

* **Xác minh mọi dịch vụ phụ trợ** mà cổng kết nối có thể dùng: mô hình, phiên bản và khu vực; có hỗ trợ giao thức Responses và gọi công cụ hay không. Từ chối định tuyến không rõ ràng, tự động chuyển đổi dự phòng và mọi bí danh không thể ánh xạ đến một dịch vụ phụ trợ có tên cụ thể.
* Gửi toàn bộ địa chỉ chạy thực tế của cổng kết nối, tuyệt đối không dùng địa chỉ của dịch vụ phụ trợ. Với Responses, Learn hướng dẫn dùng URL cơ sở kết thúc bằng `/openai/v1`, không có tên triển khai trong đường dẫn và không có `api-version`.
* Không đưa các kết nối **Serverless Model** đang ở trạng thái xem trước, vào lớp học trừ khi nhóm của bạn đã đồng ý chấp nhận rủi ro đó.
* Không xây dựng các bước bài thực hành dựa trên tính năng mà mô hình được kết nối không hỗ trợ (xem hàng cuối cùng của A3).

### A7. Ghi lại những gì

Hãy lưu một bản ghi ngắn **bên ngoài kho lưu trữ**: ngày tháng, tên dự án (không phải điểm cuối của dự án), tên, nguồn và phạm vi của kết nối, chủ sở hữu đích đến, mô hình, phiên bản và khu vực của dịch vụ phụ trợ *theo thông tin chủ sở hữu cung cấp*, ngày ngừng hoạt động, giao thức bạn đã kiểm thử, đầu ra của `03_prompt_agent.py`, và những gì bạn chưa kiểm tra. Tuyệt đối không ghi lại khóa, mã thông báo, điểm cuối, ID đối tượng thuê hoặc đăng ký, hay tin nhắn thực của người học.

## Phần B: Bài thực hành dành cho người học (Chỉ đọc)

Trong bài thực hành này, bạn liệt kê những gì có trong dự án của mình và xác định mô hình nào là *gốc* và mô hình nào đến thông qua *kết nối*. Bạn cần thiết lập theo [README.md](README.md), các bước 1 đến 3 (các gói, đăng nhập và biến môi trường). Tập lệnh này chỉ đọc `FOUNDRY_PROJECT_ENDPOINT`, vì vậy nó vẫn hoạt động ngay cả khi bạn chưa chọn triển khai.

### B1. Lưu tập lệnh

Lưu nội dung này thành `list_models.py` trong thư mục này, bên cạnh `foundry_common.py`:

```python
from itertools import islice

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from foundry_common import ENDPOINT_VARIABLE, explain_failure, printable, require_env

MAX_ROWS = 25  # a project can hold many entries; this keeps the output short


def show(cells) -> str:
    return " | ".join(printable("not reported" if cell in (None, "") else cell, 60) for cell in cells)


def deployment_cells(item):
    return (
        item.name,
        getattr(item, "model_name", None),
        getattr(item, "model_version", None),
        getattr(getattr(item, "sku", None), "name", None),
        getattr(item, "connection_name", None) or "none (native)",
    )


def connection_cells(item):
    # Only the name and the type. Never print the address, the credentials or the metadata.
    return (item.name, getattr(item.type, "value", item.type))


with (
    DefaultAzureCredential() as credential,
    AIProjectClient(endpoint=require_env(ENDPOINT_VARIABLE), credential=credential) as project,
):
    for title, listing, cells in (
        ("Deployments (name | model | version | deployment type | connection)", project.deployments.list, deployment_cells),
        ("Connections (name | type)", project.connections.list, connection_cells),
    ):
        print(title)
        try:
            rows = list(islice(listing(), MAX_ROWS + 1))
            for item in rows[:MAX_ROWS]:
                print("  " + show(cells(item)))
            if len(rows) > MAX_ROWS:
                print(f"  ... only the first {MAX_ROWS} are shown")
        except Exception as error:
            print("  could not list: " + explain_failure(error))
```

Diễn giải bằng lời: tập lệnh đăng nhập bằng `DefaultAzureCredential` (của bạn `az login` phiên), mở dự án của bạn và thực hiện hai **yêu cầu** , mỗi yêu cầu cho một danh sách. Mỗi danh sách nằm trong một `try`, vì vậy nếu không được phép xem một danh sách, bạn vẫn thấy danh sách còn lại. Tập lệnh in tên và loại của các kết nối, cùng *không có thông tin nào khác về chúng*: địa chỉ, thông tin xác thực và siêu dữ liệu của một kết nối có thể chứa bí mật, và tập lệnh không bao giờ yêu cầu dịch vụ cung cấp thông tin xác thực.

Chúng tôi đã chạy tập lệnh này một lần trên một dự án thật. Tập lệnh gửi hai `GET` yêu cầu và in cả hai danh sách. Các bài kiểm thử ngoại tuyến cũng chạy tập lệnh với một dịch vụ giả và kiểm tra để bảo đảm tập lệnh chỉ gửi `GET` yêu cầu và không bao giờ in bí mật.

### B2. Chạy tập lệnh

```powershell
python list_models.py
```

Kết quả bên dưới được tạo từ dịch vụ giả ngoại tuyến trong `tests/`. Các tên được tạo ra để kiểm thử, không phải từ một dự án thật. Trong lần chạy trực tiếp của chúng tôi, danh sách thật có cùng các cột: một triển khai native với mô hình, phiên bản và `GlobalStandard` loại của nó, cùng một danh sách kết nối trống.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Đọc kết quả

* **tên** là giá trị mà mã của bạn đặt vào `FOUNDRY_MODEL_DEPLOYMENT` đối với một triển khai native.
* **mô hình** và **phiên bản** là thông tin mà dự án của bạn cho biết đứng sau tên đó. `not reported` có nghĩa là dự án không cung cấp thông tin này, chứ không đồng nghĩa với “không có gì”.
* **loại triển khai** cho biết cách triển khai được lưu trữ và tính phí. `Standard` và `GlobalStandard` là các ví dụ.
* **kết nối** là `none (native)` đối với một triển khai native. Tên này có nghĩa là triển khai được cung cấp thông qua kết nối đó.
* **Kết nối** chỉ hiển thị tên và loại. Danh sách không cho biết một kết nối cung cấp những mô hình nào. Hãy hỏi người hướng dẫn hoặc mở mục **Mô hình > Kết nối** trong cổng thông tin.

Hai kết quả sau đây đều hợp lệ, không phải lỗi:

* `could not list: Sign-in or permission problem ...` có nghĩa là vai trò của bạn có thể không được phép đọc danh sách đó. Hãy ghi “không được phép” vào bảng bên dưới rồi tiếp tục. (Cả hai danh sách đều hoạt động trong lần chạy trực tiếp của chúng tôi, nhưng tài khoản có vai trò rộng hơn Foundry User, vì vậy CHƯA ĐƯỢC XÁC MINH những vai trò nào có thể liệt kê các triển khai hoặc kết nối.)
* Danh sách kết nối trống có nghĩa là dự án của bạn không có kết nối nào.

Mọi lỗi dịch vụ được các tập lệnh này giải thích đều kết thúc bằng câu `No other model, connection or endpoint was tried.` Một số thông báo trong đó có nhắc đến `FOUNDRY_MODEL_DEPLOYMENT`, nhưng tập lệnh này không sử dụng mục đó. Ở đây, hãy bỏ qua phần đó.

### B4. Điền vào bảng và trả lời

Sao chép bảng này và điền một hàng cho mỗi triển khai bạn thấy:

| Tên | Native hay được kết nối? | Tôi sẽ điền gì vào `FOUNDRY_MODEL_DEPLOYMENT` | Ai sở hữu mô hình? |
|---|---|---|---|
| | | | |

Sau đó, hãy trả lời bằng lời của bạn:

1. Những triển khai nào là native, và làm sao bạn biết?
2. Có triển khai nào nêu tên một kết nối không? Điều đó cho bạn biết gì về nơi mô hình của nó chạy?
3. Với mỗi trong hai đường dẫn, bạn sẽ đặt chính xác chuỗi nào vào `FOUNDRY_MODEL_DEPLOYMENT`, và bạn sẽ lấy từng phần ở đâu?
4. Ai sở hữu mô hình đằng sau một kết nối? Hãy nêu hai việc chủ sở hữu đó có thể làm mà bạn sẽ không nhận ra từ phía mình.

### B5. Dự đoán, đừng chạy

Bạn đặt `FOUNDRY_MODEL_DEPLOYMENT` thành một tham chiếu kết nối rồi chạy `01_first_response.py`. Tập lệnh in gì *trước khi* gửi lời nhắc? Tập lệnh **không** gửi yêu cầu nào? Điều gì xảy ra nếu dịch vụ từ chối tham chiếu đó? Hãy ghi lại dự đoán, sau đó đối chiếu với đáp án.

### Đáp án dành cho người hướng dẫn

| Câu hỏi | Đáp án |
|---|---|
| B4.1 | Các hàng mà cột kết nối ghi `none (native)` |
| B4.2 | Tên kết nối cho biết triển khai được cung cấp thông qua kết nối đó, vì vậy mô hình chạy ở đích đến chứ không phải trong tài nguyên của bạn. Kết quả trống không chứng minh điều gì: chúng tôi chưa xác minh rằng dịch vụ liệt kê các mô hình được kết nối theo cách này |
| B4.3 | Native: `<your-deployment-name>`. Kết nối: `<connection-name>/<model-name>`. Tên mô hình hoặc bí danh của cổng kết nối do người hướng dẫn cung cấp hoặc có trong mục **Mô hình > Kết nối** trong cổng thông tin, vì danh sách không hiển thị thông tin đó |
| B4.4 | Chủ sở hữu của đích đến. Họ có thể xóa triển khai, thay khóa, thu hồi quyền truy cập của dự án, chuyển bí danh sang mô hình khác hoặc ngừng cung cấp mô hình. Yêu cầu bị từ chối sẽ xuất hiện dưới dạng lỗi, nhưng bí danh âm thầm trỏ đến một mô hình khác thì không; đó là lý do A3 yêu cầu xác nhận thông tin về hệ thống phía sau bằng văn bản |
| B5 | Tập lệnh in ghi chú “`FOUNDRY_MODEL_DEPLOYMENT` có vẻ là một kết nối của dự án ('<connection-name>/<model-name>')”, chứ không phải tên triển khai, nên tập lệnh không tra cứu mục đó ...”. Tập lệnh gửi **không có** yêu cầu tra cứu triển khai. Sau đó, tập lệnh gửi lời nhắc với tham chiếu làm mô hình. Nếu dịch vụ từ chối, tập lệnh in lỗi đã giải thích rồi dừng, đồng thời cho biết không thử mô hình, kết nối hay điểm cuối nào khác. Trong lần chạy trực tiếp của chúng tôi, một tham chiếu bịa đặt đã bị từ chối với HTTP 400 (không tìm thấy kết nối)”, cho thấy dịch vụ đọc phần trước dấu gạch chéo như tên kết nối. Một kết nối thật chưa được kiểm thử |

## Những điều hướng dẫn này chưa xác minh

| Chưa xác minh | Vì sao điều này quan trọng |
|---|---|
| Tuyến Responses trên điểm cuối của dự án chấp nhận một `<connection-name>/<model-name>` thật khi bạn gọi trực tiếp (`01_first_response.py`) | dự án của chúng tôi không có kết nối nào. Một tham chiếu bịa đặt được hiểu là tên kết nối và bị từ chối (HTTP 400)”, cả trên tuyến gọi trực tiếp này lẫn khi gọi một tác nhân (`03_prompt_agent.py`). `03_prompt_agent.py` và `04_agent_framework.py` lưu tham chiếu trong một tác nhân, đây là cách sử dụng được tài liệu mô tả |
| Một triển khai được cung cấp thông qua kết nối có báo tên kết nối của nó trong danh sách hay không | SDK có trường `connection_name` , nhưng danh sách thật mà chúng tôi thấy không có triển khai được kết nối nào |
| Mã trạng thái thực tế khi một kết nối bị xóa hoặc không thể truy cập | một kết nối bịa đặt trả về HTTP 400. Với một kết nối thật bị xóa hoặc không thể truy cập, các tập lệnh xử lý an toàn, nhưng gợi ý chính xác có thể khác |
| Những vai trò nào có thể liệt kê triển khai và kết nối | Phần B có thể hiển thị `could not list` |
| Cách tính phí sử dụng mô hình được kết nối và hạn mức nào được áp dụng | hãy hỏi chủ sở hữu đích đến |
| Vai trò mà đích đến phải cấp cho danh tính được quản lý của dự án | trang Learn không nêu cụ thể vai trò đó |

## Tài liệu tham khảo

* [Mô hình được kết nối cho tác nhân (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Kiểm soát truy cập dựa trên vai trò cho Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Lịch ngừng cung cấp mô hình (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Nên dùng SDK và điểm cuối nào (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Quay lại README của phần bổ sung](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->