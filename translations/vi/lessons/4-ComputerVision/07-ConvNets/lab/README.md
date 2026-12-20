# Phân loại khuôn mặt thú cưng

Bài tập thực hành từ [Chương trình AI dành cho người mới bắt đầu](https://github.com/microsoft/ai-for-beginners).

## Nhiệm vụ

Hãy tưởng tượng bạn cần phát triển một ứng dụng cho nhà trẻ thú cưng để lập danh mục tất cả thú cưng. Một tính năng tuyệt vời của ứng dụng như vậy là tự động nhận diện giống loài từ ảnh. Có thể thực hiện việc này hiệu quả bằng mạng nơ-ron.

Bạn cần huấn luyện một mạng nơ-ron tích chập để phân loại các giống mèo và chó khác nhau bằng **Pet Faces** dữ liệu.

## Bộ dữ liệu

Chúng ta sẽ sử dụng [Bộ dữ liệu thú cưng Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/), bao gồm hình ảnh của 37 giống chó và mèo khác nhau.

![Bộ dữ liệu chúng ta sẽ sử dụng](../../../../../../translated_images/vi/data.50b2a9d5484bdbf0.webp)

Để tải bộ dữ liệu xuống, hãy dùng đoạn mã sau:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Lưu ý:** Các ảnh trong Bộ dữ liệu thú cưng Oxford-IIIT được sắp xếp theo tên tệp (ví dụ: `Abyssinian_1.jpg`, `Bengal_2.jpg`). Notebook có kèm mã để sắp xếp các ảnh này vào các thư mục con riêng theo từng giống, giúp việc phân loại dễ dàng hơn.

## Bắt đầu với Notebook

Bắt đầu bài thực hành bằng cách mở [PetFaces.ipynb](PetFaces.ipynb)

## Tổng kết

Bạn đã giải quyết một bài toán phân loại hình ảnh tương đối phức tạp từ đầu! Có khá nhiều lớp, nhưng bạn vẫn đạt được độ chính xác hợp lý! Việc đo độ chính xác top-k cũng hợp lý, vì có thể dễ nhầm lẫn một số lớp không có khác biệt rõ ràng ngay cả với con người.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->