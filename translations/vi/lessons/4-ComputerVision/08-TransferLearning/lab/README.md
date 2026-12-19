# Phân loại thú cưng Oxford bằng học chuyển giao

Bài tập thực hành từ [Chương trình học AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Nhiệm vụ

Hãy tưởng tượng bạn cần phát triển một ứng dụng cho cơ sở chăm sóc thú cưng để lập danh mục tất cả thú cưng. Một tính năng tuyệt vời của ứng dụng này là tự động nhận diện giống thú cưng từ ảnh. Trong bài tập này, chúng ta sẽ dùng học chuyển giao để phân loại hình ảnh thú cưng ngoài đời thực từ [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) bộ dữ liệu thú cưng.

## Bộ dữ liệu

Chúng ta sẽ dùng bộ dữ liệu [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) về thú cưng bản gốc, trong đó có 37 giống chó và mèo khác nhau.

Để tải bộ dữ liệu xuống, hãy dùng đoạn mã này:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Bắt đầu Notebook

Bắt đầu bài thực hành bằng cách mở [OxfordPets.ipynb](OxfordPets.ipynb)

## Điểm cần nhớ

Học chuyển giao và các mạng đã được huấn luyện trước cho phép chúng ta giải quyết tương đối dễ dàng các bài toán phân loại hình ảnh trong thế giới thực. Tuy nhiên, các mạng đã được huấn luyện trước hoạt động hiệu quả với những hình ảnh cùng loại, và nếu chúng ta bắt đầu phân loại những hình ảnh rất khác biệt ((ví dụ: hình ảnh y tế)), nhiều khả năng chúng ta sẽ nhận được kết quả kém hơn nhiều.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->