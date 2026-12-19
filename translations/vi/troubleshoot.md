# Hướng dẫn khắc phục sự cố AI-For-Beginners

Hướng dẫn này giúp bạn giải quyết các sự cố thường gặp khi sử dụng hoặc đóng góp cho [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) kho lưu trữ. Mỗi sự cố bao gồm thông tin nền, triệu chứng, giải thích và các giải pháp từng bước.

---

## Mục lục

- [Sự cố chung](#general-issues)
- [Sự cố cài đặt](#installation-issues)
- [Sự cố cấu hình](#configuration-issues)
- [Chạy notebook](#running-notebooks)
- [Sự cố hiệu năng](#performance-problems)
- [Sự cố trang web giáo trình](#textbook-website-problems)
- [Sự cố khi đóng góp](#contributing-issues)
- [Câu hỏi thường gặp](#faq)
- [Nhận trợ giúp](#getting-help)

---

## Sự cố chung

### 1. Không sao chép kho lưu trữ đúng cách

**Thông tin nền:** Sao chép cho phép bạn tải một bản sao của kho lưu trữ về máy.

**Triệu chứng:**
- Lỗi: `fatal: repository not found`
- Lỗi: `Permission denied (publickey)`

**Nguyên nhân có thể:**
- URL kho lưu trữ không chính xác
- Không đủ quyền
- Chưa cấu hình khóa SSH

**Giải pháp:**
1. **Kiểm tra URL kho lưu trữ.**  
   Sử dụng URL HTTPS:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Chuyển sang HTTPS nếu SSH không hoạt động.**  
   Nếu bạn thấy `Permission denied (publickey)`, hãy dùng liên kết HTTPS ở trên thay vì SSH.
3. **Cấu hình khóa SSH (tùy chọn).**  
   Nếu muốn sử dụng SSH, hãy làm theo [hướng dẫn SSH của GitHub](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Sự cố cài đặt

### 2. Sự cố môi trường Python

**Thông tin nền:** Kho lưu trữ phụ thuộc vào Python và nhiều thư viện khác nhau.

**Triệu chứng:**
- Lỗi: `ModuleNotFoundError: No module named '<package>'`
- Lỗi nhập mô-đun khi chạy tập lệnh hoặc notebook

**Nguyên nhân có thể:**
- Chưa cài đặt các gói phụ thuộc
- Phiên bản Python không phù hợp

**Giải pháp:**
1. **Thiết lập môi trường ảo.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Cài đặt các gói phụ thuộc.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Kiểm tra phiên bản Python.**  
   Sử dụng Python 3.11 hoặc 3.12. Keras 3.15 và Transformers 5.27 cần Python 3.11 trở lên. Các phiên bản NumPy 1.26, SciPy 1.13 và pandas 2.2.2 được ghim cho khóa học không có sẵn các gói dựng sẵn cho Python 3.13 trở lên, dù các bản TensorFlow mới hơn có hỗ trợ.
   ```bash
   python --version
   ```

### 3. Chưa cài đặt Jupyter

**Thông tin nền:** Notebook là tài nguyên học tập cốt lõi.

**Triệu chứng:**
- Lỗi: `jupyter: command not found`
- Không khởi chạy được notebook

**Nguyên nhân có thể:**
- Chưa cài đặt Jupyter

**Giải pháp:**
1. **Cài đặt Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   hoặc, nếu sử dụng Anaconda:
   ```bash
   conda install notebook
   ```
2. **Khởi chạy Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Xung đột phiên bản gói phụ thuộc

**Thông tin nền:** Dự án có thể bị lỗi nếu phiên bản các gói không tương thích.

**Triệu chứng:**
- Lỗi hoặc cảnh báo về các phiên bản không tương thích

**Nguyên nhân có thể:**
- Các gói Python cũ hoặc xung đột

**Giải pháp:**
1. **Cài đặt trong môi trường sạch.**  
   Xóa venv cũ/conda env và tạo một môi trường mới.
2. **Sử dụng đúng phiên bản.**  
   Luôn chạy:
   ```bash
   pip install -r requirements.txt
   ```
   Nếu cách này không thành công, hãy cài đặt thủ công các gói còn thiếu như mô tả trong README.
3. **`No module named 'importlib_resources'` khi một notebook gọi `tfds.load`.**
   `tensorflow-datasets` thì gói này được nhập nhưng chỉ khai báo cho Python phiên bản thấp hơn 3.9. Các yêu cầu TensorFlow của khóa học đã cập nhật và của NLP đều liệt kê gói này. Hãy cài đặt lại các gói yêu cầu đó hoặc chạy:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` khi bạn nhập `tensorflow_datasets`.**
   Các môi trường khóa học cũ dùng TensorFlow 2.17, phiên bản này giữ protobuf ở dưới mức 5 và gây xung đột với siêu dữ liệu của TensorFlow Datasets mới hơn. Hãy tạo môi trường mới với `requirements.txt`, thay vì chỉ nâng cấp protobuf. TensorFlow hiện được giữ ở phiên bản 2.21 để tương thích với `tensorflow-text==2.21.1`của Binder; các yêu cầu NLP riêng cũng giữ `tf-keras` ở phiên bản 2.21. Đừng tự nâng cấp một trong hai lên 2.22.
5. **`ValueError: NoneType copy mode not allowed` khi lưu mô hình Keras.**
   Keras 3.16 truyền `copy=None` cho NumPy khi lưu trọng số, nhưng NumPy 1.26 của khóa học không hỗ trợ giá trị đối số đó. Các gói yêu cầu ghim Keras 3.15; phiên bản này lưu và tải lại mô hình bằng NumPy 1.26. Hãy cài đặt lại các gói yêu cầu đã cập nhật thay vì thay đổi NumPy trong môi trường khóa học hiện có.

---

## Sự cố cấu hình

### 5. Chưa thiết lập biến môi trường

**Thông tin nền:** Một số mô-đun có thể yêu cầu khóa, mã thông báo hoặc thiết lập cấu hình.

**Triệu chứng:**
- Lỗi: `KeyError` hoặc cảnh báo về cấu hình còn thiếu

**Nguyên nhân có thể:**
- Chưa thiết lập các biến môi trường bắt buộc

**Giải pháp:**
1. **Kiểm tra xem có `.env.example` hoặc các tệp tương tự hay không.**
2. **Tạo tệp `.env` và điền các giá trị bắt buộc.**
3. **Tải lại terminal hoặc IDE sau khi thiết lập biến môi trường.**

---

## Chạy notebook

### 6. Notebook không mở hoặc chạy được

**Thông tin nền:** Notebook Jupyter cần được thiết lập đúng cách.

**Triệu chứng:**
- Không khởi chạy được notebook
- Trình duyệt không tự động mở

**Nguyên nhân có thể:**
- Chưa cài đặt Jupyter
- Sự cố cấu hình trình duyệt

**Giải pháp:**
1. **Cài đặt Jupyter (xem phần Sự cố cài đặt ở trên).**
2. **Mở notebook theo cách thủ công.**
   - Sao chép URL từ terminal (ví dụ: `http://localhost:8888/?token=...`) và dán vào trình duyệt.

### 7. Kernel bị lỗi hoặc treo

**Thông tin nền:** Kernel của notebook có thể bị lỗi do giới hạn tài nguyên hoặc lỗi mã.

**Triệu chứng:**
- Kernel bị dừng hoặc khởi động lại liên tục
- Lỗi hết bộ nhớ

**Nguyên nhân có thể:**
- Tập dữ liệu lớn
- Mã hoặc gói không tương thích

**Giải pháp:**
1. **Khởi động lại kernel.**  
   Dùng nút "Restart Kernel" trong Jupyter.
2. **Kiểm tra mức sử dụng bộ nhớ.**  
   Đóng các ứng dụng không dùng đến.
3. **Chạy notebook trên nền tảng đám mây.**  
   Sử dụng [Google Colab](https://colab.research.google.com/) hoặc [notebook trong Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Sự cố hiệu năng

### 8. Notebook chạy chậm

**Thông tin nền:** Một số tác vụ AI cần nhiều bộ nhớ và CPU.

**Triệu chứng:**
- Thực thi chậm
- Quạt máy tính xách tay chạy ồn

**Nguyên nhân có thể:**
- Tập dữ liệu hoặc mô hình lớn
- Tài nguyên hệ thống hạn chế

**Giải pháp:**
1. **Sử dụng nền tảng đám mây.**
   - Tải notebook lên Colab hoặc chạy trong notebook Azure Machine Learning.
2. **Giảm kích thước tập dữ liệu.**
   - Dùng dữ liệu mẫu để thực hành.
3. **Đóng các chương trình không cần thiết.**
   - Giải phóng RAM hệ thống.

### 9. Notebook TensorFlow có vẻ bị treo khi chạy phép tích chập

**Thông tin nền:** TensorFlow có thể sử dụng thư viện oneDNN của Intel để tăng tốc một số phép toán trên CPU. Tính năng này được bật mặc định và TensorFlow sẽ in ra một dòng bắt đầu bằng `oneDNN custom operations are on` khi khởi động.

**Triệu chứng:**
- Một ô chạy mạng tích chập trên CPU, chẳng hạn lần dự đoán VGG16 đầu tiên trong `AdversarialCat_TF` notebook ở bài học về học chuyển giao, chạy trong nhiều phút với một hoặc hai lõi CPU hoạt động
- Ô tương tự chạy xong trong vài giây trên máy tính khác

**Nguyên nhân có thể:**
- Trên máy tính Windows duy nhất mà chúng tôi đo được, TensorFlow 2.22.0 mất 281 giây cho lần dự đoán VGG16 đầu tiên với thiết lập mặc định, và 0,5 giây khi tắt oneDNN. Chúng tôi chưa biết những bộ xử lý và phiên bản TensorFlow nào bị ảnh hưởng, vì vậy hãy xem đây là cách nên thử chứ không phải quy tắc chung.
- Lần nhập mô-đun đầu tiên chậm hoặc mô hình vẫn đang tải xuống. Đây là vấn đề khác: trước tiên hãy đợi tải xuống hoàn tất.

**Giải pháp:**
1. **Dừng notebook và khởi động lại kernel.**
2. **Tắt oneDNN trước khi nhập TensorFlow.** Đặt các dòng này trong ô đầu tiên, phía trên lần `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Nếu TensorFlow đã được nhập trong kernel này, trước tiên hãy khởi động lại kernel vì thiết lập chỉ được đọc một lần.
3. **Không cần thay đổi nếu notebook của bạn chạy với tốc độ bình thường.** Hai thiết lập thực hiện phép tính theo thứ tự khác nhau, vì vậy các con số bạn thấy có thể chênh lệch đôi chút.

---

## Sự cố trang web giáo trình

### 10. Chương không tải

**Thông tin nền:** Giáo trình trực tuyến hiển thị các bài học và chương.

**Triệu chứng:**
- Một chương (ví dụ: Transformers/BERT) bị thiếu hoặc không mở được

**Sự cố đã biết:**  
- [Sự cố #303](https://github.com/microsoft/AI-For-Beginners/issues/303): “Không thể mở 18 Transformers. BERT. trên trang web giáo trình.” Nguyên nhân là lỗi tên tệp (`READMEtransformers.md` thay vì `README.md`).

**Giải pháp:**
1. **Kiểm tra lỗi đổi tên tệp.**  
   Nếu bạn là người đóng góp, hãy đảm bảo tệp chương được đặt tên là `README.md`.
2. **Báo cáo tệp bị thiếu.**  
   Mở issue trên GitHub, ghi rõ tên chương và chi tiết lỗi.

---

## Sự cố khi đóng góp

### 11. PR không được chấp nhận hoặc quá trình dựng bị lỗi

**Thông tin nền:** Các đóng góp phải vượt qua kiểm thử và tuân theo hướng dẫn.

**Triệu chứng:**
- Yêu cầu kéo bị từ chối
- Lỗi quy trình/CI/CD

**Nguyên nhân có thể:**
- Kiểm thử thất bại
- Không tuân theo tiêu chuẩn lập trình

**Giải pháp:**
1. **Đọc hướng dẫn đóng góp.**
   - Làm theo [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Chạy kiểm thử cục bộ trước khi đẩy thay đổi.**
3. **Kiểm tra các quy tắc lint hoặc yêu cầu định dạng.**

---

## Câu hỏi thường gặp

### Tôi có thể tìm trợ giúp cho các mô-đun cụ thể ở đâu?
- Mỗi mô-đun thường có README riêng. Hãy bắt đầu từ đó để xem mẹo thiết lập và sử dụng.

### Làm cách nào để báo lỗi hoặc yêu cầu tính năng?
- [Mở một issue trên GitHub](https://github.com/microsoft/AI-For-Beginners/issues/new) với mô tả rõ ràng và các bước tái hiện lỗi.

### Tôi có thể hỏi trợ giúp nếu vấn đề của tôi không được liệt kê không?
- Có! Trước tiên hãy tìm trong các issue hiện có; nếu không thấy vấn đề của mình, hãy tạo issue mới.

---

## Nhận trợ giúp

- **Kiểm tra các issue:** [Issues trên GitHub](https://github.com/microsoft/AI-For-Beginners/issues)
- **Đặt câu hỏi:** Sử dụng GitHub Discussions hoặc mở một issue.
- **Cộng đồng:** Xem các liên kết kho lưu trữ để biết các lựa chọn về trò chuyện/và diễn đàn.

---

_Cập nhật lần cuối: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->