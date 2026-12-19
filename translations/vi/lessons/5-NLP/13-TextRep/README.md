# Biểu diễn văn bản dưới dạng tensor

## [Bài kiểm tra trước bài học](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Phân loại văn bản

Trong suốt phần đầu của mục này, chúng ta sẽ tập trung vào **nhiệm vụ phân loại văn bản** . Chúng ta sẽ sử dụng [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) , một bộ dữ liệu gồm các bài báo như sau:

* Danh mục: Khoa học/Công nghệ
* Tiêu đề: Công ty ở Ky. giành được khoản tài trợ để nghiên cứu peptide (AP)
* Nội dung: AP - Một công ty do nhà nghiên cứu hóa học tại Đại học Louisville thành lập đã nhận được khoản tài trợ để phát triển...

Mục tiêu của chúng ta là phân loại bản tin vào một trong các danh mục dựa trên văn bản.

## Biểu diễn văn bản

Nếu muốn giải quyết các tác vụ Xử lý ngôn ngữ tự nhiên (NLP) bằng mạng nơ-ron, chúng ta cần một cách biểu diễn văn bản dưới dạng tensor. Máy tính vốn đã biểu diễn các ký tự văn bản thành những con số ánh xạ tới phông chữ hiển thị trên màn hình, bằng các bảng mã như ASCII hoặc UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/vi/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Nguồn ảnh](https://www.seobility.net/en/wiki/ASCII)

Con người chúng ta hiểu mỗi chữ cái **đại diện cho điều gì**, và cách các ký tự kết hợp với nhau để tạo thành từ trong câu. Tuy nhiên, bản thân máy tính không có sự hiểu biết như vậy, nên mạng nơ-ron phải học ý nghĩa trong quá trình huấn luyện.

Vì vậy, chúng ta có thể sử dụng nhiều cách tiếp cận khác nhau khi biểu diễn văn bản:

* **Biểu diễn ở cấp độ ký tự**, trong đó văn bản được biểu diễn bằng cách xem mỗi ký tự là một con số. Giả sử trong kho ngữ liệu văn bản của chúng ta có *C* ký tự khác nhau, từ *Hello* sẽ được biểu diễn bằng tensor có kích thước 5 ×*C* . Mỗi chữ cái tương ứng với một cột của tensor trong phép mã hóa one-hot.
* **Biểu diễn ở cấp độ từ**, trong đó chúng ta tạo một **từ vựng** bao gồm tất cả các từ trong văn bản, rồi biểu diễn các từ bằng phép mã hóa one-hot. Cách tiếp cận này phần nào tốt hơn, vì mỗi chữ cái riêng lẻ không mang nhiều ý nghĩa; do đó, sử dụng các khái niệm ngữ nghĩa ở cấp độ cao hơn — tức là từ — sẽ đơn giản hóa nhiệm vụ cho mạng nơ-ron. Tuy nhiên, do kích thước từ điển lớn, chúng ta phải xử lý các tensor thưa có số chiều cao.

Bất kể cách biểu diễn nào, trước tiên chúng ta cần chuyển văn bản thành một chuỗi **token**, trong đó mỗi token có thể là một ký tự, một từ hoặc đôi khi là một phần của từ. Sau đó, chúng ta chuyển token thành một con số, thường bằng cách sử dụng **từ vựng**, và con số này có thể được đưa vào mạng nơ-ron bằng phép mã hóa one-hot.

## N-gram

Trong ngôn ngữ tự nhiên, ý nghĩa chính xác của từ chỉ có thể được xác định dựa vào ngữ cảnh. Ví dụ, ý nghĩa của *mạng nơ-ron* và *mạng lưới đánh cá* hoàn toàn khác nhau. Một cách để tính đến điều này là xây dựng mô hình dựa trên các cặp từ, đồng thời xem mỗi cặp từ như một token riêng trong từ vựng. Theo cách này, câu *Tôi thích đi câu cá* sẽ được biểu diễn bằng chuỗi token sau: *Tôi thích*, *thích đi*, *đi câu*, *câu cá*. Vấn đề của cách tiếp cận này là kích thước từ điển tăng lên đáng kể, và các tổ hợp như *đi câu cá* và *đi mua sắm* được biểu diễn bằng các token khác nhau, không có điểm tương đồng về ngữ nghĩa, dù dùng cùng một động từ.  

Trong một số trường hợp, chúng ta cũng có thể cân nhắc dùng tri-gram — các tổ hợp gồm ba từ. Vì vậy, cách tiếp cận này thường được gọi là **n-gram**. Ngoài ra, việc dùng n-gram với biểu diễn ở cấp độ ký tự cũng hợp lý; trong trường hợp đó, n-gram sẽ tương ứng gần đúng với các âm tiết khác nhau.

## Túi từ và TF/IDF

Khi giải quyết các tác vụ như phân loại văn bản, chúng ta cần biểu diễn văn bản bằng một vector có kích thước cố định để làm đầu vào cho bộ phân loại dense cuối cùng. Một trong những cách đơn giản nhất là kết hợp tất cả các biểu diễn từ riêng lẻ, chẳng hạn bằng cách cộng chúng lại. Nếu cộng các mã hóa one-hot của từng từ, ta sẽ thu được một vector tần suất cho biết mỗi từ xuất hiện bao nhiêu lần trong văn bản. Cách biểu diễn này được gọi là **túi từ** (BoW).

<img src="../../../../../translated_images/vi/bow.3811869cff59368d.webp" width="90%"/>

> Ảnh do tác giả thực hiện

Về cơ bản, BoW biểu diễn những từ nào xuất hiện trong văn bản và số lần xuất hiện của chúng; điều này quả thực có thể cho biết chủ đề của văn bản. Ví dụ, một bài báo về chính trị có thể chứa các từ như *tổng thống* và *đất nước*, trong khi một công trình khoa học có thể chứa những từ như *máy va chạm*, *được phát hiện*, v.v. Vì vậy, trong nhiều trường hợp, tần suất từ có thể là chỉ dấu tốt về nội dung văn bản.

Vấn đề của BoW là một số từ thông dụng, chẳng hạn như *và*, *là*, v.v., xuất hiện trong hầu hết các văn bản và có tần suất cao nhất, khiến những từ thực sự quan trọng bị lu mờ. Chúng ta có thể giảm mức độ quan trọng của những từ đó bằng cách tính đến tần suất xuất hiện của chúng trong toàn bộ tập hợp tài liệu. Đây là ý tưởng cốt lõi đằng sau phương pháp TF/IDF, được trình bày chi tiết hơn trong các notebook đính kèm bài học này.

Tuy nhiên, không cách tiếp cận nào trong số đó có thể nắm bắt đầy đủ **ngữ nghĩa** của văn bản. Để làm được điều này, chúng ta cần các mô hình mạng nơ-ron mạnh mẽ hơn; chúng ta sẽ thảo luận về chúng ở phần sau của mục này.

## ✍️ Bài tập: Biểu diễn văn bản

Tiếp tục học với các notebook sau:

* [Biểu diễn văn bản với PyTorch](TextRepresentationPyTorch.ipynb)
* [Biểu diễn văn bản với TensorFlow](TextRepresentationTF.ipynb)

## Kết luận

Cho đến nay, chúng ta đã tìm hiểu các kỹ thuật có thể gán trọng số theo tần suất cho những từ khác nhau. Tuy nhiên, chúng không thể biểu diễn ý nghĩa hoặc trật tự của từ. Như nhà ngôn ngữ học nổi tiếng J. R. Firth đã nói vào năm 1935: “Ý nghĩa trọn vẹn của một từ luôn phụ thuộc vào ngữ cảnh, và không thể xem xét nghiêm túc bất kỳ nghiên cứu nào về ý nghĩa tách rời khỏi ngữ cảnh.” Ở phần sau của khóa học, chúng ta sẽ tìm hiểu cách nắm bắt thông tin ngữ cảnh trong văn bản bằng mô hình hóa ngôn ngữ.

## 🚀 Thử thách

Hãy thử một số bài tập khác sử dụng túi từ và các mô hình dữ liệu khác. Bạn có thể lấy cảm hứng từ [cuộc thi trên Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Bài kiểm tra sau bài học](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Ôn tập & Tự học

Luyện tập kỹ năng với các kỹ thuật nhúng văn bản và túi từ trên [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Bài tập: Notebook](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->