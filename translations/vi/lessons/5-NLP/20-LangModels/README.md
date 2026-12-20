# Các mô hình ngôn ngữ lớn được huấn luyện trước

Trong tất cả các tác vụ trước đây, chúng ta đều huấn luyện mạng nơ-ron thực hiện một tác vụ nhất định bằng tập dữ liệu có nhãn. Với các mô hình transformer lớn như BERT, chúng ta sử dụng mô hình hóa ngôn ngữ theo phương thức tự giám sát để xây dựng mô hình ngôn ngữ, sau đó chuyên biệt hóa mô hình cho một tác vụ hạ nguồn cụ thể bằng cách huấn luyện thêm trên miền tương ứng. Tuy nhiên, người ta đã chứng minh rằng các mô hình ngôn ngữ lớn cũng có thể giải quyết nhiều tác vụ mà không cần BẤT KỲ quá trình huấn luyện nào theo miền cụ thể. Một họ mô hình có khả năng đó được gọi là **GPT**: Transformer tạo sinh được huấn luyện trước.

## [Câu đố trước bài học](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Tạo văn bản và perplexity

Ý tưởng về việc mạng nơ-ron có thể thực hiện các tác vụ tổng quát mà không cần huấn luyện trên tác vụ hạ nguồn được trình bày trong bài báo [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . Ý tưởng chính là có thể mô hình hóa nhiều tác vụ khác bằng cách sử dụng **tạo văn bản**, bởi vì về cơ bản, hiểu văn bản nghĩa là có thể tạo ra văn bản. Vì mô hình được huấn luyện trên một lượng văn bản khổng lồ bao quát tri thức của con người, nó cũng trở nên am hiểu nhiều lĩnh vực.

> Hiểu và có thể tạo ra văn bản cũng đồng nghĩa với việc biết đôi điều về thế giới xung quanh. Con người cũng học hỏi phần lớn bằng cách đọc, và mạng GPT cũng tương tự ở khía cạnh này.

Mạng tạo văn bản hoạt động bằng cách dự đoán xác suất của từ tiếp theo $$P(w_N)$$ Tuy nhiên, xác suất vô điều kiện của từ tiếp theo bằng tần suất xuất hiện của từ đó trong kho ngữ liệu văn bản. GPT có thể cung cấp cho chúng ta **xác suất có điều kiện** của từ tiếp theo, dựa trên các từ đứng trước nó: $$P(w_N | w_{n-1}, ..., w_0)$$

> Bạn có thể đọc thêm về xác suất trong chương trình học [Khoa học dữ liệu cho người mới bắt đầu](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Chất lượng của mô hình tạo ngôn ngữ có thể được xác định bằng **perplexity**. Đây là một chỉ số nội tại cho phép chúng ta đo lường chất lượng mô hình mà không cần tập dữ liệu dành riêng cho tác vụ. Chỉ số này dựa trên khái niệm *xác suất của một câu* — mô hình gán xác suất cao cho một câu có khả năng là câu thật ((tức là mô hình không **bối rối** trước câu đó), và xác suất thấp cho những câu ít có nghĩa hơn (ví dụ như *Nó có thể làm gì?*). Khi đưa cho mô hình các câu từ kho ngữ liệu văn bản thật, chúng ta kỳ vọng chúng có xác suất cao và độ **perplexity**. thấp. Về mặt toán học, chỉ số này được định nghĩa là nghịch đảo xác suất của tập kiểm tra đã chuẩn hóa:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Bạn có thể thử nghiệm tạo văn bản bằng [Write With Transformer, bản demo của Hugging Face chạy các mô hình GPT-2 đời cũ](https://transformer.huggingface.co/doc/gpt2-large)**. Đây là bản demo cũ nên đôi khi có thể chạy chậm hoặc không khả dụng. Trong trình chỉnh sửa này, bạn bắt đầu viết văn bản, rồi nhấn **[TAB]** sẽ đưa ra một số lựa chọn để hoàn tất. Nếu chúng quá ngắn hoặc bạn không hài lòng, hãy nhấn [TAB] một lần nữa để có thêm lựa chọn, bao gồm cả những đoạn văn bản dài hơn.

## GPT là một họ mô hình

GPT không phải là một mô hình đơn lẻ, mà là một tập hợp các mô hình được phát triển và huấn luyện bởi [OpenAI](https://openai.com). 

Dưới đây là ba ví dụ mang tính lịch sử. Chúng cho thấy họ mô hình này đã phát triển như thế nào, chứ không phải là khuyến nghị về mô hình nên dùng hiện nay:

| [GPT-2](https://openai.com/index/better-language-models/) (công bố năm 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (mô tả năm 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (được giới thiệu năm 2023) |
| -- | -- | -- |
| Một mô hình ngôn ngữ lớn dựa trên transformer với 1,5 tỷ tham số, được huấn luyện trên tập dữ liệu gồm 8 triệu trang web. | Một mô hình ngôn ngữ tự hồi quy (mô hình dự đoán từng từ tiếp theo dựa trên những từ đứng trước nó) với 175 tỷ tham số. | Một mô hình đa phương thức nhận đầu vào là hình ảnh và văn bản, rồi tạo đầu ra là văn bản. Báo cáo kỹ thuật không tiết lộ kích thước mô hình. |

Các số liệu được lấy từ thông báo, bài báo và báo cáo được liên kết. Vì báo cáo GPT-4 không nêu kích thước, hãy xem mọi con số về số lượng tham số của GPT-4 mà bạn bắt gặp là chưa được xác minh.

## Chạy mô hình cục bộ hoặc gọi một mô hình được triển khai trên máy chủ

Có hai cách làm việc với mô hình ngôn ngữ:

* **Mô hình cục bộ**: Mô hình chạy trên máy tính của bạn. Trong bài học này, [sổ tay ví dụ](GPT-PyTorch.ipynb) sử dụng cách này: sổ tay tải về [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), một mô hình mở nhỏ (362 triệu tham số, giấy phép Apache-2.0) được huấn luyện để dự đoán từ tiếp theo trong văn bản, rồi chạy mô hình bằng `transformers` thư viện Hugging Face. GPT nguyên bản của OpenAI, ("GPT-1", 2018) là điểm khởi đầu mang tính lịch sử, nhưng mô hình quá nhỏ để làm theo các lời nhắc trong sổ tay. Bạn không cần tài khoản Azure, gói đăng ký hay khóa API.
* **Mô hình được lưu trữ**: Một dịch vụ đám mây chạy mô hình thay bạn. Trong Microsoft Foundry, bạn tạo một *triển khai* (một điểm cuối mô hình được đặt tên) trong gói đăng ký Azure của riêng bạn và gọi mô hình bằng tên đó. Cách này không bắt buộc, cần có gói đăng ký Azure và có thể phát sinh chi phí. Dịch vụ ngừng cung cấp các mô hình theo [lịch ngừng hỗ trợ đã công bố](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), vì vậy mô hình bạn đọc được trong một bài báo hoặc hướng dẫn cũ có thể không còn được cung cấp. Hãy kiểm tra mô hình và phiên bản mà triển khai của bạn sử dụng, cũng như thời điểm chúng bị ngừng hỗ trợ.

Tùy chọn bổ sung: chạy một mô hình nhỏ trên máy tính của bạn bằng [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md), hoặc thử triển khai trên máy chủ bằng [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Kỹ thuật viết lời nhắc

Vì GPT được huấn luyện trên khối lượng dữ liệu khổng lồ để hiểu ngôn ngữ và mã, mô hình tạo ra đầu ra dựa trên các đầu vào (lời nhắc). Lời nhắc là đầu vào hoặc truy vấn dành cho GPT, qua đó người dùng hướng dẫn mô hình thực hiện các tác vụ tiếp theo. Để đạt được kết quả mong muốn, bạn cần viết lời nhắc hiệu quả nhất bằng cách lựa chọn từ ngữ, định dạng, cụm từ hoặc thậm chí ký hiệu phù hợp. Cách tiếp cận này được gọi là [kỹ thuật viết lời nhắc](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Tài liệu này](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) cung cấp thêm thông tin về kỹ thuật viết lời nhắc.

## ✍️ Sổ tay ví dụ: [Thử nghiệm với mô hình kiểu GPT](GPT-PyTorch.ipynb)

Tiếp tục tìm hiểu qua các sổ tay sau:

* [Tạo văn bản bằng một mô hình nhỏ kiểu GPT và Hugging Face Transformers](GPT-PyTorch.ipynb)

## Kết luận

Các mô hình ngôn ngữ tổng quát được huấn luyện trước không chỉ mô hình hóa cấu trúc ngôn ngữ mà còn chứa lượng lớn ngôn ngữ tự nhiên. Vì vậy, chúng có thể được sử dụng hiệu quả để giải quyết một số tác vụ NLP theo thiết lập zero-shot hoặc few-shot.

## [Câu đố sau bài học](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->