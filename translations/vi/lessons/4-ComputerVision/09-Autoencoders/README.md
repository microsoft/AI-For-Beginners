# Autoencoder

Khi huấn luyện CNN, một trong những vấn đề là chúng ta cần rất nhiều dữ liệu được gán nhãn. Trong trường hợp phân loại hình ảnh, chúng ta cần chia hình ảnh thành các lớp khác nhau, việc này đòi hỏi nhiều công sức thủ công.

## [Câu đố trước bài học](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Tuy nhiên, chúng ta có thể muốn sử dụng dữ liệu thô (chưa được gán nhãn) để huấn luyện các bộ trích xuất đặc trưng CNN; phương pháp này được gọi là **học tự giám sát**. Thay vì dùng nhãn, chúng ta sẽ dùng hình ảnh huấn luyện làm cả đầu vào lẫn đầu ra của mạng. Ý tưởng chính của **autoencoder** là chúng ta sẽ có một **mạng bộ mã hóa** chuyển hình ảnh đầu vào thành một **không gian tiềm ẩn** (thường chỉ là một vectơ có kích thước nhỏ hơn), sau đó **mạng bộ giải mã**, có nhiệm vụ tái tạo hình ảnh ban đầu.

> ✅ Một [autoencoder](https://wikipedia.org/wiki/Autoencoder) là “một loại mạng nơ-ron nhân tạo được dùng để học cách mã hóa hiệu quả dữ liệu chưa được gán nhãn.”

Vì chúng ta huấn luyện autoencoder để nắm bắt càng nhiều thông tin từ hình ảnh gốc càng tốt nhằm tái tạo chính xác, mạng sẽ tìm cách xác định **phép nhúng** tốt nhất của các hình ảnh đầu vào để nắm bắt ý nghĩa.

![Sơ đồ AutoEncoder](../../../../../translated_images/vi/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Hình ảnh từ [blog Keras](https://blog.keras.io/building-autoencoders-in-keras.html)

## Các tình huống sử dụng Autoencoder

Mặc dù việc tái tạo hình ảnh gốc có vẻ không hữu ích nếu xét riêng, nhưng có một số tình huống mà autoencoder đặc biệt hữu ích:

* **Giảm số chiều của hình ảnh để trực quan hóa** hoặc **huấn luyện các phép nhúng hình ảnh**. Thông thường, autoencoder cho kết quả tốt hơn PCA vì chúng xét đến đặc tính không gian của hình ảnh và các đặc trưng phân cấp.
* **Khử nhiễu**, tức là loại bỏ nhiễu khỏi hình ảnh. Vì nhiễu chứa nhiều thông tin vô ích, autoencoder không thể mã hóa tất cả trong không gian tiềm ẩn tương đối nhỏ, do đó nó chỉ nắm bắt những phần quan trọng của hình ảnh. Khi huấn luyện mô hình khử nhiễu, chúng ta bắt đầu bằng hình ảnh gốc và dùng hình ảnh đã được thêm nhiễu nhân tạo làm đầu vào cho autoencoder.
* **Siêu phân giải**, tăng độ phân giải hình ảnh. Chúng ta bắt đầu bằng hình ảnh có độ phân giải cao và dùng hình ảnh có độ phân giải thấp hơn làm đầu vào cho autoencoder.
* **Mô hình sinh**. Sau khi huấn luyện autoencoder, có thể dùng phần bộ giải mã để tạo các đối tượng mới từ những vectơ tiềm ẩn ngẫu nhiên.

## Autoencoder biến phân (VAE)

Các autoencoder truyền thống tìm cách giảm số chiều của dữ liệu đầu vào bằng cách xác định những đặc trưng quan trọng của hình ảnh đầu vào. Tuy nhiên, các vectơ tiềm ẩn thường không có nhiều ý nghĩa. Nói cách khác, lấy tập dữ liệu MNIST làm ví dụ, không dễ xác định chữ số nào tương ứng với các vectơ tiềm ẩn khác nhau, vì các vectơ tiềm ẩn gần nhau chưa chắc tương ứng với cùng một chữ số.

Mặt khác, để huấn luyện *các mô hình* sinh, việc hiểu được không gian tiềm ẩn sẽ hữu ích hơn. Ý tưởng này dẫn đến **autoencoder biến phân** (VAE).

VAE là autoencoder học cách dự đoán *phân phối thống kê* của các tham số tiềm ẩn, còn gọi là **phân phối tiềm ẩn**. Ví dụ, chúng ta có thể muốn các vectơ tiềm ẩn tuân theo phân phối chuẩn với trung bình z<sub>mean</sub> và độ lệch chuẩn z<sub>sigma</sub> (trong đó cả trung bình lẫn độ lệch chuẩn đều là các vectơ có số chiều d). Bộ mã hóa trong VAE học cách dự đoán các tham số này, sau đó bộ giải mã lấy một vectơ ngẫu nhiên từ phân phối đó để tái tạo đối tượng.

Tóm lại:

 * Từ vectơ đầu vào, chúng ta dự đoán `z_mean` và `z_log_sigma` (thay vì dự đoán chính độ lệch chuẩn, chúng ta dự đoán logarit của nó)
 * Chúng ta lấy mẫu một vectơ `sample` từ phân phối N(z<sub>mean</sub>,exp(z<sub>log\_sigma</sub>))
 * Bộ giải mã cố gắng giải mã hình ảnh gốc bằng cách dùng `sample` làm vectơ đầu vào

 <img src="../../../../../translated_images/vi/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Hình ảnh từ [bài đăng trên blog này](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) của Isaak Dykeman

Autoencoder biến phân sử dụng hàm mất mát phức tạp gồm hai phần:

* **Mất mát tái tạo** là hàm mất mát cho biết hình ảnh được tái tạo gần với hình ảnh mục tiêu đến mức nào (có thể là Sai số bình phương trung bình, hay MSE). Đây là cùng hàm mất mát được dùng trong autoencoder thông thường.
* **Mất mát KL**, đảm bảo các phân phối của biến tiềm ẩn luôn gần với phân phối chuẩn. Phương pháp này dựa trên khái niệm [độ phân kỳ Kullback-Leibler](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) — một thước đo để ước tính mức độ giống nhau giữa hai phân phối thống kê.

Một ưu điểm quan trọng của VAE là chúng cho phép chúng ta tạo hình ảnh mới tương đối dễ dàng, vì chúng ta biết nên lấy mẫu vectơ tiềm ẩn từ phân phối nào. Ví dụ, nếu huấn luyện VAE với vectơ tiềm ẩn 2D trên MNIST, chúng ta có thể thay đổi các thành phần của vectơ tiềm ẩn để tạo ra những chữ số khác nhau:

<img alt="vaemnist" src="../../../../../translated_images/vi/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Hình ảnh của [Dmitry Soshnikov](http://soshnikov.com)

Hãy quan sát cách các hình ảnh hòa trộn vào nhau khi chúng ta bắt đầu lấy các vectơ tiềm ẩn từ những vùng khác nhau của không gian tham số tiềm ẩn. Chúng ta cũng có thể trực quan hóa không gian này trong 2D:

<img alt="vaemnist cluster" src="../../../../../translated_images/vi/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Hình ảnh của [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Bài tập: Autoencoder

Tìm hiểu thêm về autoencoder trong các notebook tương ứng sau:

* [Autoencoder trong TensorFlow](AutoencodersTF.ipynb)
* [Autoencoder trong PyTorch](AutoEncodersPyTorch.ipynb)

Phần VAE trong notebook TensorFlow sử dụng các API chế độ đồ thị cũ và không tương thích với Keras 3. Để xem cách triển khai hiện hành, hãy dùng [ví dụ VAE của Keras](https://keras.io/examples/generative/vae/).

## Các đặc tính của Autoencoder

* **Phụ thuộc vào dữ liệu** — chúng chỉ hoạt động tốt với loại hình ảnh mà chúng được huấn luyện. Ví dụ, nếu huấn luyện một mạng siêu phân giải trên ảnh hoa, mạng sẽ không hoạt động tốt với ảnh chân dung. Điều này là do mạng có thể tạo ra hình ảnh độ phân giải cao hơn bằng cách lấy các chi tiết tinh tế từ những đặc trưng đã học được từ tập dữ liệu huấn luyện.
* **Mất mát** — hình ảnh được tái tạo không giống hệt hình ảnh gốc. Đặc tính của sự mất mát được xác định bởi *hàm mất mát* được dùng trong quá trình huấn luyện
* Hoạt động với **dữ liệu chưa được gán nhãn**

## [Câu đố sau bài học](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Kết luận

Trong bài học này, bạn đã tìm hiểu về nhiều loại autoencoder khác nhau mà các nhà nghiên cứu AI có thể sử dụng. Bạn đã học cách xây dựng chúng và dùng chúng để tái tạo hình ảnh. Bạn cũng đã tìm hiểu về VAE và cách dùng nó để tạo hình ảnh mới.

## 🚀 Thử thách

Trong bài học này, bạn đã tìm hiểu cách dùng autoencoder cho hình ảnh. Tuy nhiên, chúng cũng có thể được dùng cho âm nhạc! Hãy xem dự án Magenta [MusicVAE](https://magenta.tensorflow.org/music-vae) — dự án sử dụng autoencoder để học cách tái tạo âm nhạc. Hãy thực hiện một số [thử nghiệm](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) với thư viện này để xem bạn có thể tạo ra những gì.

## [Câu đố sau bài học](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Ôn tập và tự học

Để tham khảo, hãy đọc thêm về autoencoder trong các tài liệu sau:

* [Xây dựng Autoencoder trong Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Bài đăng trên blog NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Giải thích về Autoencoder biến phân](https://kvfrans.com/variational-autoencoders-explained/)
* [Autoencoder biến phân có điều kiện](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Bài tập

Ở cuối [notebook này dùng TensorFlow](AutoencodersTF.ipynb), bạn sẽ tìm thấy một “nhiệm vụ” — hãy dùng nhiệm vụ đó làm bài tập.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->