# Câu đố

Các câu đố này là câu đố trước và sau bài giảng trong chương trình học AI tại https://aka.ms/ai-beginners

## Thêm bộ câu đố đã dịch

Thêm bản dịch câu đố bằng cách tạo cấu trúc câu đố tương ứng trong các thư mục `assets/translations` . Các câu đố chuẩn nằm trong `assets/translations/en`. Các câu đố được chia thành nhiều nhóm theo bài học. Hãy đảm bảo số thứ tự khớp với phần câu đố tương ứng. Chương trình học này có tổng cộng 40 câu đố, bắt đầu đếm từ 0.

Sau khi chỉnh sửa các bản dịch, hãy chỉnh sửa tệp index.js trong thư mục bản dịch để nhập tất cả các tệp theo quy ước trong `en`.

Chỉnh sửa tệp `index.js` trong `assets/translations` để nhập các tệp bản dịch mới.

Sau đó, chỉnh sửa danh sách thả xuống trong `App.vue` của ứng dụng này để thêm ngôn ngữ của bạn. Đảm bảo tên viết tắt đã bản địa hóa khớp với tên thư mục ngôn ngữ của bạn.

Cuối cùng, chỉnh sửa tất cả liên kết câu đố trong các bài học đã dịch, nếu có, để thêm bản địa hóa này làm tham số truy vấn: `?loc=fr` ví dụ.

## Thiết lập dự án

Sử dụng Node.js 24 LTS. Ứng dụng dùng Vue 3 và Vite. Văn bản câu đố được lưu trong các tệp bản dịch
hiện có; không cần dùng Vue I18n để chọn các tệp này.

```
npm ci
```

### Biên dịch và tự động tải lại khi phát triển

```
npm run serve
```

### Biên dịch và rút gọn cho môi trường production

```
npm run build
```

### Kiểm tra mã

```
npm run lint
```

Để áp dụng các bản sửa lỗi hiện có, hãy chạy `npm run lint -- --fix`.

### Kiểm thử ứng dụng production

```
npx playwright install chromium
npm run build
npm test
```

Các bài kiểm thử trên trình duyệt bao quát thao tác điều hướng câu đố, tính điểm, chọn ngôn ngữ và
tham số ngôn ngữ không được hỗ trợ. Chạy `npm audit --audit-level=low` để kiểm tra
các phần phụ thuộc khi chạy và khi phát triển nhằm tìm các lỗ hổng đã biết.

### Tùy chỉnh cấu hình

Xem [tài liệu tham khảo về cấu hình Vite](https://vite.dev/config/).

Lời cảm ơn: Xin cảm ơn tác giả phiên bản ban đầu của ứng dụng câu đố này: https://github.com/arpan45/simple-quiz-vue

## Triển khai lên Azure

Dưới đây là hướng dẫn từng bước giúp bạn bắt đầu:

1. Tạo nhánh từ kho lưu trữ GitHub
Đảm bảo mã ứng dụng web tĩnh của bạn nằm trong kho lưu trữ GitHub. Tạo nhánh từ kho lưu trữ này.

2. Tạo Azure Static Web App
- Tạo [tài khoản Azure](http://azure.microsoft.com)
- Truy cập [cổng Azure](https://portal.azure.com) 
- Nhấp vào “Create a resource” rồi tìm “Static Web App”.
- Nhấp vào “Create”.

3. Cấu hình Static Web App
- Thông tin cơ bản: Gói đăng ký: Chọn gói đăng ký Azure của bạn.
- Nhóm tài nguyên: Tạo nhóm tài nguyên mới hoặc dùng nhóm hiện có.
- Tên: Đặt tên cho ứng dụng web tĩnh của bạn.
- Khu vực: Chọn khu vực gần người dùng của bạn nhất.

- #### Chi tiết triển khai:
- Nguồn: Chọn “GitHub”.
- Tài khoản GitHub: Cấp quyền cho Azure truy cập tài khoản GitHub của bạn.
- Tổ chức: Chọn tổ chức GitHub của bạn.
- Kho lưu trữ: Chọn kho lưu trữ chứa ứng dụng web tĩnh của bạn.
- Nhánh: Chọn nhánh bạn muốn triển khai.

- #### Chi tiết bản dựng:
- Thiết lập sẵn cho bản dựng: Chọn framework dùng để xây dựng ứng dụng (ví dụ: React, Angular, Vue, v.v.).
- Vị trí ứng dụng: Chỉ định thư mục chứa mã ứng dụng (ví dụ: / nếu nằm ở thư mục gốc).
- Vị trí API: Nếu có API, hãy chỉ định vị trí của API (không bắt buộc).
- Vị trí đầu ra: Chỉ định thư mục nơi tạo đầu ra của bản dựng (ví dụ: build hoặc dist).

4. Xem lại và tạo
Xem lại các thiết lập rồi nhấp vào “Create”. Azure sẽ thiết lập các tài nguyên cần thiết và tạo quy trình làm việc GitHub Actions trong kho lưu trữ của bạn.

5. Quy trình làm việc GitHub Actions
Azure sẽ tự động tạo tệp quy trình làm việc GitHub Actions trong kho lưu trữ của bạn (.github/workflows/azure-static-web-apps-<name>.yml). Quy trình này sẽ xử lý quá trình dựng và triển khai.

6. Theo dõi quá trình triển khai
Truy cập thẻ “Actions” trong kho lưu trữ GitHub của bạn.
Bạn sẽ thấy một quy trình làm việc đang chạy. Quy trình này sẽ dựng và triển khai ứng dụng web tĩnh của bạn lên Azure.
Khi quy trình hoàn tất, ứng dụng của bạn sẽ hoạt động tại URL Azure được cung cấp.

### Tệp quy trình làm việc mẫu

Dưới đây là ví dụ về nội dung tệp quy trình làm việc GitHub Actions:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "etc/quiz-app # App source code path"
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### Tài nguyên bổ sung
- [Tài liệu về Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Tài liệu về GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->