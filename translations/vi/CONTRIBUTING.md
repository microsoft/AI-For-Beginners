# Đóng góp cho AI for Beginners

Cảm ơn bạn đã giúp đỡ những người mới học. Bạn có thể cải thiện bài học, sửa sổ tay, khắc phục liên kết hoặc làm cho phần giải thích rõ ràng hơn. Hướng dẫn này giải thích cách đề xuất thay đổi và những điều người đánh giá chú ý. Các tác nhân lập trình AI cũng nên làm theo [AGENTS.md](./AGENTS.md).

## Trước khi bắt đầu

**Thỏa thuận cấp phép đóng góp (CLA).** Hầu hết các đóng góp cần có CLA, trong đó xác nhận bạn có quyền trao cho chúng tôi và thực sự trao cho chúng tôi quyền sử dụng đóng góp của bạn. Để biết chi tiết, hãy truy cập <https://cla.opensource.microsoft.com>. Khi bạn mở yêu cầu kéo, bot sẽ kiểm tra xem bạn có cần ký hay không và hướng dẫn bạn cần làm gì. Bạn chỉ cần ký một lần cho tất cả các kho lưu trữ sử dụng CLA của Microsoft.

**Quy tắc ứng xử.** Dự án này tuân theo [Quy tắc ứng xử nguồn mở của Microsoft](./CODE_OF_CONDUCT.md). Gửi câu hỏi hoặc mối quan ngại đến [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Câu hỏi và trợ giúp.** Xem [SUPPORT.md](./SUPPORT.md). Báo cáo riêng tư lỗ hổng bảo mật theo hướng dẫn trong [SECURITY.md](./SECURITY.md) . Không tạo vấn đề công khai về lỗ hổng đó.

## Bản dịch được tạo tự động

> **Vui lòng không chỉnh sửa các tệp đã dịch.** Tất cả bản dịch đều được hoàn tất tự động bởi [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) từ bản tiếng Anh gốc. Các thay đổi thủ công đối với bản dịch không được chấp nhận và sẽ bị trình dịch ghi đè.

- Không thêm, chỉnh sửa, đổi tên hoặc xóa bất cứ thứ gì trong `translations/`, `translated_images/` hoặc bất kỳ thư mục nào khác có tên `translations`.
- Để sửa lỗi xuất hiện trong mọi ngôn ngữ, hãy sửa tệp tiếng Anh trong kho lưu trữ này. Các bản dịch sẽ được cập nhật tự động.
- Để báo cáo vấn đề ở một ngôn ngữ, chẳng hạn như cách diễn đạt sai, định dạng bị lỗi hoặc văn bản chưa được dịch, hoặc để yêu cầu thêm ngôn ngữ mới, hãy tạo vấn đề trong [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Yêu cầu kéo thay đổi các tệp đã dịch sẽ bị đóng và dẫn đến phần này.

Tìm hiểu thêm trong [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Nên đóng góp gì

Những đóng góp hữu ích:

- Sửa lỗi chính tả, ngữ pháp và các liên kết bị hỏng hoặc đã di chuyển.
- Sửa mã không còn chạy do thư viện thay đổi, mô hình ngừng hỗ trợ hoặc tập dữ liệu được di chuyển.
- Giải thích khái niệm rõ ràng hơn hoặc thêm văn bản thay thế, văn bản liên kết mô tả và chú thích.
- Chọn một chủ đề trong danh sách "Đang tìm người đóng góp" ở [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Vui lòng tạo một vấn đề và chờ người bảo trì phản hồi trước khi bắt tay vào bài học hoặc dự án mới, thêm phần phụ thuộc hoặc công cụ mới, thay đổi trang web, quy trình dựng hoặc CI, hay viết lại nội dung trải rộng qua nhiều bài học.

## Hướng dẫn

### Giữ thay đổi nhỏ và giải thích lý do

Thực hiện một thay đổi hợp lý cho mỗi yêu cầu kéo. Nêu rõ nội dung thay đổi và lý do ("liên kết trả về lỗi 404", "sổ tay không chạy được trên Keras hiện tại"). Người đánh giá đọc phần mô tả trước. Hãy liên kết đến vấn đề liên quan.

### Đảm bảo mã chạy được

Chạy mọi sổ tay hoặc tập lệnh bạn thay đổi từ đầu đến cuối trong một môi trường mới, rồi nêu trong yêu cầu kéo những gì bạn đã chạy. Dùng Python 3.11 hoặc 3.12 (xem [troubleshoot.md](./troubleshoot.md)). Gắn nhãn cho từng lần kiểm tra `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` hoặc `NOT RUN`, nêu tên lệnh và môi trường, và đừng trình bày một lần chạy kiểm tra sơ bộ như thể đó là lần chạy đầy đủ. [AGENTS.md](./AGENTS.md) quy định các nhãn, còn [etc/notebook-tests](./etc/notebook-tests/README.md) có thể chạy sổ tay và lưu lại bằng chứng.

### Dùng các mô hình hiện hành được hỗ trợ

Mọi mô hình mà một ví dụ, bài tập hoặc phòng thực hành yêu cầu người học sử dụng đều không được ở trạng thái ngừng hỗ trợ, đã ngừng hoạt động, cũ hoặc bản xem trước. Tốt nhất là mô hình còn ít nhất sáu tháng thời gian khả dụng đã được công bố.

Nếu phát hiện mô hình đã ngừng hỗ trợ, hãy thay thế mô hình đó. Sau đó chạy lại và sửa mọi ví dụ mã cũng như bài tập đã sử dụng mô hình đó, đồng thời cập nhật văn bản, kết quả, ảnh chụp màn hình và câu hỏi trắc nghiệm có nhắc đến mô hình. Chạy [kiểm tra sơ bộ mô hình](./etc/model-preflight/README.md) và dán bản ghi của kết quả vào yêu cầu kéo. Những chỗ nhắc đến trong ngữ cảnh lịch sử, chẳng hạn như "GPT-3 xuất hiện vào năm 2020", vẫn giữ nguyên tên ban đầu. Các quy tắc đầy đủ có trong [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Khóa phiên bản và đồng bộ các phần phụ thuộc

Khóa các gói ở phiên bản chính xác trong các kho đăng ký công khai (PyPI và npm). Giữ `requirements.txt` và `.devcontainer/requirements.txt` giống hệt nhau. Binder có `binder/requirements.txt`. Giải thích mọi phần phụ thuộc mới trong yêu cầu kéo và tuyệt đối không đưa thông tin xác thực hoặc URL nguồn gói riêng tư vào kho lưu trữ.

### Bài trắc nghiệm

Chỉnh sửa mã nguồn bài trắc nghiệm tiếng Anh, `etc/quiz-src/questions-en.txt`. Không chỉnh sửa JSON được tạo trong `etc/quiz-app/src/assets/translations/`. Nêu trong yêu cầu kéo rằng mã nguồn bài trắc nghiệm đã thay đổi để người bảo trì có thể tạo lại JSON. Trước khi thay đổi ứng dụng trắc nghiệm, hãy chạy `npm run lint` trong `etc/quiz-app`.

### Liên kết, hình ảnh và khả năng tiếp cận

Dùng liên kết tương đối trong kho lưu trữ và văn bản liên kết mô tả rõ ràng. Kiểm tra để đảm bảo mọi liên kết bạn thêm hoặc giữ lại vẫn hoạt động. Thêm văn bản thay thế cho mỗi hình ảnh để mô tả nội dung hình.

### Không có bí mật hoặc dữ liệu cá nhân

Không đưa khóa, mã thông báo, điểm cuối, dữ liệu cá nhân hoặc URL nguồn gói riêng tư vào kho lưu trữ; đồng thời kiểm tra để đảm bảo kết quả đầu ra của sổ tay cũng không chứa những nội dung đó.

## Danh sách kiểm tra yêu cầu kéo

Mẫu [yêu cầu kéo](./.github/PULL_REQUEST_TEMPLATE.md) có cùng danh sách.

- [ ] Một thay đổi hợp lý và phần mô tả nêu rõ lý do.
- [ ] Chỉ thay đổi các tệp tiếng Anh. Không thay đổi nội dung trong `translations/`, `translated_images/` hoặc bất kỳ thư mục nào khác có tên `translations`.
- [ ] Tôi đã chạy mọi sổ tay hoặc tập lệnh mình thay đổi và nêu rõ nội dung nào đã chạy cũng như nội dung nào chưa chạy.
- [ ] Mọi mô hình trong ví dụ đã thay đổi đều hiện hành. Nếu thay thế mô hình, tôi đã chạy lại mọi nội dung sử dụng mô hình đó và đính kèm bản ghi kiểm tra sơ bộ.
- [ ] Các liên kết hoạt động và hình ảnh có văn bản thay thế.
- [ ] Các phần phụ thuộc đã được khóa phiên bản và hai tệp requirements khớp nhau.
- [ ] Không có bí mật, điểm cuối hoặc dữ liệu cá nhân.
- [ ] Tôi đã thêm một dòng vào [changelog.md](./changelog.md) nếu người học sẽ nhận thấy thay đổi đó.

## Phạm vi biên tập và sản phẩm của bên thứ ba

Khóa học này dạy các ý tưởng, không phải sản phẩm. Bài học nhắc đến một công cụ, thư viện, mô hình hoặc dịch vụ khi điều đó giúp người học hiểu một khái niệm hoặc hoàn thành bài tập, đồng thời liên kết đến tài liệu chính thức. Các yêu cầu kéo quảng bá sản phẩm, dịch vụ, khóa học, bản tin hoặc dự án cá nhân mà bài học không cần đến nằm ngoài phạm vi, trừ khi người bảo trì đã đồng ý trước trong một vấn đề. Không thêm liên kết tiếp thị liên kết hoặc liên kết theo dõi.

## Đánh giá và kiểm tra tự động

Người bảo trì đánh giá mọi yêu cầu kéo. Các bước kiểm tra tự động bao gồm CodeQL, quét bảo mật sổ tay, cùng các bài kiểm tra bảo mật và trình duyệt cho ứng dụng trắc nghiệm. Dependabot đề xuất cập nhật phần phụ thuộc. Các thay đổi trong `.github/`, và đối với `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` và `CODE_OF_CONDUCT.md`, luôn cần người bảo trì đánh giá.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->