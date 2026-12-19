# Mạng đa phương thức

Sau thành công của các mô hình transformer trong việc giải quyết các tác vụ NLP, những kiến trúc tương tự đã được áp dụng vào thị giác máy tính. Các mô hình đa phương thức kết hợp nhiều loại dữ liệu khác nhau, chẳng hạn như hình ảnh và văn bản. Bài học này giới thiệu CLIP, mô hình ghép hình ảnh với văn bản, sau đó là các mô hình tạo hình ảnh từ văn bản: DALL·E (một mô hình đã ngừng hoạt động, được giữ lại để tham khảo lịch sử) và các mô hình chuyển văn bản thành hình ảnh được lưu trữ đã thay thế nó.

## Tiền huấn luyện tương phản ngôn ngữ-hình ảnh (CLIP)

Ý tưởng chính của CLIP là có thể so sánh lời nhắc văn bản với một hình ảnh và xác định mức độ hình ảnh phù hợp với lời nhắc đó.

![CLIP sử dụng bộ mã hóa hình ảnh và văn bản riêng biệt để so sánh các biểu diễn theo cặp](../../../../../translated_images/vi/clip-arch.b3dbf20b4e8ed8be.webp)

> *Hình ảnh từ [bài đăng trên blog CLIP của OpenAI](https://openai.com/index/clip/)*

Mô hình được huấn luyện trên các hình ảnh lấy từ Internet cùng chú thích của chúng. Với mỗi lô, ta lấy N cặp (hình ảnh, văn bản), rồi chuyển chúng thành các biểu diễn vectơ I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Sau đó, các biểu diễn này được ghép nối với nhau. Hàm mất mát được xác định để tối đa hóa độ tương đồng cosine giữa các vectơ tương ứng với một cặp (ví dụ: I<sub>i</sub> và T<sub>i</sub>), đồng thời giảm độ tương đồng cosine giữa mọi cặp còn lại. Đó là lý do phương pháp này được gọi là **đối sánh tương phản**.

Có thể tải mô hình và thư viện CLIP từ [kho GitHub của OpenAI](https://github.com/openai/CLIP). Phương pháp này được mô tả trong [bài đăng trên blog CLIP của OpenAI](https://openai.com/index/clip/), và chi tiết hơn trong bài báo [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf).

Sau khi mô hình này được tiền huấn luyện, ta có thể đưa hình ảnh và lời nhắc văn bản vào để nhận điểm tương đồng. Áp dụng softmax lên các điểm số sẽ tạo ra giá trị tương đối cho những ứng viên được cung cấp, chứ không phải xác suất đã hiệu chuẩn cho biết một mô tả có đúng hay không. Điểm số và dự đoán phụ thuộc vào lời nhắc và các phương án thay thế được chọn. CLIP có thể được dùng cho một số tác vụ:

**Phân loại hình ảnh**

Giả sử ta cần phân loại hình ảnh thành mèo, chó và người. Trong trường hợp này, ta có thể đưa cho mô hình một hình ảnh cùng một loạt lời nhắc văn bản: "*ảnh một con mèo*", "*ảnh một con chó*", "*ảnh một người*". Chọn lời nhắc có điểm tương đồng cao nhất, đồng thời lưu ý rằng mô tả chính xác có thể không nằm trong các lựa chọn.

![Sơ đồ CLIP tương tự: mỗi hình ảnh được chấm điểm với mọi lời nhắc văn bản trong một lưới; việc phân loại chọn điểm cao nhất trong hàng của một hình ảnh](../../../../../translated_images/vi/clip-class.3af42ef0b2b19369.webp)

> *Hình ảnh từ [bài đăng trên blog CLIP của OpenAI](https://openai.com/index/clip/)*

**Tìm kiếm hình ảnh bằng văn bản**

Ta cũng có thể làm ngược lại. Nếu có một bộ sưu tập hình ảnh, ta có thể đưa bộ sưu tập đó cùng một lời nhắc văn bản vào mô hình — kết quả sẽ là hình ảnh giống với lời nhắc nhất.

## ✍️ Ví dụ: [Sử dụng CLIP để phân loại và tìm kiếm hình ảnh](Clip.ipynb)

Mở sổ tay [Clip.ipynb](Clip.ipynb) để xem CLIP hoạt động.

## Tạo hình ảnh bằng VQGAN+CLIP

CLIP cũng có thể được dùng để **tạo hình ảnh** từ lời nhắc văn bản. Để làm được việc này, ta cần một **mô hình tạo sinh** có thể tạo hình ảnh dựa trên đầu vào vectơ. Một trong những mô hình như vậy có tên là [VQGAN](https://compvis.github.io/taming-transformers/) (GAN lượng tử hóa vectơ).

Phương pháp VQGAN kết hợp bộ mã hóa và giải mã hình ảnh tích chập với một **bảng mã**, được học, gồm tập hợp các phần hình ảnh có thể tái sử dụng. Trong quá trình huấn luyện, một **bộ phân biệt** dựa trên các mảnh ảnh giúp bộ giải mã tạo ra chi tiết chân thực. Bộ phân biệt là mạng lưới đánh giá xem mỗi mảnh ảnh có trông thật hay không. Sau đó, một transformer tự hồi quy học cách dự đoán các chuỗi mục trong bảng mã; đây là cách nghiên cứu ban đầu tạo ra hình ảnh mới. Quá trình tối ưu hóa riêng có hướng dẫn từ CLIP có thể sử dụng bộ giải mã mà không cần lấy mẫu từ transformer đó.

Tìm hiểu thêm về VQGAN trên [trang web Taming Transformers](https://compvis.github.io/taming-transformers/) .

Cả VQGAN lẫn GAN thông thường đều không đảm bảo tạo ra hình ảnh mạch lạc với mọi đầu vào. Hướng dẫn từ CLIP giúp điều hướng quá trình tạo hình ảnh theo mô tả văn bản, nhưng không đảm bảo kết quả sẽ khớp với mô tả.

![Mô hình tạo sinh tạo ra hình ảnh để CLIP so sánh với lời nhắc văn bản; kết quả so sánh định hướng quá trình tối ưu hóa](../../../../../translated_images/vi/vqgan.5027fe05051dfa31.webp)

Để tạo hình ảnh tương ứng với lời nhắc văn bản, ta bắt đầu bằng một vectơ mã hóa ngẫu nhiên, rồi đưa vectơ này qua VQGAN để tạo hình ảnh. Sau đó, CLIP được dùng để tính hàm mất mát cho biết hình ảnh khớp với lời nhắc văn bản đến mức nào. Mục tiêu là giảm thiểu hàm mất mát này bằng cách sử dụng lan truyền ngược để điều chỉnh các tham số của vectơ đầu vào.

Một thư viện triển khai VQGAN+CLIP có tên là [Pixray](https://github.com/pixray/pixray). Nhánh chính của thư viện này chưa thay đổi kể từ năm 2022, vì vậy hãy xem đây là ví dụ lịch sử thay vì công cụ để bắt đầu sử dụng.

![Hình ảnh do Pixray tạo](../../../../../translated_images/vi/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Hình ảnh do Pixray tạo](../../../../../translated_images/vi/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Hình ảnh do Pixray tạo](../../../../../translated_images/vi/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Hình ảnh được tạo từ lời nhắc *chân dung màu nước cận cảnh của một giáo viên văn học nam trẻ tuổi cầm sách* | Hình ảnh được tạo từ lời nhắc *chân dung sơn dầu cận cảnh của một giáo viên khoa học máy tính nữ trẻ tuổi bên máy tính* | Hình ảnh được tạo từ lời nhắc *chân dung sơn dầu cận cảnh của một giáo viên toán nam lớn tuổi trước bảng đen*

> Hình ảnh từ bộ sưu tập **Giáo viên nhân tạo** của [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (đã ngừng hoạt động) và những mô hình thay thế nó

DALL·E là dòng mô hình chuyển văn bản thành hình ảnh đầu tiên của OpenAI được biết đến rộng rãi. Mô hình này đã **ngừng hoạt động**, nên hiện nay bạn không thể chạy nó. Tuy vậy, vẫn đáng tìm hiểu về nó như một dấu mốc lịch sử, vì hai phiên bản đã sử dụng hai ý tưởng khác nhau.

* **DALL·E 1** ([thông báo ra mắt](https://openai.com/index/dall-e/)) là một phiên bản GPT-3 có 12 tỷ tham số. Mô hình đọc văn bản và hình ảnh như một luồng token duy nhất, vì vậy nó có thể tiếp tục lời nhắc văn bản bằng các token hình ảnh.
* **DALL·E 2** ([thông báo ra mắt](https://openai.com/index/dall-e-2/)) sử dụng một **mô hình khuếch tán** được định hướng bằng các embedding hình ảnh của CLIP thay vì một luồng token duy nhất. Mô hình khuếch tán bắt đầu từ nhiễu ngẫu nhiên rồi loại bỏ nhiễu từng bước. Xem [mô tả nghiên cứu của các tác giả](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

Trang [về việc ngừng cung cấp dịch vụ](https://developers.openai.com/api/docs/deprecations) (được xem ngày 2026-12-11) liệt kê `dall-e-2` và `dall-e-3` với ngày ngừng hoạt động là 12 tháng 5 năm 2026, đồng thời dẫn đến hướng dẫn tạo hình ảnh thay thế. Trang [danh sách các mô hình được bán trực tiếp qua Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (được xem ngày 2026-12-11) của Microsoft Learn hiện không còn liệt kê mô hình DALL·E nào. Chúng tôi không xác nhận được thời điểm DALL·E 1 ngừng khả dụng.

### Các mô hình chuyển văn bản thành hình ảnh hiện nay

Trong Microsoft Foundry, các mô hình chuyển văn bản thành hình ảnh hiện nay chủ yếu thuộc hai dòng: các mô hình **gpt-image** của OpenAI và các mô hình **MAI-Image** của Microsoft. Trang Learn ở trên liệt kê các mô hình gpt-image, còn bài thực hành tùy chọn [các mô hình hình ảnh MAI](../../4-ComputerVision/X1-MAIVision/README.md) sử dụng API MAI-Image.

Chúng khác gì so với các phương pháp năm 2021 và 2022? Khuếch tán, ý tưởng đứng sau DALL·E 2, hiện là nền tảng phổ biến cho các mô hình tạo ảnh, và Microsoft mô tả MAI-Image 2.7 là dựa trên khuếch tán trong [thẻ mô hình](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (tệp PDF chúng tôi đọc có ngày tháng 11 năm 2026). Chúng tôi không tìm thấy mô tả kiến trúc tương đương cho các mô hình gpt-image, nên không đưa ra nhận định về kiến trúc của chúng. Có thể dễ dàng xác minh hai khác biệt thực tế: các mô hình hiện nay cũng có thể **chỉnh sửa** hình ảnh bạn cung cấp, và bạn gọi chúng dưới dạng dịch vụ được lưu trữ thông qua bản triển khai của riêng mình, chứ không tự chạy mô hình.

Tên và ngày tháng của mô hình thay đổi nhanh chóng, vì vậy bảng này chỉ phản ánh tình hình tại một thời điểm, không phải là khuyến nghị. Hãy kiểm tra [lịch trình ngừng hoạt động của mô hình Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) trước khi sử dụng bất kỳ mô hình nào.

**Các mô hình hình ảnh tính đến tháng 12 năm 2026** (Microsoft Learn, được xem ngày 2026-12-11)

| Mô hình | Trạng thái | Ngày ngừng hoạt động |
|---|---|---|
| gpt-image-1 | Bản xem trước | 2026-10-28 (đã ngừng hoạt động) |
| gpt-image-1-mini | GA | 2027-04-07 |
| gpt-image-1.5 | GA | 2027-06-16 |
| gpt-image-2 | GA | 2027-10-21 |
| gpt-image-2.5-flare | GA | 2027-09-09 |
| gpt-image-2.5-sunburst | GA | 2027-09-09 |
| MAI-Image-2.6 và 2.6-Flash | GA trong lịch trình ngừng hoạt động, Bản xem trước trên trang mô hình | 2027-05-01 |
| MAI-Image-2.7 và 2.7-Flash | Bản xem trước | không được liệt kê |

Ngày tháng đối với API riêng của OpenAI có thể khác với ngày tháng của Azure. Ví dụ, trang ngừng cung cấp dịch vụ của OpenAI liệt kê `gpt-image-2` với ngày ngừng hoạt động là 10 tháng 2 năm 2027, sớm hơn ngày của Azure ở trên. Luôn kiểm tra nền tảng bạn sẽ sử dụng. Chúng tôi cũng không xác nhận được liệu mọi mô hình có mở cho người dùng mới hay cần đăng ký hay không; trang [truy cập có giới hạn](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) của Microsoft cho biết chỉ cần đăng ký đối với các mô hình được đánh dấu là có quyền truy cập giới hạn.

### Chuyển văn bản thành video

Các mô hình cũng có thể tạo video ngắn từ văn bản. Sora của OpenAI là mô hình nổi tiếng nhất. Bài viết [trợ giúp](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (được xem ngày 2026-12-11) của OpenAI cho biết trải nghiệm Sora trên web và ứng dụng đã ngừng hoạt động vào ngày 26 tháng 4 năm 2026, còn API Sora ngừng hoạt động vào ngày 24 tháng 9 năm 2026. Cùng trang ngừng cung cấp dịch vụ đó liệt kê `sora-2` mà không có sản phẩm thay thế tương đương trực tiếp. Tuy nhiên, trang mô hình của Microsoft Learn vẫn mô tả `sora-2` là “đang ở bản xem trước” trong cùng ngày, và chúng tôi không thể xác minh ngày ngừng hoạt động của mô hình này trên Azure. Do các nguồn thông tin không thống nhất, bài học này không sử dụng hoặc khuyến nghị mô hình video nào.

## Hình ảnh từ năm 2023

Ba hình ảnh này được tạo vào tháng 6 năm 2023 bằng DALL·E 2, hiện đã ngừng hoạt động. Chúng cho thấy các mô hình tạo ảnh thời đó có thể làm được gì; hãy sử dụng mô hình hiện tại nếu bạn muốn thử lại.

![Chân dung màu nước cận cảnh của một giáo viên văn học nam trẻ tuổi đang cầm sách](../../../../../translated_images/vi/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Chân dung sơn dầu cận cảnh của một giáo viên khoa học máy tính nữ trẻ tuổi bên máy tính](../../../../../translated_images/vi/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Chân dung sơn dầu của một giáo viên toán nam lớn tuổi đứng trước bảng đen](../../../../../translated_images/vi/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Tháng 6 năm 2023, DALL·E 2 (đã ngừng hoạt động). Lời nhắc: *chân dung màu nước cận cảnh của một giáo viên văn học nam trẻ tuổi cầm sách* | Tháng 6 năm 2023, DALL·E 2 (đã ngừng hoạt động). Lời nhắc: *chân dung sơn dầu cận cảnh của một giáo viên khoa học máy tính nữ trẻ tuổi bên máy tính* | Tháng 6 năm 2023, DALL·E 2 (đã ngừng hoạt động). Lời nhắc: *chân dung sơn dầu cận cảnh của một giáo viên toán nam lớn tuổi trước bảng đen*

Hình ảnh được tạo có thể phản ánh những thiên kiến trong dữ liệu huấn luyện hoặc mô tả sai người và chi tiết. Hãy đánh giá kết quả dựa trên mục đích sử dụng, cho mọi người biết khi hình ảnh được tạo bằng AI, và đừng xem nội dung được tạo là bằng chứng.

## Thử mô hình chuyển văn bản thành hình ảnh được lưu trữ

Nếu muốn tạo và chỉnh sửa hình ảnh bằng mô hình hiện đại được lưu trữ, hãy xem bài thực hành tùy chọn [các mô hình hình ảnh MAI](../../4-ComputerVision/X1-MAIVision/README.md). Bài thực hành này cần có tài khoản Azure, tính phí cho mỗi hình ảnh và đã được thử nghiệm trực tiếp với một mô hình vào ngày 2026-12-11.

## Tài liệu tham khảo

* Bài báo VQGAN: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* Bài báo CLIP: [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->