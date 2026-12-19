# Giới thiệu về AI

![Tóm tắt nội dung Giới thiệu về AI dưới dạng hình vẽ nguệch ngoạc](../../../../translated_images/vi/ai-intro.bf28d1ac4235881c.webp)

> Hình phác thảo của [Tomomi Imura](https://twitter.com/girlie_mac)

## [Bài kiểm tra trước buổi học](https://ff-quizzes.netlify.app/en/ai/quiz/1)

**Trí tuệ nhân tạo** (viết tắt là AI) là một lĩnh vực khoa học đầy thú vị nghiên cứu cách tạo ra những hành vi thông minh ở máy tính, chẳng hạn như thực hiện những việc mà con người giỏi.

Ban đầu, máy tính được phát minh bởi [Charles Babbage](https://en.wikipedia.org/wiki/Charles_Babbage) để xử lý các con số theo một quy trình được xác định rõ ràng — một thuật toán. Máy tính hiện đại, dù tiên tiến hơn đáng kể so với mô hình ban đầu được đề xuất vào thế kỷ 19, vẫn tuân theo cùng ý tưởng về các phép tính được kiểm soát. Vì vậy, có thể lập trình để máy tính thực hiện một việc nào đó nếu ta biết chính xác chuỗi bước cần làm để đạt được mục tiêu.

![Ảnh một người](../../../../translated_images/vi/dsh_age.d212a30d4e54fb5f.webp)

> Ảnh của [Vickie Soshnikova](http://twitter.com/vickievalerie)

> ✅ Khó có thể diễn đạt việc ước tính tuổi của một người từ ảnh thành một tập hợp đầy đủ các quy tắc tường minh. Ước tính có thể sai hoặc thiên lệch, vì vậy không nên xem đó là tuổi đã được xác minh của người ấy.

---

Tuy nhiên, có một số việc khó có thể viết ra đầy đủ các quy tắc. Hãy thử nghĩ đến việc ước tính tuổi của một người từ ảnh. Thay vì viết các quy tắc thủ công, máy tính có thể học từ nhiều bức ảnh đi kèm với tuổi chính xác. Cách tiếp cận này được gọi là **học máy**, và bạn sẽ tìm hiểu về nó ở phần sau của bài học này. Các ước tính của nó vẫn có thể không chính xác.

✅ Hãy nghĩ đến một số việc bạn có thể giao cho máy tính thực hiện và AI có thể giúp ích. Hãy xem xét các lĩnh vực tài chính, y học và nghệ thuật — ngày nay AI đang giúp ích cho những lĩnh vực này như thế nào?

## AI yếu và AI mạnh

AI yếu | AI mạnh
---------------------------------------|-------------------------------------
AI yếu là các hệ thống AI được thiết kế và huấn luyện để thực hiện một nhiệm vụ cụ thể hoặc một nhóm nhiệm vụ hạn hẹp.|AI mạnh, hay Trí tuệ nhân tạo tổng quát (AGI), là các hệ thống AI có trí thông minh và khả năng hiểu biết ở cấp độ con người.
Các hệ thống AI này có thể thực hiện những nhiệm vụ mà chúng được xây dựng hoặc huấn luyện để làm, thường là rất tốt, nhưng chỉ riêng điều đó không chứng minh được trí thông minh tổng quát ở cấp độ con người.|Các định nghĩa có thể khác nhau, nhưng AGI thường chỉ khả năng học tập và thực hiện nhiều loại nhiệm vụ trí tuệ. Ý thức là một vấn đề riêng còn gây tranh luận, chứ không phải điều kiện bắt buộc đã được thống nhất.
Ví dụ về AI yếu gồm có trợ lý ảo như Siri hoặc Alexa, các thuật toán đề xuất được dịch vụ phát trực tuyến sử dụng và chatbot được thiết kế cho những nhiệm vụ dịch vụ khách hàng cụ thể.|Đạt được AI mạnh là mục tiêu dài hạn của nghiên cứu AI và đòi hỏi phát triển các hệ thống AI có thể suy luận, học hỏi, hiểu và thích ứng trong nhiều nhiệm vụ cũng như bối cảnh khác nhau.
AI yếu có tính chuyên biệt cao và không sở hữu năng lực nhận thức giống con người hay khả năng giải quyết vấn đề tổng quát vượt ra ngoài lĩnh vực hạn hẹp của nó.|AI mạnh hiện vẫn là một khái niệm lý thuyết, và chưa có hệ thống AI nào đạt đến cấp độ trí thông minh tổng quát này.

Để biết thêm thông tin, hãy tham khảo **[Trí tuệ nhân tạo tổng quát](https://en.wikipedia.org/wiki/Artificial_general_intelligence)** (AGI).
## Định nghĩa về trí thông minh và Bài kiểm tra Turing

Một trong những vấn đề khi bàn về thuật ngữ **[trí thông minh](https://en.wikipedia.org/wiki/Intelligence)** là thuật ngữ này không có định nghĩa rõ ràng. Có thể cho rằng trí thông minh gắn liền với **tư duy trừu tượng**, hoặc **sự tự nhận thức**, nhưng chúng ta không thể định nghĩa nó một cách chính xác.

![Ảnh một con mèo](../../../../translated_images/vi/photo-cat.8c8e8fb760ffe457.webp)

> [Ảnh](https://unsplash.com/photos/75715CVEJhI) của [Amber Kipp](https://unsplash.com/@sadmax) trên Unsplash

Để thấy sự mơ hồ của thuật ngữ *trí thông minh*, hãy thử trả lời câu hỏi: “Mèo có thông minh không?”. Những người khác nhau thường đưa ra câu trả lời khác nhau cho câu hỏi này, vì không có bài kiểm tra nào được chấp nhận rộng rãi để chứng minh nhận định đó là đúng hay sai. Và nếu bạn nghĩ rằng có — hãy thử cho mèo làm bài kiểm tra IQ...

✅ Hãy dành một phút suy nghĩ xem bạn định nghĩa trí thông minh như thế nào. Một con quạ có thể giải mê cung và lấy được thức ăn có thông minh không? Một đứa trẻ có thông minh không?

---

Khi thảo luận về AGI, các nhà nghiên cứu xem xét cách đánh giá năng lực của một hệ thống. [Alan Turing](https://en.wikipedia.org/wiki/Alan_Turing) đã đề xuất một trò chơi bắt chước, ngày nay thường được gọi là **[Bài kiểm tra Turing](https://en.wikipedia.org/wiki/Turing_test)**. Trong một phiên bản, một giám khảo là con người dùng cuộc trò chuyện bằng văn bản để cố phân biệt máy tính với con người. Kết quả đo lường hiệu suất trong tình huống đó; bản thân nó không chứng minh trí thông minh tổng quát hay ý thức.

> Một chatbot có tên [Eugene Goostman](https://en.wikipedia.org/wiki/Eugene_Goostman), được phát triển tại St.Petersburg, đã suýt vượt qua Bài kiểm tra Turing vào năm 2014 nhờ một mẹo xây dựng tính cách khéo léo. Ngay từ đầu, nó tuyên bố mình là một cậu bé người Ukraina 13 tuổi, qua đó giải thích cho vốn hiểu biết hạn chế và một số điểm không nhất quán trong văn bản. Bot đã thuyết phục được 30% giám khảo rằng nó là con người sau cuộc đối thoại kéo dài 5 phút, một tiêu chí mà Turing tin rằng máy móc có thể đạt được vào năm 2000. Tuy nhiên, cần hiểu rằng điều này không cho thấy chúng ta đã tạo ra một hệ thống thông minh, hay hệ thống máy tính đã đánh lừa người thẩm vấn — hệ thống không đánh lừa con người, mà chính những người tạo ra bot mới làm được điều đó!

✅ Bạn đã bao giờ bị chatbot đánh lừa khiến bạn tưởng rằng mình đang nói chuyện với người thật chưa? Nó đã thuyết phục bạn như thế nào?

## Các cách tiếp cận AI khác nhau

Nếu muốn máy tính hành xử như con người, bằng cách nào đó chúng ta cần mô hình hóa cách suy nghĩ của mình bên trong máy tính. Vì vậy, ta cần tìm hiểu điều gì khiến con người có trí thông minh.

> Để lập trình trí thông minh vào máy móc, chúng ta cần hiểu cách các quá trình ra quyết định của chính mình vận hành. Nếu tự quan sát bản thân một chút, bạn sẽ nhận ra có những quá trình diễn ra trong tiềm thức — chẳng hạn, ta có thể phân biệt mèo với chó mà không cần suy nghĩ — trong khi một số quá trình khác đòi hỏi suy luận.

Có hai cách tiếp cận khả dĩ cho vấn đề này:

Cách tiếp cận từ trên xuống (Suy luận biểu tượng) | Cách tiếp cận từ dưới lên (Mạng nơ-ron)
---------------------------------------|-------------------------------------
Cách tiếp cận từ trên xuống mô hình hóa cách một người suy luận để giải quyết vấn đề. Cách này bao gồm việc trích xuất **tri thức** từ con người và biểu diễn tri thức đó dưới dạng máy tính có thể đọc được. Ta cũng cần phát triển một cách để mô hình hóa **quá trình suy luận** bên trong máy tính. | Cách tiếp cận từ dưới lên mô hình hóa cấu trúc não người, gồm một số lượng lớn các đơn vị đơn giản gọi là **nơ-ron**. Mỗi nơ-ron hoạt động như một giá trị trung bình có trọng số của các đầu vào, và ta có thể huấn luyện một mạng nơ-ron giải quyết những vấn đề hữu ích bằng cách cung cấp **dữ liệu huấn luyện**.

Ngoài ra còn có một số cách tiếp cận trí thông minh khác:

* Cách tiếp cận **nảy sinh**, **hiệp lực** hoặc **đa tác tử** dựa trên thực tế rằng hành vi thông minh phức tạp có thể hình thành từ sự tương tác giữa một số lượng lớn các tác tử đơn giản. Theo [điều khiển học tiến hóa](https://en.wikipedia.org/wiki/Global_brain#Evolutionary_cybernetics), trí thông minh có thể *nảy sinh* từ những hành vi phản ứng đơn giản hơn trong quá trình *chuyển đổi siêu hệ thống*.

* Cách tiếp cận **tiến hóa**, hoặc **thuật toán di truyền** là một quá trình tối ưu hóa dựa trên các nguyên lý tiến hóa.

Chúng ta sẽ tìm hiểu những cách tiếp cận đó ở phần sau của khóa học, nhưng hiện tại sẽ tập trung vào hai hướng chính: từ trên xuống và từ dưới lên.

### Cách tiếp cận từ trên xuống

Với cách tiếp cận **từ trên xuống**, chúng ta cố gắng mô hình hóa quá trình suy luận. Vì có thể theo dõi suy nghĩ của mình khi suy luận, ta có thể thử hình thức hóa quá trình này và lập trình nó vào máy tính. Cách này được gọi là **suy luận biểu tượng**.

Mọi người thường có một số quy tắc trong đầu định hướng quá trình ra quyết định. Ví dụ, khi chẩn đoán bệnh nhân, bác sĩ có thể nhận thấy người đó bị sốt và suy ra rằng cơ thể có thể đang bị viêm. Bằng cách áp dụng một tập hợp lớn các quy tắc vào một vấn đề cụ thể, bác sĩ có thể đưa ra chẩn đoán cuối cùng.

Cách tiếp cận này phụ thuộc rất nhiều vào **biểu diễn tri thức** và **suy luận**. Việc trích xuất tri thức từ một chuyên gia có thể khó khăn vì mọi người không phải lúc nào cũng giải thích được từng bước ra quyết định. Với những nhiệm vụ như ước tính tuổi từ ảnh, việc viết ra một tập hợp quy tắc đầy đủ và đáng tin cậy có thể đặc biệt khó khăn.

### Cách tiếp cận từ dưới lên

Ngoài ra, chúng ta có thể thử mô hình hóa những thành phần đơn giản nhất trong não — nơ-ron. Ta có thể xây dựng một thứ gọi là **mạng nơ-ron nhân tạo** bên trong máy tính, rồi dạy nó giải quyết vấn đề bằng cách cung cấp các ví dụ. Quá trình này tương tự cách trẻ sơ sinh học hỏi về môi trường xung quanh thông qua quan sát.

✅ Hãy tìm hiểu một chút về cách trẻ sơ sinh học. Những thành phần cơ bản trong não trẻ là gì?

> | Còn ML thì sao?         |      |
> |--------------|-----------|
> | Một lĩnh vực của Trí tuệ nhân tạo dựa trên việc máy tính học cách giải quyết vấn đề từ dữ liệu được gọi là **Học máy**. Chúng ta sẽ không tìm hiểu về học máy cổ điển trong khóa học này — hãy tham khảo chương trình riêng [Học máy cho người mới bắt đầu](http://aka.ms/ml-beginners) . |   ![Học máy cho người mới bắt đầu](../../../../translated_images/vi/ml-for-beginners.9e4fed176fd5817d.webp)    |

## Lược sử AI

Trí tuệ nhân tạo bắt đầu hình thành như một lĩnh vực vào giữa thế kỷ 20. Ban đầu, suy luận biểu tượng là cách tiếp cận phổ biến và dẫn đến một số thành công quan trọng, chẳng hạn như các hệ chuyên gia — chương trình máy tính có thể hoạt động như chuyên gia trong một số lĩnh vực vấn đề giới hạn. Tuy nhiên, chẳng bao lâu sau, người ta nhận ra cách tiếp cận này không dễ mở rộng. Việc trích xuất tri thức từ chuyên gia, biểu diễn tri thức đó trong máy tính và duy trì cơ sở tri thức chính xác hóa ra là một nhiệm vụ rất phức tạp, đồng thời quá tốn kém để có thể áp dụng trong nhiều trường hợp. Điều này dẫn đến cái gọi là [Mùa đông AI](https://en.wikipedia.org/wiki/AI_winter) vào những năm 1970.

<img alt="Brief History of AI" src="../../../../translated_images/vi/history-of-ai.7e83efa70b537f5a.webp" width="70%"/>

> Hình ảnh của [Dmitry Soshnikov](http://soshnikov.com)

Theo thời gian, tài nguyên tính toán trở nên rẻ hơn và lượng dữ liệu sẵn có tăng lên, vì vậy các cách tiếp cận dựa trên mạng nơ-ron bắt đầu thể hiện hiệu suất vượt trội khi cạnh tranh với con người trong nhiều lĩnh vực, chẳng hạn như thị giác máy tính hay hiểu tiếng nói. Trong thập kỷ qua, thuật ngữ Trí tuệ nhân tạo phần lớn được dùng như từ đồng nghĩa với Mạng nơ-ron, vì hầu hết thành tựu AI mà chúng ta nghe nói đến đều dựa trên mạng nơ-ron.

Chẳng hạn, ta có thể thấy các cách tiếp cận đã thay đổi như thế nào trong việc tạo ra chương trình máy tính chơi cờ:

* Các chương trình cờ vua đời đầu dựa trên tìm kiếm — chương trình chủ động ước tính những nước đi có thể có của đối thủ trong một số lượt tiếp theo, rồi chọn nước đi tối ưu dựa trên vị thế tốt nhất có thể đạt được sau vài lượt. Điều này dẫn đến sự phát triển của thuật toán tìm kiếm gọi là [cắt tỉa alpha-beta](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) .
* Các chiến lược tìm kiếm hoạt động tốt về cuối ván, khi không gian tìm kiếm bị giới hạn bởi số lượng nước đi khả dĩ nhỏ. Tuy nhiên, ở đầu ván, không gian tìm kiếm rất lớn, và có thể cải thiện thuật toán bằng cách học từ các ván đấu có sẵn giữa người chơi. Những thử nghiệm sau đó sử dụng phương pháp gọi là [suy luận dựa trên tình huống](https://en.wikipedia.org/wiki/Case-based_reasoning), trong đó chương trình tìm kiếm trong cơ sở tri thức những tình huống rất giống với thế cờ hiện tại.
* Các chương trình hiện đại có thể đánh bại người chơi là con người dựa trên mạng nơ-ron và [học tăng cường](https://en.wikipedia.org/wiki/Reinforcement_learning), trong đó chương trình học chơi cờ chỉ bằng cách tự chơi với chính mình trong thời gian dài và học từ sai lầm của mình — giống như con người học chơi cờ. Tuy nhiên, chương trình máy tính có thể chơi nhiều ván hơn trong thời gian ngắn hơn rất nhiều, nhờ đó học nhanh hơn.

✅ Hãy tìm hiểu một chút về những trò chơi khác mà AI đã tham gia.

Tương tự, ta có thể thấy cách tiếp cận trong việc tạo ra “các chương trình biết nói” (có thể vượt qua Bài kiểm tra Turing) đã thay đổi như thế nào:

* Các chương trình đời đầu thuộc loại này, chẳng hạn như [Eliza](https://en.wikipedia.org/wiki/ELIZA), dựa trên những quy tắc ngữ pháp rất đơn giản và việc biến đổi câu đầu vào thành một câu hỏi.
* Các trợ lý giọng nói như Siri hoặc Alexa là những hệ thống lai. Chúng dùng mạng nơ-ron để chuyển lời nói thành văn bản và nhận diện ý định của chúng ta, sau đó sử dụng một số suy luận hoặc thuật toán tường minh để thực hiện các hành động cần thiết. Các sản phẩm trong lĩnh vực này thay đổi nhanh chóng: Microsoft đã ngừng Cortana vào năm 2023 và 2024, còn Google bắt đầu thay Google Assistant bằng Gemini trên điện thoại vào tháng 9 năm 2026.
* Các mô hình ngôn ngữ lớn hiện đại có thể tạo hội thoại về nhiều chủ đề. Các ứng dụng có thể kết hợp chúng với công cụ hoặc thành phần khác, nhưng câu trả lời trôi chảy của chúng vẫn có thể sai.

<img alt="the Turing test's evolution" src="../../../../translated_images/vi/turing-test-evol.4184696701293ead.webp" width="70%"/>

> Hình ảnh của Dmitry Soshnikov, [ảnh](https://unsplash.com/photos/r8LmVbUKgns) của [Marina Abrosimova](https://unsplash.com/@abrosimova_marina_foto), Unsplash

## Nghiên cứu AI gần đây

Sự phát triển mạnh mẽ gần đây của nghiên cứu mạng nơ-ron bắt đầu vào khoảng năm 2010, khi các tập dữ liệu công khai quy mô lớn bắt đầu xuất hiện. Một bộ sưu tập hình ảnh khổng lồ có tên [ImageNet](https://en.wikipedia.org/wiki/ImageNet), chứa khoảng 14 triệu hình ảnh được gắn nhãn, đã khai sinh ra [Thử thách nhận dạng hình ảnh quy mô lớn ImageNet](https://image-net.org/challenges/LSVRC/).

![Độ chính xác ILSVRC](../../../../lessons/1-Intro/images/ilsvrc.gif)

> Hình ảnh của [Dmitry Soshnikov](http://soshnikov.com)

Năm 2012, [AlexNet](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) đã cho thấy hiệu quả của mạng nơ-ron [tích chập sâu](../4-ComputerVision/07-ConvNets/README.md) trong phân loại ImageNet. CNN đã được sử dụng để phân loại hình ảnh trước năm 2012. Năm 2015, kiến trúc ResNet đạt được một bước cải thiện nữa trên bộ chuẩn phân loại ImageNet ([bài báo về ResNet](https://doi.org/10.1109/CVPR.2016.90)).

Kể từ đó, mạng nơ-ron đã thể hiện hiệu quả vượt trội trong nhiều tác vụ:

---

Năm | Các so sánh hiệu năng với con người được công bố
-----|--------
2015 | [Phân loại hình ảnh](https://doi.org/10.1109/ICCV.2015.123)
2016 | [Nhận dạng tiếng nói hội thoại](https://arxiv.org/abs/1610.05256)
2018 | [Dịch máy tự động](https://arxiv.org/abs/1803.05567) (từ tiếng Trung sang tiếng Anh)
2020 | [Tạo chú thích cho hình ảnh](https://arxiv.org/abs/2009.13682)

Các so sánh này áp dụng cho những bộ dữ liệu, phương pháp đánh giá và tác vụ cụ thể; chúng không có nghĩa là một hệ thống có thể sánh với năng lực của con người trong mọi tình huống.

Các mô hình ngôn ngữ lớn, chẳng hạn như BERT và GPT, được huấn luyện trên những bộ sưu tập văn bản lớn và có thể được điều chỉnh cho các tác vụ cụ thể hơn. Cần đánh giá đầu ra của chúng, đặc biệt khi sai sót có thể gây hại. Chúng ta sẽ tìm hiểu thêm về [Xử lý ngôn ngữ tự nhiên](../5-NLP/README.md) ở phần sau của khóa học này.

## 🚀 Thử thách

Hãy khám phá internet để xác định, theo ý kiến của bạn, AI được ứng dụng hiệu quả nhất ở đâu. Đó là trong ứng dụng bản đồ, dịch vụ chuyển giọng nói thành văn bản hay trò chơi điện tử? Hãy tìm hiểu cách hệ thống đó được xây dựng.

## [Bài kiểm tra sau bài học](https://ff-quizzes.netlify.app/en/ai/quiz/2)

## Ôn tập và tự học

Ôn lại lịch sử AI và ML bằng cách đọc [bài học này](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/2-history-of-ML). Hãy chọn một nội dung trong bản sketchnote ở đầu bài học đó hoặc bài học này, rồi nghiên cứu sâu hơn để hiểu bối cảnh văn hóa đã định hình sự phát triển của nó.

**Bài tập**: [Game Jam](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->