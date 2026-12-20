# AI có đạo đức và có trách nhiệm

Bạn sắp hoàn thành khóa học này, và tôi hy vọng đến giờ bạn đã thấy rõ rằng AI dựa trên một số phương pháp toán học hình thức, cho phép chúng ta tìm ra các mối quan hệ trong dữ liệu và huấn luyện mô hình để tái tạo một số khía cạnh trong hành vi của con người. Ở thời điểm này trong lịch sử, chúng ta xem AI là một công cụ rất mạnh để trích xuất các mẫu từ dữ liệu và áp dụng những mẫu đó để giải quyết các vấn đề mới.

## [Bài kiểm tra trước bài giảng](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

Tuy nhiên, trong khoa học viễn tưởng, chúng ta thường thấy những câu chuyện trong đó AI gây nguy hiểm cho nhân loại. Thông thường, những câu chuyện đó xoay quanh một cuộc nổi loạn nào đó của AI, khi AI quyết định đối đầu với con người. Điều này hàm ý rằng AI có một dạng cảm xúc nào đó hoặc có thể đưa ra những quyết định mà các nhà phát triển không lường trước được.

Những rủi ro thực tế thường bình thường hơn. Nhiều mô hình trong khóa học này sử dụng phép tính số để học các mẫu, trong khi những hệ thống AI khác sử dụng các quy tắc ký hiệu. Cả hai loại đều có thể gây hại do bị sử dụng sai mục đích, hoặc do sai sót và lựa chọn thiết kế, ngay cả khi không ai có ý định gây hại.

## Các nguyên tắc về AI có trách nhiệm

Để tránh việc sử dụng AI sai mục đích một cách vô ý hoặc cố ý, Microsoft nêu ra những [Nguyên tắc về AI có trách nhiệm](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste)quan trọng. Sáu nguyên tắc là:

* **Công bằng**: Các hệ thống AI cần đối xử công bằng với mọi người. Một mô hình tuyển dụng được huấn luyện bằng các quyết định tuyển dụng trong quá khứ có thể lặp lại sự phân biệt đối xử trước đây. Hãy kiểm tra dữ liệu huấn luyện và kết quả đối với các nhóm người khác nhau, đồng thời trao đổi với những người chịu ảnh hưởng. Chỉ cân bằng dữ liệu thôi không khiến một hệ thống trở nên công bằng.
* **Độ tin cậy và an toàn**: Các hệ thống AI cần hoạt động đáng tin cậy và an toàn. Mô hình có thể mắc lỗi và có thể hoạt động khác đi với những dữ liệu không giống dữ liệu mà chúng đã được kiểm thử. Hãy kiểm thử mô hình trong môi trường mà nó sẽ được sử dụng. Hãy cân nhắc cách mô hình có thể thất bại và bổ sung các biện pháp bảo vệ phù hợp với mức độ tác hại có thể xảy ra. Điểm số của mô hình không phải lúc nào cũng là xác suất thực sự: mô hình nói rằng “chắc chắn 90%” có thể đúng ít hơn 90% số lần.
* **Quyền riêng tư và bảo mật**: Các hệ thống AI cần được bảo mật và tôn trọng quyền riêng tư. Mô hình có thể ghi nhớ một phần dữ liệu huấn luyện rồi tiết lộ chúng sau này. Chỉ thu thập dữ liệu nhạy cảm mà bạn cần, kiểm soát những ai có thể truy cập dữ liệu và xem xét rủi ro trong toàn bộ vòng đời của hệ thống. Việc huấn luyện mô hình bằng dữ liệu không khiến dữ liệu đó trở nên riêng tư.
* **Tính toàn diện**: Các hệ thống AI cần trao quyền cho mọi người và thu hút sự tham gia của tất cả mọi người, bất kể xuất thân của họ. Hãy mời những người có nhu cầu và xuất thân khác nhau tham gia thiết kế và kiểm thử hệ thống, bao gồm cả người khuyết tật. Hãy kiểm tra khả năng tiếp cận của hệ thống và xem hệ thống có hoạt động tốt với những nhóm ít xuất hiện trong dữ liệu hay không.
* **Tính minh bạch**: Các hệ thống AI cần dễ hiểu. Hãy cho mọi người biết khi nào AI được sử dụng, AI được dùng để làm gì và những hạn chế của AI. Mô hình có thể diễn giải là mô hình có các quyết định mà mọi người có thể giải thích. Điều đó hữu ích, nhưng tự nó không chứng minh rằng hệ thống an toàn hoặc công bằng.
* **Trách nhiệm giải trình**: Con người cần chịu trách nhiệm về các hệ thống AI. Hãy xác định những cá nhân và tổ chức chịu trách nhiệm về các quyết định, việc giám sát và khắc phục sự cố. Việc giám sát của con người chỉ có tác dụng khi những người đó có thẩm quyền chất vấn hoặc sửa chữa kết quả. Chỉ thêm một người vào quy trình là chưa đủ.

## Công cụ hỗ trợ AI có trách nhiệm

Microsoft đã phát triển [Bộ công cụ AI có trách nhiệm](https://github.com/microsoft/responsible-ai-toolbox) bao gồm một tập hợp các công cụ:

* Bảng điều khiển khả năng diễn giải (InterpretML)
* Bảng điều khiển công bằng (FairLearn)
* Bảng điều khiển phân tích lỗi
* Bảng điều khiển AI có trách nhiệm, bao gồm

   - EconML - công cụ phân tích nhân quả, tập trung vào các câu hỏi giả định “điều gì sẽ xảy ra nếu”
   - DiCE - công cụ phân tích phản thực tế, cho phép bạn xem cần thay đổi những đặc trưng nào để tác động đến quyết định của mô hình

Để biết thêm thông tin về đạo đức AI, hãy truy cập [bài học này](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) trong Chương trình học Máy học, có kèm các bài tập.

## Ôn tập và tự học

Hãy tham gia [mô-đun Learn này](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) để tìm hiểu thêm về AI có trách nhiệm.

## [Bài kiểm tra sau bài giảng](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->