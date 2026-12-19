# Hệ thống đa tác tử

Một trong những cách có thể đạt được trí tuệ được gọi là **nổi sinh** (hoặc **hiệp lực**) tiếp cận, dựa trên thực tế rằng hành vi kết hợp của nhiều tác tử tương đối đơn giản có thể tạo ra hành vi tổng thể phức tạp hơn (hoặc thông minh hơn) của toàn hệ thống. Về mặt lý thuyết, cách tiếp cận này dựa trên các nguyên lý của [Trí tuệ tập thể](https://en.wikipedia.org/wiki/Collective_intelligence), [Thuyết nổi sinh](https://en.wikipedia.org/wiki/Emergentism) và [Điều khiển học tiến hóa](https://en.wikipedia.org/wiki/Global_brain), cho rằng các hệ thống ở cấp cao hơn nhận được một giá trị gia tăng nào đó khi được kết hợp đúng cách từ các hệ thống cấp thấp hơn (cái gọi là *nguyên lý chuyển tiếp siêu hệ thống*).

## [Bài kiểm tra trước bài giảng](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Hướng nghiên cứu **Hệ thống đa tác tử** đã xuất hiện trong AI vào thập niên 1990 nhằm đáp ứng sự phát triển của Internet và các hệ thống phân tán. Một trong những giáo trình AI kinh điển, [Trí tuệ nhân tạo: Cách tiếp cận hiện đại](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), trình bày góc nhìn về AI cổ điển từ quan điểm của hệ thống đa tác tử.

Trọng tâm của cách tiếp cận đa tác tử là khái niệm **Tác tử** — một thực thể tồn tại trong một **môi trường**, mà nó có thể nhận biết và tác động lên. Đây là một định nghĩa rất rộng, và có nhiều loại cũng như cách phân loại tác tử khác nhau:

* Theo khả năng suy luận:
   - **Phản ứng** các tác tử thường có hành vi đơn giản kiểu yêu cầu–phản hồi
   - **Suy luận** các tác tử sử dụng một dạng suy luận logic/và/hoặc khả năng lập kế hoạch
* Theo nơi tác tử thực thi mã:
   - **Tĩnh** các tác tử hoạt động trên một nút mạng chuyên dụng
   - **Di động** các tác tử có thể di chuyển mã của chúng giữa các nút mạng
* Theo hành vi:
   - **Tác tử thụ động** không có mục tiêu cụ thể. Các tác tử này có thể phản ứng với kích thích bên ngoài, nhưng không tự khởi tạo hành động nào. 
   - **Tác tử chủ động** có một số mục tiêu mà chúng theo đuổi
   - **Tác tử nhận thức** thực hiện việc lập kế hoạch và suy luận phức tạp

Ngày nay, hệ thống đa tác tử được sử dụng trong nhiều ứng dụng:

* Trong trò chơi, nhiều nhân vật không phải người chơi sử dụng một dạng AI nào đó và có thể được xem là các tác tử thông minh
* Trong sản xuất video, việc kết xuất các cảnh 3D phức tạp có đám đông thường được thực hiện bằng mô phỏng đa tác tử
* Trong mô hình hóa hệ thống, cách tiếp cận đa tác tử được dùng để mô phỏng hành vi của một mô hình phức tạp. Ví dụ, cách tiếp cận đa tác tử đã được sử dụng thành công để dự đoán sự lây lan của bệnh COVID-19 trên toàn thế giới. Cách tiếp cận tương tự có thể dùng để mô hình hóa giao thông trong thành phố và xem hệ thống phản ứng thế nào trước những thay đổi về luật giao thông.
* Trong các hệ thống tự động hóa phức tạp, mỗi thiết bị có thể hoạt động như một tác tử độc lập, giúp toàn bộ hệ thống bớt nguyên khối và vững chắc hơn.

Chúng ta sẽ không đi sâu quá nhiều vào hệ thống đa tác tử, nhưng hãy xem xét một ví dụ về **Mô hình hóa đa tác tử**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) là một môi trường mô hình hóa đa tác tử dựa trên phiên bản đã được chỉnh sửa của [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) ngôn ngữ lập trình. Ngôn ngữ này được phát triển để dạy các khái niệm lập trình cho trẻ em và cho phép bạn điều khiển một tác tử có tên là **rùa**, có thể di chuyển và để lại dấu vết. Nhờ vậy, ta có thể tạo ra các hình hình học phức tạp, đây là cách trực quan để hiểu hành vi của một tác tử.

Trong NetLogo, ta có thể tạo nhiều rùa bằng cách sử dụng lệnh `create-turtles` này. Sau đó, ta có thể ra lệnh cho tất cả rùa thực hiện một số hành động (trong ví dụ bên dưới, mỗi con rùa tiến lên 10 bước):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Dĩ nhiên, sẽ không thú vị nếu tất cả rùa đều làm cùng một việc, vì vậy ta có thể `ask` chia rùa thành các nhóm, ví dụ như những con ở gần một điểm nhất định. Ta cũng có thể tạo các rùa thuộc những *giống* khác nhau bằng lệnh `breed [cats cat]` này. Ở đây `cat` là tên của một giống, và ta cần chỉ định cả từ ở dạng số ít lẫn số nhiều, vì các lệnh khác nhau dùng các dạng khác nhau để dễ phân biệt.

> ✅ Chúng ta sẽ không học bản thân ngôn ngữ NetLogo ở đây — nếu muốn tìm hiểu thêm, bạn có thể xem tài liệu tuyệt vời [Từ điển NetLogo tương tác dành cho người mới bắt đầu](https://ccl.northwestern.edu/netlogo/bind/) này.

Bạn có thể [tải xuống](https://ccl.northwestern.edu/netlogo/download.shtml) và cài đặt NetLogo để dùng thử.

### Thư viện mô hình

Một điều tuyệt vời về NetLogo là nó có thư viện các mô hình hoạt động sẵn để bạn dùng thử. Hãy vào **Tệp &rightarrow; Thư viện mô hình**, để chọn trong nhiều danh mục mô hình.

<img alt="NetLogo Models Library" src="../../../../../translated_images/vi/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Ảnh chụp màn hình thư viện mô hình của Dmitry Soshnikov

Bạn có thể mở một trong các mô hình, chẳng hạn như **Sinh học &rightarrow; Chuyển động theo đàn**.

### Các nguyên lý chính

Sau khi mở mô hình, bạn sẽ thấy màn hình chính của NetLogo. Đây là một mô hình mẫu mô tả quần thể sói và cừu trong điều kiện tài nguyên hữu hạn là (cỏ).

![Màn hình chính của NetLogo](../../../../../translated_images/vi/NetLogo-Main.32653711ec1a01b3.webp)

> Ảnh chụp màn hình của Dmitry Soshnikov

Trên màn hình này, bạn có thể thấy:

* Phần **Giao diện** bao gồm:
  - Trường chính, nơi tất cả tác tử sinh sống
  - Các điều khiển khác nhau: nút, thanh trượt, v.v.
  - Đồ thị mà bạn có thể dùng để hiển thị các tham số của mô phỏng
* Thẻ **Mã** chứa trình soạn thảo, nơi bạn có thể nhập chương trình NetLogo

Trong hầu hết trường hợp, giao diện sẽ có một nút **Thiết lập** để khởi tạo trạng thái mô phỏng và một nút **Chạy** để bắt đầu thực thi. Các nút này được xử lý bởi những trình xử lý tương ứng trong mã, trông như sau:

```netlogo
to go
...
end
```

Thế giới NetLogo gồm các đối tượng sau:

* **Tác tử** (rùa) có thể di chuyển trên trường và làm việc gì đó. Bạn điều khiển tác tử bằng cú pháp `ask turtles [...]` và mã trong ngoặc được thực thi bởi tất cả tác tử trong *chế độ rùa*.
* **Ô** là các vùng vuông của trường, nơi tác tử sinh sống. Bạn có thể tham chiếu đến tất cả tác tử trên cùng một ô, hoặc thay đổi màu ô cùng một số thuộc tính khác. Bạn cũng có thể dùng `ask patches` để thực hiện một việc gì đó.
* **Quan sát viên** là một tác tử duy nhất điều khiển thế giới. Tất cả trình xử lý nút được thực thi trong *chế độ quan sát viên*.

> **Lưu ý:** Trong NetLogo, `ask` gửi lệnh đến từng tác tử trong một nhóm (chẳng hạn như tất cả rùa) lần lượt từng con theo thứ tự ngẫu nhiên, chứ không phải tất cả cùng lúc. Thứ tự có thể ảnh hưởng đến kết quả (xem [hướng dẫn lập trình NetLogo](https://docs.netlogo.org/programming.html#ask)). Dù vậy, chỉ cần viết một ít mã cho từng tác tử riêng lẻ cũng đủ để tạo ra hành vi phức tạp cho toàn bộ mô phỏng.

### Chuyển động theo đàn

Để làm ví dụ về hành vi đa tác tử, hãy xem xét hiện tượng **[Chuyển động theo đàn](https://en.wikipedia.org/wiki/Flocking_(behavior))**. Đây là một kiểu hình phức tạp rất giống cách đàn chim bay. Khi quan sát chúng bay, bạn có thể nghĩ rằng chúng tuân theo một thuật toán tập thể nào đó, hoặc sở hữu một dạng *trí tuệ tập thể*. Tuy nhiên, hành vi phức tạp này xuất hiện khi mỗi tác tử riêng lẻ (trong trường hợp này là một *con chim*) chỉ quan sát một số tác tử khác ở khoảng cách gần và tuân theo ba quy tắc đơn giản:

* **Căn chỉnh** - nó điều chỉnh hướng bay về hướng trung bình của các tác tử lân cận
* **Gắn kết** - nó cố gắng di chuyển về vị trí trung bình của các tác tử lân cận (*lực hút tầm xa*)
* **Tách biệt** - khi đến quá gần những con chim khác, nó cố gắng di chuyển ra xa (*lực đẩy tầm gần*)

Bạn có thể chạy ví dụ về chuyển động theo đàn và quan sát hành vi. Bạn cũng có thể điều chỉnh các tham số như *mức độ tách biệt*, hoặc *phạm vi quan sát*, quy định khoảng cách mỗi con chim có thể nhìn thấy. Lưu ý rằng nếu giảm phạm vi quan sát xuống 0, tất cả chim sẽ bị mù và hiện tượng chuyển động theo đàn chấm dứt. Nếu giảm mức độ tách biệt xuống 0, tất cả chim sẽ tụ lại thành một đường thẳng.

> ✅ Chuyển sang thẻ **Mã** và xem ba quy tắc chuyển động theo đàn (căn chỉnh, gắn kết và tách biệt) được triển khai trong mã ở đâu. Hãy chú ý rằng ta chỉ tham chiếu đến những tác tử nằm trong tầm nhìn.

### Các mô hình khác nên xem

Có thêm một vài mô hình thú vị mà bạn có thể thử nghiệm:

* **Nghệ thuật &rightarrow; Pháo hoa** cho thấy pháo hoa có thể được xem là hành vi tập thể của các luồng pháo hoa riêng lẻ
* **Khoa học xã hội &rightarrow; Giao thông cơ bản** và **Khoa học xã hội &rightarrow; Giao thông dạng lưới** mô phỏng giao thông thành phố trên lưới 1D và 2D, có hoặc không có đèn giao thông. Mỗi chiếc xe trong mô phỏng tuân theo các quy tắc sau:
   - Nếu khoảng trống phía trước không có vật cản — tăng tốc (đến tốc độ tối đa nhất định)
   - Nếu thấy chướng ngại vật phía trước — phanh (và bạn có thể điều chỉnh khoảng cách mà người lái xe nhìn thấy)
* **Khoa học xã hội &rightarrow; Tiệc tùng** cho thấy mọi người tụ tập thành nhóm trong một bữa tiệc cocktail. Bạn có thể tìm ra tổ hợp tham số giúp mức độ hạnh phúc của nhóm tăng nhanh nhất.

Như bạn thấy qua các ví dụ này, mô phỏng đa tác tử có thể là một cách hữu ích để hiểu hành vi của một hệ thống phức tạp gồm các cá thể tuân theo cùng một logic hoặc logic tương tự. Nó cũng có thể được dùng để điều khiển các tác tử ảo, chẳng hạn như [NPC](https://en.wikipedia.org/wiki/NPC) trong trò chơi máy tính hoặc các tác tử trong thế giới hoạt hình 3D.

## Tác tử suy luận

Các tác tử được mô tả ở trên rất đơn giản, phản ứng với những thay đổi trong môi trường bằng một dạng thuật toán nào đó. Vì vậy, chúng là các tác tử **phản ứng**. Tuy nhiên, đôi khi tác tử có thể suy luận và lập kế hoạch hành động; khi đó chúng được gọi là tác tử **suy luận**.

Một ví dụ giả định là một tác tử cá nhân được yêu cầu lập kế hoạch cho chuyến đi. Tác tử có thể liên hệ với các tác tử khác mà nó được phép sử dụng, chẳng hạn như tác tử hãng hàng không và khách sạn, để tìm chuyến bay còn chỗ và giá khách sạn, rồi thử thương lượng mức giá tốt. Trước khi đặt chỗ hoặc thanh toán bất cứ thứ gì, tác tử cần trình bày kế hoạch cho chủ nhân và chờ phê duyệt rõ ràng. Quyền truy cập và hành động của tác tử cần được giới hạn ở những gì nhiệm vụ đòi hỏi.

Để làm được điều đó, các tác tử cần **giao tiếp**. Để giao tiếp thành công, chúng cần:

* Một số **ngôn ngữ tiêu chuẩn để trao đổi tri thức**, chẳng hạn như [Định dạng trao đổi tri thức](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) và [Ngôn ngữ truy vấn và thao tác tri thức](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Các ngôn ngữ này được thiết kế dựa trên [thuyết hành động ngôn từ](https://en.wikipedia.org/wiki/Speech_act).
* Các ngôn ngữ đó cũng cần có một số **giao thức đàm phán**, dựa trên các **kiểu đấu giá**.
* Một **bản thể luận chung** để sử dụng, sao cho các tác tử cùng nói đến những khái niệm giống nhau và hiểu ngữ nghĩa của chúng
* Một cách để **khám phá** khả năng của các tác tử khác nhau, cũng dựa trên một dạng bản thể luận nào đó

Tác tử suy luận phức tạp hơn nhiều so với tác tử phản ứng, vì chúng không chỉ phản ứng với những thay đổi trong môi trường mà còn cần có khả năng *khởi tạo* hành động. Một trong những kiến trúc được đề xuất cho tác tử suy luận là kiến trúc Niềm tin–Mong muốn–Ý định, gọi tắt là (BDI) tác tử:

* **Niềm tin** tạo thành tập hợp tri thức về môi trường của tác tử. Tập hợp này có thể được cấu trúc dưới dạng cơ sở tri thức hoặc tập hợp quy tắc mà tác tử có thể áp dụng cho một tình huống cụ thể trong môi trường.
* **Mong muốn** xác định điều tác tử muốn làm, tức là các mục tiêu của nó. Ví dụ, mục tiêu của tác tử trợ lý cá nhân ở trên là lập kế hoạch cho một chuyến đi được chủ nhân chấp thuận, còn mục tiêu của tác tử khách sạn là tối đa hóa lợi nhuận.
* **Ý định** là những hành động cụ thể mà tác tử dự định thực hiện để đạt được mục tiêu. Hành động thường làm thay đổi môi trường và dẫn đến việc giao tiếp với các tác tử khác.

Có một số nền tảng để xây dựng hệ thống đa tác tử, chẳng hạn như [JADE](https://jade.tilab.com/). [Bài viết này](https://arxiv.org/pdf/2007.08961) tổng quan về các nền tảng đa tác tử, cùng với lịch sử sơ lược của hệ thống đa tác tử và các kịch bản sử dụng khác nhau.

## Kết luận

Hệ thống đa tác tử có thể có nhiều hình thức rất khác nhau và được sử dụng trong nhiều ứng dụng. 
Tất cả đều có xu hướng tập trung vào hành vi đơn giản hơn của từng tác tử riêng lẻ, rồi tạo ra hành vi phức tạp hơn cho toàn hệ thống nhờ **hiệu ứng hiệp lực**.

## 🚀 Thử thách

Hãy áp dụng bài học này vào thực tế và thử hình dung một hệ thống đa tác tử có thể giải quyết một vấn đề. Chẳng hạn, hệ thống đa tác tử cần làm gì để tối ưu hóa lộ trình xe buýt trường học? Nó có thể hoạt động thế nào trong một tiệm bánh?

## [Bài kiểm tra sau bài giảng](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Ôn tập & tự học

Tìm hiểu việc sử dụng loại hệ thống này trong ngành công nghiệp. Chọn một lĩnh vực như sản xuất hoặc ngành trò chơi điện tử và khám phá cách hệ thống đa tác tử có thể được dùng để giải quyết những vấn đề đặc thù.

## [Bài tập NetLogo](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->