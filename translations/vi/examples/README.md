# Ví dụ AI dành cho người mới bắt đầu

Chào mừng! Thư mục này chứa các ví dụ đơn giản, độc lập để giúp bạn bắt đầu với AI và học máy. Mỗi ví dụ được thiết kế thân thiện với người mới bắt đầu, kèm theo chú thích chi tiết và giải thích từng bước.

## 📚 Tổng quan về các ví dụ

| Ví dụ | Mô tả | Độ khó | Điều kiện tiên quyết |
|---------|-------------|------------|---------------|
| [Chào thế giới AI](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | Chương trình AI đầu tiên của bạn – nhận dạng mẫu đơn giản | ⭐ Người mới bắt đầu | Kiến thức cơ bản về Python |
| [Mạng nơ-ron đơn giản](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | Tự xây dựng một mạng nơ-ron từ đầu | ⭐⭐ Mới bắt đầu+ | Python, toán cơ bản |
| [Bộ phân loại hình ảnh](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | Phân loại hình ảnh bằng mô hình đã được huấn luyện trước | ⭐⭐ Mới bắt đầu+ | Python, numpy |
| [Cảm xúc văn bản](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | Phân tích cảm xúc trong văn bản (tích cực/tiêu cực) | ⭐⭐ Mới bắt đầu+ | Python |

## 🚀 Bắt đầu

### Điều kiện tiên quyết

Đảm bảo bạn đã cài đặt Python (khuyến nghị phiên bản 3.8 trở lên). Cài đặt các gói cần thiết:

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

Hoặc sử dụng môi trường conda từ chương trình học chính:

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### Chạy các ví dụ

**Đối với tập lệnh Python (tệp .py):**
```bash
python 01-hello-ai-world.py
```

**Đối với sổ tay Jupyter (tệp .ipynb):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 Lộ trình học tập

Chúng tôi khuyên bạn nên làm theo thứ tự các ví dụ:

1. **Bắt đầu với "Chào thế giới AI"** - Tìm hiểu những kiến thức cơ bản về nhận dạng mẫu
2. **Xây dựng một mạng nơ-ron đơn giản** - Tìm hiểu cách mạng nơ-ron hoạt động
3. **Thử bộ phân loại hình ảnh** - Xem AI hoạt động với hình ảnh thực tế
4. **Phân tích cảm xúc văn bản** - Khám phá xử lý ngôn ngữ tự nhiên

## 💡 Mẹo dành cho người mới bắt đầu

- **Đọc kỹ các chú thích trong mã** - Chúng giải thích chức năng của từng dòng
- **Hãy thử nghiệm!** - Thử thay đổi các giá trị và xem điều gì xảy ra
- **Đừng lo nếu bạn chưa hiểu mọi thứ** - Việc học cần có thời gian
- **Đặt câu hỏi** - Hãy sử dụng [Diễn đàn thảo luận](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 Các bước tiếp theo

Sau khi hoàn thành các ví dụ này, hãy khám phá toàn bộ chương trình học:
- [Giới thiệu về AI](../lessons/1-Intro/README.md)
- [Mạng nơ-ron](../lessons/3-NeuralNetworks/README.md)
- [Thị giác máy tính](../lessons/4-ComputerVision/README.md)
- [Xử lý ngôn ngữ tự nhiên](../lessons/5-NLP/README.md)

## 🤝 Đóng góp

Thấy những ví dụ này hữu ích? Hãy giúp chúng tôi cải thiện chúng:
- Báo cáo vấn đề hoặc đề xuất cải tiến
- Bổ sung thêm ví dụ cho người mới bắt đầu
- Cải thiện tài liệu và chú thích

---

*Hãy nhớ: Mọi chuyên gia đều từng là người mới bắt đầu. Chúc bạn học tập vui vẻ! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->