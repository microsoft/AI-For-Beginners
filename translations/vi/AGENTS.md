# AGENTS.md

## Tổng quan dự án

AI for Beginners là chương trình học toàn diện kéo dài 12 tuần với 24 bài học, bao quát các kiến thức nền tảng về Trí tuệ nhân tạo. Kho học liệu này gồm các bài học thực hành sử dụng Jupyter Notebooks, câu đố và bài thực hành. Chương trình bao gồm:

- AI biểu tượng với biểu diễn tri thức và hệ chuyên gia
- Mạng nơ-ron và học sâu với TensorFlow và PyTorch
- Các kỹ thuật và kiến trúc thị giác máy tính
- Xử lý ngôn ngữ tự nhiên (NLP) bao gồm transformers và BERT
- Các chủ đề chuyên sâu: Thuật toán di truyền, Học tăng cường, Hệ đa tác tử
- Đạo đức AI và các nguyên tắc AI có trách nhiệm

**Công nghệ chính:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (dành cho ứng dụng câu đố)

**Kiến trúc:** Kho học liệu gồm các Jupyter Notebooks được sắp xếp theo chủ đề, bổ sung bằng ứng dụng câu đố dựa trên Vue.js và hỗ trợ nhiều ngôn ngữ.

## Lệnh thiết lập

### Môi trường phát triển chính (Python/Jupyter)

Chương trình học được thiết kế để chạy bằng Python và Jupyter Notebooks. Cách được khuyến nghị là sử dụng miniconda:

```bash
# Clone the repository
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners

# Create and activate conda environment
conda env create --name ai4beg --file environment.yml
conda activate ai4beg

# Start Jupyter Notebook
jupyter notebook
# OR
jupyter lab
```

### Thay thế: Sử dụng devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Thiết lập ứng dụng câu đố

Ứng dụng câu đố là một ứng dụng Vue.js riêng biệt nằm trong `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Quy trình phát triển

### Làm việc với Jupyter Notebooks

1. **Phát triển cục bộ:**
   - Kích hoạt môi trường conda: `conda activate ai4beg`
   - Khởi chạy Jupyter: `jupyter notebook` hoặc `jupyter lab`
   - Điều hướng đến các thư mục bài học và mở `.ipynb` tệp
   - Chạy từng ô tương tác để theo dõi bài học

2. **VS Code với tiện ích Python:**
   - Mở kho lưu trữ trong VS Code
   - Cài đặt tiện ích Python
   - VS Code tự động phát hiện và sử dụng môi trường conda
   - Mở `.ipynb` tệp trực tiếp trong VS Code

3. **Phát triển trên đám mây:**
   - **GitHub Codespaces:** Nhấp vào "Code" → "Codespaces" → "Create codespace on main"
   - **Binder:** Sử dụng huy hiệu Binder trên README để khởi chạy trong trình duyệt
   - Lưu ý: Binder có tài nguyên hạn chế và một số hạn chế về truy cập web

### Hỗ trợ GPU cho các bài học nâng cao

Các bài học về sau sẽ được hưởng lợi đáng kể từ khả năng tăng tốc bằng GPU:

- **Azure Data Science VM:** Sử dụng máy ảo dòng NC có hỗ trợ GPU
- **Azure Machine Learning:** Sử dụng các tính năng notebook với khả năng tính toán bằng GPU
- **Google Colab:** Tải từng notebook lên (có hỗ trợ GPU miễn phí)

### Phát triển ứng dụng câu đố

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Hướng dẫn kiểm thử

Đây là kho học liệu tập trung vào nội dung học tập thay vì kiểm thử phần mềm. Không có bộ kiểm thử truyền thống.

### Các phương pháp xác thực:

1. **Jupyter Notebooks:** Chạy lần lượt các ô để xác minh ví dụ mã hoạt động
2. **Kiểm thử ứng dụng câu đố:** Kiểm thử thủ công thông qua máy chủ phát triển
3. **Xác thực bản dịch:** Kiểm tra nội dung đã dịch trong thư mục `translations/` thư mục
4. **Kiểm tra mã ứng dụng câu đố:** `npm run lint` trong `etc/quiz-app/`

### Chạy ví dụ mã:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Kiểu mã

### Kiểu mã Python

- Tuân theo quy ước Python tiêu chuẩn cho mã phục vụ giáo dục
- Ưu tiên mã rõ ràng, dễ đọc để hỗ trợ việc học hơn là tối ưu hóa
- Chú thích giải thích các khái niệm chính
- Thân thiện với Jupyter Notebook: nếu có thể, mỗi ô nên hoạt động độc lập
- Không có yêu cầu kiểm tra kiểu mã nghiêm ngặt đối với nội dung bài học

### JavaScript/Vue.js (ứng dụng câu đố)

- Cấu hình ESLint trong `etc/quiz-app/eslint.config.js`
- Chạy `npm run lint` để kiểm tra sự cố hoặc `npm run lint -- --fix` để áp dụng các bản sửa lỗi
- Quy ước Vue 3 Options API với Vite và Node.js 24 LTS
- Kiến trúc dựa trên thành phần

### Tổ chức tệp

```
lessons/
  ├── 0-course-setup/          # Setup instructions
  ├── 1-Intro/                 # Introduction to AI
  ├── 2-Symbolic/              # Symbolic AI
  ├── 3-NeuralNetworks/        # Neural Networks basics
  ├── 4-ComputerVision/        # Computer Vision
  ├── 5-NLP/                   # Natural Language Processing
  ├── 6-Other/                 # Other AI techniques
  ├── 7-Ethics/                # AI Ethics
  └── X-Extras/                # Additional content

etc/
  ├── quiz-app/                # Vue.js quiz application
  └── quiz-src/                # Quiz source files

translations/                  # Multi-language translations
```

## Tạo bản dựng và triển khai

### Nội dung Jupyter

Không cần quy trình tạo bản dựng - Jupyter Notebooks được thực thi trực tiếp.

### Ứng dụng câu đố

```bash
cd etc/quiz-app

# Development
npm run serve

# Production build
npm run build  # Outputs to etc/quiz-app/dist/

# Deploy to Azure Static Web Apps
# Azure automatically creates GitHub Actions workflow
# See etc/quiz-app/README.md for detailed deployment instructions
```

### Trang tài liệu

Kho lưu trữ sử dụng Docsify để tạo tài liệu:
- `index.html` được dùng làm điểm truy cập
- Không cần tạo bản dựng - được phân phát trực tiếp qua GitHub Pages
- Truy cập tại: https://microsoft.github.io/AI-For-Beginners/

## Hướng dẫn đóng góp

### Quy trình gửi yêu cầu kéo

1. **Định dạng tiêu đề:** Tiêu đề rõ ràng, mang tính mô tả và nêu rõ thay đổi
2. **Yêu cầu CLA:** Phải ký CLA của Microsoft (bước kiểm tra tự động)
3. **Hướng dẫn nội dung:**
   - Duy trì trọng tâm giáo dục và cách tiếp cận thân thiện với người mới bắt đầu
   - Kiểm thử tất cả ví dụ mã trong notebook
   - Đảm bảo notebook chạy xuyên suốt từ đầu đến cuối
   - Cập nhật bản dịch nếu chỉnh sửa nội dung tiếng Anh
4. **Thay đổi ứng dụng câu đố:** Chạy `npm run lint` trước khi commit

### Đóng góp bản dịch

- Bản dịch được tự động hóa qua GitHub Actions bằng co-op-translator
- Đặt bản dịch thủ công trong `translations/<language-code>/`
- Bản dịch ứng dụng câu đố trong `etc/quiz-app/src/assets/translations/`
- Các ngôn ngữ được hỗ trợ: hơn 40 ngôn ngữ (xem README để biết danh sách đầy đủ)

### Các lĩnh vực đóng góp hiện tại

Xem `etc/CONTRIBUTING.md` để biết nhu cầu hiện tại:
- Các phần về Học tăng cường sâu
- Cải tiến phát hiện đối tượng
- Ví dụ về nhận dạng thực thể có tên
- Mẫu huấn luyện nhúng tùy chỉnh

## Cấu hình môi trường

### Các phần phụ thuộc bắt buộc

```bash
# Core Python packages (from requirements.txt)
tensorflow==2.17.0
torch (via conda)
torchvision (via conda)
keras==3.5.0
opencv (via conda)
scikit-learn
numpy==1.26
pandas==2.2.2
matplotlib==3.9
jupyter
```

### Biến môi trường

Không cần biến môi trường đặc biệt để sử dụng cơ bản.

Đối với triển khai Azure (ứng dụng câu đố):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (được Azure thiết lập tự động)

## Gỡ lỗi và khắc phục sự cố

### Các sự cố thường gặp

**Sự cố:** Không tạo được môi trường conda
- **Giải pháp:** Trước tiên, hãy cập nhật conda: `conda update conda -y`
- Đảm bảo có đủ dung lượng đĩa (Khuyến nghị 50GB)

**Sự cố:** Không tìm thấy kernel Jupyter
- **Giải pháp:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Sự cố:** Không phát hiện GPU trong notebook
- **Giải pháp:** 
  - Xác minh cài đặt CUDA: `nvidia-smi`
  - Kiểm tra GPU của PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - Kiểm tra GPU của TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Sự cố:** Ứng dụng câu đố không khởi động được
- **Giải pháp:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Sự cố:** Binder hết thời gian chờ hoặc chặn tải xuống
- **Giải pháp:** Sử dụng GitHub Codespaces hoặc thiết lập cục bộ để truy cập tài nguyên tốt hơn

### Sự cố bộ nhớ

Một số bài học cần lượng RAM đáng kể (Khuyến nghị từ 8GB trở lên):
- Sử dụng máy ảo đám mây cho các bài học cần nhiều tài nguyên
- Đóng các ứng dụng khác khi huấn luyện mô hình
- Giảm kích thước lô trong notebook nếu hết bộ nhớ

## Ghi chú bổ sung

### Dành cho giảng viên khóa học

- Xem `lessons/0-course-setup/for-teachers.md` để biết hướng dẫn giảng dạy
- Các bài học có thể học độc lập và được giảng dạy theo trình tự hoặc chọn riêng lẻ
- Thời lượng dự kiến: 12 tuần, mỗi tuần 2 bài học

### Tài nguyên đám mây

- **Azure for Students:** Sinh viên có thể nhận tín dụng miễn phí
- **Microsoft Learn:** Các lộ trình học bổ trợ được liên kết xuyên suốt
- **Binder:** Miễn phí nhưng tài nguyên hạn chế và có một số hạn chế về mạng

### Các lựa chọn thực thi mã

1. **Cục bộ (Được khuyến nghị):** Toàn quyền kiểm soát, hiệu năng tốt nhất, hỗ trợ GPU
2. **GitHub Codespaces:** VS Code trên đám mây, phù hợp để truy cập nhanh
3. **Binder:** Jupyter chạy trên trình duyệt, miễn phí nhưng có giới hạn
4. **Azure ML Notebooks:** Lựa chọn dành cho doanh nghiệp với hỗ trợ GPU
5. **Google Colab:** Tải từng notebook lên, có gói GPU miễn phí

### Làm việc với notebook

- Notebook được thiết kế để chạy từng ô một nhằm phục vụ việc học
- Nhiều notebook sẽ tải bộ dữ liệu xuống trong lần chạy đầu tiên (có thể mất thời gian)
- Một số mô hình cần GPU để thời gian huấn luyện ở mức hợp lý
- Có thể dùng mô hình đã huấn luyện trước để giảm yêu cầu tính toán

### Các cân nhắc về hiệu năng

- Các bài học thị giác máy tính về sau (CNN, GAN) được hưởng lợi từ GPU
- Các bài học NLP về transformer có thể cần lượng RAM đáng kể
- Huấn luyện từ đầu mang tính giáo dục nhưng tốn thời gian
- Các ví dụ về học chuyển giao giúp giảm thiểu thời gian huấn luyện

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->