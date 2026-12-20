# Tùy chọn: Tạo và chỉnh sửa hình ảnh bằng mô hình hình ảnh MAI

> **Trạng thái: đã kiểm thử trực tiếp trên một mô hình, có giới hạn.** Vào ngày 2026-12-11, các thao tác `generate` và `edit` tạo và chỉnh sửa hình ảnh, đăng nhập bằng Microsoft Entra ID, kiểm tra kích thước, ngân sách hình ảnh và thông báo lỗi khi tên triển khai không đúng hoặc có quá nhiều yêu cầu (429) đã được chạy trên một triển khai thử nghiệm riêng của một mô hình hình ảnh MAI. Việc đăng nhập bằng khóa API, lỗi bộ lọc nội dung, chuyển hướng, chỉnh sửa JPEG và nhiều hình ảnh, cũng như kích thước trên 1,048,576 pixel **chưa** được kiểm thử trực tiếp (chỉ một số trường hợp được kiểm thử bằng máy chủ giả lập cục bộ). Mô hình thử nghiệm đó sẽ ngừng hoạt động vào ngày 2027-05-01, vì vậy không đáp ứng quy tắc sáu tháng của khóa học này; bài thực hành này không nêu tên mô hình mặc định và không đề xuất mô hình nào. Xem [Trước khi bắt đầu](#before-you-start).

Đây là bài thực hành trên nền tảng đám mây **tùy chọn** . Các bài học thị giác còn lại chạy trên máy tính của bạn. Bài này gọi một mô hình chạy trên đám mây, vì vậy bạn cần có tài khoản Azure và một mô hình đã triển khai; mỗi hình ảnh sẽ phát sinh chi phí.

## Bạn sẽ học được gì

- Cách yêu cầu mô hình hình ảnh **tạo** hình ảnh từ văn bản.
- Cách yêu cầu mô hình **chỉnh sửa** hình ảnh mà bạn cung cấp.
- Cách giữ cho bài thực hành ngắn và ít tốn kém bằng ngân sách hình ảnh tích hợp.
- Cách sử dụng hình ảnh được tạo một cách có trách nhiệm.

## Mô hình hình ảnh MAI có thể và không thể làm gì

Mô hình hình ảnh MAI nhận **văn bản và hình ảnh làm đầu vào, rồi tạo ra một hình ảnh**. Chúng tạo và chỉnh sửa hình ảnh.

Chúng **không** xem một hình ảnh rồi cho bạn biết trong đó có gì. Theo những trang Microsoft Learn mà chúng tôi đã kiểm tra vào ngày 2026-12-11, không có mô hình MAI nào thực hiện phân loại hình ảnh, phát hiện đối tượng hoặc phân đoạn. Đó là lý do các bài học về phân loại, phát hiện và phân đoạn trong phần này vẫn được giữ nguyên. Mục đích của những bài học đó là tìm hiểu cách các mô hình này hoạt động.

## Trước khi bắt đầu

### Trước tiên, hãy kiểm tra vòng đời của mô hình

Tình trạng cung cấp mô hình thay đổi nhanh chóng. Vào ngày **2026-12-11** chúng tôi tìm thấy thông tin sau:

| Họ mô hình | Thông tin trên Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Bản xem trước, **đã ngừng hoạt động vào 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Được liệt kê là bản GA trong [lịch trình ngừng hoạt động](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) với ngày ngừng hoạt động là **2027-05-01**. Trang [mô hình](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) gọi chúng là bản xem trước. Thông tin trên Learn tự mâu thuẫn ở đây. |
| MAI-Image-2.7, 2.7-Flash | Bản xem trước. Chưa có mục nào trong lịch trình ngừng hoạt động. |

Vì vậy, **không có mô hình hình ảnh MAI nào vừa ở trạng thái cung cấp rộng rãi, vừa còn thời gian dài trước khi ngừng hoạt động** khi bài học này được viết. Hãy mở lịch trình ngừng hoạt động, chọn một mô hình vẫn còn khả dụng và dùng tên triển khai của mô hình đó ở những chỗ bài học này ghi `<your-deployment-name>`. Lịch trình là nguồn thông tin chính xác, không phải bảng này.

### Chi phí

Mỗi hình ảnh đều tốn tiền. Chúng tôi không thể đọc được giá hiện tại vì (trang giá Azure tải các con số bằng tập lệnh). Hãy kiểm tra [trang giá Azure](https://azure.microsoft.com/pricing/) trước khi bắt đầu. Một ví dụ của Microsoft nêu mức giá $0.05 cho mỗi hình ảnh đối với MAI-Image-2.5, nhưng mô hình này đã ngừng hoạt động, vì vậy đừng dựa vào mức giá đó.

Sổ tay sử dụng **5 hình ảnh** và dừng ở mức **10**. Chỉ thay đổi ngân sách nếu bạn hiểu rõ chi phí.

### Giới hạn tốc độ

Tài khoản mới có thể gặp giới hạn thấp. Learn liệt kê hạn mức bậc 1 là 6 yêu cầu mỗi phút cho các mô hình 2.6 và 2 yêu cầu mỗi phút cho các mô hình 2.5; bậc 0 (miễn phí) là 0. Nếu bạn gặp lỗi "quá nhiều yêu cầu" (HTTP 429, mã `RateLimitReached`), hãy đợi khoảng thời gian dịch vụ gửi trong `retry-after-ms` tiêu đề (thông báo hiển thị thời gian đó theo giây) rồi thử lại. Triển khai có dung lượng rất nhỏ thường trả về lỗi này, ngay cả với các yêu cầu đơn lẻ liên tiếp. Cố ý không có cơ chế thử lại trong mã, để bạn không bao giờ phải trả tiền cho lần thử lại ẩn. Lỗi 429 không tạo ra hình ảnh, vì vậy không tính vào ngân sách hình ảnh của bạn.

Trong lần kiểm thử trực tiếp, chúng tôi còn ghi nhận hai điều khác: tên triển khai không đúng sẽ trả về HTTP 404 với mã `DeploymentNotFound`, và thao tác chỉnh sửa trả về tệp PNG có kích thước không phải lúc nào cũng giống kích thước đầu vào (đầu vào 768 x 768 được trả về dưới dạng 1024 x 1024), vì vậy hãy đọc kích thước của kết quả thay vì mặc định rằng chúng giống nhau.

### Những gì bạn cần

- Một gói đăng ký Azure và một tài nguyên Microsoft Foundry.
- Một mô hình hình ảnh MAI đã triển khai. Việc triển khai cần một vai trò như Cognitive Services Contributor.
- Quyền gọi mô hình. Chúng tôi không tìm ra vai trò mặt phẳng dữ liệu mà Entra ID yêu cầu, vì vậy hãy hỏi chủ sở hữu tài nguyên.
- Python 3 (các bài kiểm thử ngoại tuyến được chạy trên phiên bản 3.13).

## Thiết lập

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Đặt các biến môi trường sau. Sổ tay đọc chúng và không bao giờ in giá trị của chúng.

| Biến | Ý nghĩa |
|---|---|
| `MAI_ENDPOINT` | Địa chỉ tài nguyên của bạn, chẳng hạn như `https://<resource>.services.ai.azure.com` (không có đường dẫn ở cuối) |
| `MAI_IMAGE_DEPLOYMENT` | Tên bạn đặt cho triển khai. Không có giá trị mặc định. |
| `MAI_API_KEY` | Không bắt buộc. Nếu không đặt biến này, mã sẽ đăng nhập bằng Microsoft Entra ID. |

**Ưu tiên dùng Entra ID.** Cách này sử dụng thông tin đăng nhập của chính bạn (ví dụ sau khi chạy `az login`) và không có bí mật nào có thể bị lộ. Chỉ dùng khóa nếu bắt buộc, lưu khóa trong biến môi trường và không bao giờ dán khóa vào sổ tay hoặc đưa khóa vào kho lưu trữ.

## Chạy bài thực hành

Mở [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) rồi chạy từng ô một. Sổ tay sẽ:

1. Kết nối và kiểm tra cài đặt trước khi gửi bất cứ thứ gì.
2. Tạo hình ảnh một chiếc cốc.
3. Chỉnh sửa hình ảnh đó.
4. Vẽ phác thảo sơ bộ bằng Pillow rồi chuyển thành hình ảnh.
5. So sánh một câu lệnh mơ hồ với một câu lệnh cụ thể.
6. Cho biết ngân sách còn lại bao nhiêu.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) là một ứng dụng khách nhỏ mà bạn có thể đọc. Ứng dụng kiểm tra kích thước hình ảnh **trước khi** gửi: mỗi cạnh tối thiểu 768 pixel và tổng cộng tối đa 1,048,576 pixel theo mặc định (giới hạn nghiêm ngặt nhất được ghi nhận, nên hoạt động ở mọi nơi). Một số mô hình cho phép kích thước lớn hơn; thẻ mô hình MAI Image 2.7 nêu mức 4,194,304. Bạn có thể truyền kích thước lớn hơn bằng `Limits` nếu mô hình của bạn cho phép.

Để chạy các bài kiểm thử ngoại tuyến (không cần Azure):

```bash
python -m unittest discover -s tests -v
```

## Sử dụng hình ảnh một cách có trách nhiệm

Ngay cả khi có bộ lọc an toàn của Microsoft, mô hình hình ảnh vẫn có thể tạo ra hình ảnh có hại hoặc không công bằng. Learn nêu bạo lực, nội dung tình dục, nhân vật công chúng và nhãn hiệu là những lĩnh vực rủi ro.

- **Không** tạo hoặc chỉnh sửa hình ảnh người thật khi chưa được họ đồng ý, hoặc nhằm bắt chước ai đó.
- **Không** chỉnh sửa ảnh trẻ em. Theo mặc định, các chỉnh sửa chân thực như ảnh chụp của trẻ vị thành niên sẽ bị chặn.
- **Không** dùng dữ liệu cá nhân nhạy cảm làm câu lệnh hoặc hình ảnh đầu vào.
- Hình ảnh người được tạo có thể phản ánh sự thiên lệch trong dữ liệu huấn luyện. Hãy xem xét toàn bộ tập hợp, không chỉ một hình ảnh.
- **Hãy cho biết hình ảnh do AI tạo ra** khi bạn chia sẻ hình ảnh. Chúng tôi không tìm thấy mô tả nào về nguồn gốc tích hợp hoặc siêu dữ liệu hình mờ trong bài viết đã đọc, vì vậy đừng cho rằng bản thân tệp có thông tin đó.

Nếu bộ lọc chặn một yêu cầu, mã sẽ phát sinh lỗi `MAIContentFilterError`. Định dạng lỗi thực tế không được ghi lại, vì vậy mã nhận diện lỗi bằng cách xem thông báo. Hãy xem đây là phỏng đoán hợp lý nhất.

## Đọc thêm

- [Triển khai và sử dụng mô hình hình ảnh MAI trong Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Lịch trình ngừng hoạt động của mô hình](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Mẫu AI của Microsoft](https://github.com/microsoft-foundry/microsoft-ai-samples) (tìm thư mục `mai-image` trong đó)
- Các bài học liên quan: [GAN](../10-GANs/README.md) và [Mạng đa phương thức](../../X-Extras/X1-MultiModal/README.md)

## Bài tập

Làm [bài tập](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->