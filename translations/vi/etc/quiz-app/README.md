# Các bài trắc nghiệm

Đây là các bài trắc nghiệm trước và sau bài giảng thuộc chương trình giảng dạy AI tại https://aka.ms/ai-beginners

## Thêm bộ câu hỏi trắc nghiệm đã dịch

Thêm bản dịch cho bài trắc nghiệm bằng cách tạo cấu trúc câu hỏi trắc nghiệm tương ứng trong các thư mục `assets/translations` . Các bài trắc nghiệm gốc nằm trong `assets/translations/en`. Các bài trắc nghiệm được chia thành nhiều nhóm theo bài học. Hãy đảm bảo số thứ tự khớp với đúng phần câu hỏi trắc nghiệm. Chương trình này có 48 bài trắc nghiệm: một bài trước và một bài sau mỗi bài trong số 24 bài học.

Sau khi chỉnh sửa bản dịch, hãy chỉnh sửa tệp index.js trong thư mục bản dịch để nhập tất cả các tệp theo quy ước trong `en`.

Chỉnh sửa tệp `index.js` trong `assets/translations` để nhập các tệp mới đã dịch.

Tiếp theo, chỉnh sửa danh sách thả xuống trong `App.vue` trong ứng dụng này để thêm ngôn ngữ của bạn. Hãy đảm bảo chữ viết tắt đã bản địa hóa khớp với tên thư mục ngôn ngữ của bạn.

Cuối cùng, chỉnh sửa tất cả liên kết đến bài trắc nghiệm trong các bài học đã dịch, nếu có, để thêm ngôn ngữ này làm tham số truy vấn: `?loc=fr` ví dụ.

## Thiết lập dự án

Sử dụng Node.js 24 LTS. Ứng dụng sử dụng Vue 3 và Vite. Nội dung câu hỏi trắc nghiệm được lưu trong các tệp bản dịch
hiện có; không cần dùng Vue I18n để chọn các tệp này.

```
npm ci
```

### Biên dịch và tự động tải lại khi phát triển

```
npm run serve
```

### Biên dịch và thu nhỏ mã để triển khai

```
npm run build
```

### Kiểm tra mã

```
npm run lint
```

Để áp dụng các bản sửa lỗi hiện có, hãy chạy `npm run lint -- --fix`.

### Kiểm thử ứng dụng ở môi trường production

```
npx playwright install chromium
npm run build
npm test
```

Các bài kiểm thử trên trình duyệt bao gồm điều hướng câu hỏi trắc nghiệm, chấm điểm, chọn ngôn ngữ và
các tham số ngôn ngữ không được hỗ trợ. Chạy `npm audit --audit-level=low` để kiểm tra
cả các phần phụ thuộc lúc chạy và lúc phát triển xem có lỗ hổng bảo mật đã biết hay không.

### Tùy chỉnh cấu hình

Xem [tài liệu tham khảo về cấu hình Vite](https://vite.dev/config/).

Lời cảm ơn: Xin cảm ơn phiên bản gốc của ứng dụng trắc nghiệm này: https://github.com/arpan45/simple-quiz-vue

## Triển khai lên Azure

Dưới đây là hướng dẫn từng bước để bạn bắt đầu:

1. Tạo một bản fork của kho lưu trữ GitHub
Đảm bảo mã của ứng dụng web tĩnh nằm trong kho lưu trữ GitHub của bạn. Hãy tạo bản fork của kho lưu trữ này.

2. Tạo ứng dụng web tĩnh Azure
- Tạo [tài khoản Azure](http://azure.microsoft.com)
- Truy cập [cổng Azure](https://portal.azure.com) 
- Nhấp vào “Create a resource” rồi tìm “Static Web App”.
- Nhấp vào “Create”.

3. Cấu hình ứng dụng web tĩnh
- Thông tin cơ bản: Gói đăng ký: Chọn gói đăng ký Azure của bạn.
- Nhóm tài nguyên: Tạo một nhóm tài nguyên mới hoặc sử dụng nhóm hiện có.
- Tên: Đặt tên cho ứng dụng web tĩnh của bạn.
- Khu vực: Chọn khu vực gần người dùng của bạn nhất.

- #### Chi tiết triển khai:
- Nguồn: Chọn “GitHub”.
- Tài khoản GitHub: Cho phép Azure truy cập tài khoản GitHub của bạn.
- Tổ chức: Chọn tổ chức GitHub của bạn.
- Kho lưu trữ: Chọn kho lưu trữ chứa ứng dụng web tĩnh của bạn.
- Nhánh: Chọn nhánh bạn muốn triển khai.

- #### Chi tiết bản dựng:
- Cấu hình sẵn bản dựng: Chọn framework dùng để xây dựng ứng dụng của bạn (ví dụ: React, Angular, Vue, v.v.).
- Vị trí ứng dụng: Chỉ định thư mục chứa mã ứng dụng của bạn (ví dụ: / nếu nằm ở thư mục gốc).
- Vị trí API: Nếu có API, hãy chỉ định vị trí của API (không bắt buộc).
- Vị trí đầu ra: Chỉ định thư mục chứa đầu ra bản dựng (ví dụ: build hoặc dist).

4. Xem lại và tạo
Xem lại cài đặt rồi nhấp vào “Create”. Azure sẽ thiết lập các tài nguyên cần thiết và tạo quy trình GitHub Actions trong kho lưu trữ của bạn.

5. Quy trình GitHub Actions
Azure sẽ tự động tạo tệp quy trình GitHub Actions trong kho lưu trữ của bạn (.github/workflows/azure-static-web-apps-<name>.yml). Quy trình này sẽ xử lý quá trình bản dựng và triển khai.

6. Theo dõi quá trình triển khai
Truy cập thẻ “Actions” trong kho lưu trữ GitHub của bạn.
Bạn sẽ thấy một quy trình đang chạy. Quy trình này sẽ xây dựng và triển khai ứng dụng web tĩnh của bạn lên Azure.
Sau khi quy trình hoàn tất, ứng dụng của bạn sẽ hoạt động tại URL Azure được cung cấp.

### Tệp quy trình mẫu

Dưới đây là ví dụ về nội dung có thể có của tệp quy trình GitHub Actions:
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