# Giới thiệu về Thị giác máy tính

[Thị giác máy tính](https://wikipedia.org/wiki/Computer_vision) là một lĩnh vực nhằm giúp máy tính hiểu sâu các hình ảnh kỹ thuật số. Đây là một định nghĩa khá rộng, bởi vì *hiểu* có thể mang nhiều ý nghĩa khác nhau, bao gồm tìm một đối tượng trong ảnh (**phát hiện đối tượng**)hiểu những gì đang diễn ra (**phát hiện sự kiện**)mô tả một hình ảnh bằng văn bản hoặc tái tạo một cảnh dưới dạng 3D. Ngoài ra còn có các tác vụ đặc biệt liên quan đến hình ảnh con người: ước tính tuổi và cảm xúc, phát hiện và nhận dạng khuôn mặt, ước tính tư thế 3D, cùng một số tác vụ khác.

## [Bài kiểm tra trước bài học](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Một trong những tác vụ đơn giản nhất của thị giác máy tính là **phân loại hình ảnh**.

Thị giác máy tính thường được xem là một nhánh của AI. Ngày nay, hầu hết các tác vụ thị giác máy tính đều được giải quyết bằng mạng nơ-ron. Chúng ta sẽ tìm hiểu thêm về loại mạng nơ-ron đặc biệt được dùng cho thị giác máy tính, [mạng nơ-ron tích chập](../07-ConvNets/README.md)trong suốt phần này.

Tuy nhiên, trước khi đưa ảnh vào mạng nơ-ron, trong nhiều trường hợp, việc sử dụng một số kỹ thuật thuật toán để cải thiện ảnh là hợp lý.

Có một số thư viện Python dùng để xử lý ảnh:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** có thể được dùng để đọc/và ghi các định dạng ảnh khác nhau. Thư viện này cũng hỗ trợ ffmpeg, một công cụ hữu ích để chuyển đổi các khung hình video thành ảnh.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (còn được gọi là PIL) mạnh mẽ hơn một chút, đồng thời hỗ trợ một số thao tác chỉnh sửa ảnh như biến dạng, điều chỉnh bảng màu và nhiều thao tác khác.
* **[OpenCV](https://opencv.org/)** là một thư viện xử lý ảnh mạnh mẽ được viết bằng C++, đã trở thành *trên thực tế* tiêu chuẩn trong xử lý ảnh. Thư viện này có giao diện Python thuận tiện.
* **[dlib](http://dlib.net/)** là một thư viện C++ triển khai nhiều thuật toán học máy, bao gồm một số thuật toán Thị giác máy tính. Thư viện này cũng có giao diện Python và có thể được dùng cho những tác vụ khó như phát hiện khuôn mặt và các điểm mốc trên khuôn mặt.

## OpenCV

[OpenCV](https://opencv.org/) được xem là *tiêu chuẩn trên thực tế* trong xử lý ảnh. Thư viện này chứa nhiều thuật toán hữu ích được triển khai bằng C++. Bạn cũng có thể gọi OpenCV từ Python.

Một nơi hay để học OpenCV là [khóa học Learn OpenCV này](https://learnopencv.com/getting-started-with-opencv/). Trong chương trình học của chúng ta, mục tiêu không phải là học OpenCV mà là giới thiệu một số ví dụ về cách thức và thời điểm có thể sử dụng thư viện này.

### Tải ảnh

Ảnh trong Python có thể được biểu diễn thuận tiện bằng các mảng NumPy. Ví dụ, ảnh xám có kích thước 320x200 pixel sẽ được lưu trong một mảng 200x320, còn ảnh màu có cùng kích thước sẽ có hình dạng 200x320x3 (cho 3 kênh màu). Để tải ảnh, bạn có thể dùng đoạn mã sau:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Theo truyền thống, OpenCV sử dụng BGR (Xanh lam-Xanh lục-Đỏ) để mã hóa ảnh màu, trong khi các công cụ Python khác sử dụng RGB truyền thống hơn (Đỏ-Xanh lục-Xanh lam). Để ảnh hiển thị đúng, bạn cần chuyển ảnh sang không gian màu RGB, bằng cách hoán đổi các chiều trong mảng NumPy hoặc gọi một hàm OpenCV:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Cùng một `cvtColor` hàm có thể được dùng để thực hiện các phép chuyển đổi không gian màu khác, chẳng hạn như chuyển ảnh sang ảnh xám hoặc sang không gian màu HSV (Sắc độ-Độ bão hòa-Giá trị) .

Bạn cũng có thể dùng OpenCV để tải video theo từng khung hình — ví dụ được trình bày trong bài tập [Sổ tay OpenCV](OpenCV.ipynb).

### Xử lý ảnh

Trước khi đưa ảnh vào mạng nơ-ron, bạn có thể muốn thực hiện một số bước tiền xử lý. OpenCV có thể làm được nhiều việc, bao gồm:

* **Thay đổi kích thước** ảnh bằng cách sử dụng `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Làm mờ** ảnh bằng cách sử dụng `im = cv2.medianBlur(im,3)` hoặc `im = cv2.GaussianBlur(im, (3,3), 0)`
* Có thể thay đổi **độ sáng và độ tương phản** của ảnh bằng cách thao tác trên mảng NumPy, như được mô tả [trong ghi chú trên Stackoverflow](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Sử dụng [phép đặt ngưỡng](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) bằng cách gọi `cv2.threshold`/`cv2.adaptiveThreshold` các hàm, thường được ưu tiên hơn việc điều chỉnh độ sáng hoặc độ tương phản.
* Áp dụng các [phép biến đổi](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) cho ảnh:
    - **[Các phép biến đổi affine](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** có thể hữu ích nếu bạn cần kết hợp phép xoay, thay đổi kích thước và làm xiên ảnh, đồng thời biết vị trí nguồn và đích của ba điểm trong ảnh. Phép biến đổi affine giữ cho các đường thẳng song song vẫn song song.
    - **[Các phép biến đổi phối cảnh](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** có thể hữu ích khi bạn biết vị trí nguồn và đích của 4 điểm trong ảnh. Ví dụ, nếu bạn chụp ảnh một tài liệu hình chữ nhật bằng camera điện thoại thông minh từ một góc nào đó và muốn tạo ra một ảnh hình chữ nhật của chính tài liệu đó.
* Tìm hiểu chuyển động bên trong ảnh bằng cách sử dụng **[luồng quang học](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Ví dụ về việc sử dụng Thị giác máy tính

Trong [Sổ tay OpenCV](OpenCV.ipynb), chúng tôi đưa ra một số ví dụ về cách sử dụng thị giác máy tính để thực hiện các tác vụ cụ thể:

* **Tiền xử lý ảnh chụp một cuốn sách chữ nổi Braille**. Chúng ta tập trung vào cách sử dụng phép đặt ngưỡng, phát hiện đặc trưng, biến đổi phối cảnh và các thao tác trên NumPy để tách từng ký hiệu Braille riêng lẻ, rồi đưa chúng vào mạng nơ-ron để phân loại.

![Ảnh Braille](../../../../../translated_images/vi/braille.341962ff76b1bd70.webp) | ![Ảnh Braille sau tiền xử lý](../../../../../translated_images/vi/braille-result.46530fea020b03c7.webp) | ![Các ký hiệu Braille](../../../../../translated_images/vi/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Hình ảnh từ [OpenCV.ipynb](OpenCV.ipynb)

* **Phát hiện chuyển động trong video bằng hiệu số khung hình**. Nếu camera cố định, các khung hình thu được từ camera sẽ khá giống nhau. Vì các khung hình được biểu diễn dưới dạng mảng, chỉ cần lấy hiệu hai mảng của hai khung hình liên tiếp là ta sẽ có độ chênh lệch pixel; độ chênh lệch này sẽ thấp ở các khung hình tĩnh và tăng lên khi có chuyển động đáng kể trong ảnh.

![Hình ảnh các khung hình video và hiệu số khung hình](../../../../../translated_images/vi/frame-difference.706f805491a0883c.webp)

> Hình ảnh từ [OpenCV.ipynb](OpenCV.ipynb)

* **Phát hiện chuyển động bằng Luồng quang học**. [Luồng quang học](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) cho phép chúng ta hiểu cách các pixel riêng lẻ di chuyển giữa các khung hình video. Có hai loại luồng quang học:

   - **Luồng quang học dày đặc** tính toán trường vector cho biết mỗi pixel đang di chuyển đến đâu
   - **Luồng quang học thưa** dựa trên việc chọn một số đặc trưng riêng biệt trong ảnh (ví dụ: các cạnh)và dựng quỹ đạo của chúng từ khung hình này sang khung hình khác.

![Hình ảnh về luồng quang học](../../../../../translated_images/vi/optical.1f4a94464579a83a.webp)

> Hình ảnh từ [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Sổ tay ví dụ: OpenCV [Trải nghiệm OpenCV thực tế](OpenCV.ipynb)

Hãy thử nghiệm với OpenCV bằng cách khám phá [Sổ tay OpenCV](OpenCV.ipynb)

## Kết luận

Đôi khi, những tác vụ tương đối phức tạp như phát hiện chuyển động hoặc phát hiện đầu ngón tay có thể được giải quyết hoàn toàn bằng thị giác máy tính. Vì vậy, việc nắm rõ các kỹ thuật cơ bản của thị giác máy tính và khả năng của những thư viện như OpenCV là rất hữu ích.

## 🚀 Thử thách

Xem [video này](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) trong chương trình AI Show để tìm hiểu về dự án Cortic Tigers và cách họ xây dựng một giải pháp dựa trên khối lệnh nhằm phổ biến các tác vụ thị giác máy tính thông qua robot. Hãy tìm hiểu về các dự án tương tự khác giúp người mới bắt đầu tiếp cận lĩnh vực này.

## [Bài kiểm tra sau bài học](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Ôn tập & Tự học

Đọc thêm về luồng quang học [trong hướng dẫn tuyệt vời này](https://learnopencv.com/optical-flow-in-opencv/).

## [Bài tập](lab/README.md)

Trong bài thực hành này, bạn sẽ quay một video với các cử chỉ đơn giản và mục tiêu là trích xuất các chuyển động lên/xuống/sang trái/sang phải

<img src="../../../../../translated_images/vi/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->