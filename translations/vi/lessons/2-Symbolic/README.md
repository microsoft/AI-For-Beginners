# Biểu diễn tri thức và hệ chuyên gia

![Tóm tắt nội dung về AI biểu tượng](../../../../translated_images/vi/ai-symbolic.715a30cb610411a6.webp)

> Bản sketchnote của [Tomomi Imura](https://twitter.com/girlie_mac)

Nỗ lực phát triển trí tuệ nhân tạo bắt nguồn từ việc tìm kiếm tri thức để hiểu thế giới giống như cách con người làm. Nhưng làm thế nào để thực hiện điều đó?

## [Câu đố trước bài học](https://ff-quizzes.netlify.app/en/ai/quiz/3)

Trong những ngày đầu của AI, phương pháp từ trên xuống để tạo ra các hệ thống thông minh (được thảo luận trong bài học trước) rất phổ biến. Ý tưởng là trích xuất tri thức từ con người thành một dạng mà máy có thể đọc được, rồi dùng nó để tự động giải quyết vấn đề. Phương pháp này dựa trên hai ý tưởng lớn:

* Biểu diễn tri thức
* Suy luận

## Biểu diễn tri thức

Một trong những khái niệm quan trọng của AI biểu tượng là **tri thức**. Điều quan trọng là phân biệt tri thức với *thông tin* hoặc *dữ liệu*. Ví dụ, ta có thể nói sách chứa tri thức, vì ta có thể nghiên cứu sách và trở thành chuyên gia. Tuy nhiên, những gì sách chứa thực ra được gọi là *dữ liệu*, và bằng cách đọc sách, rồi tích hợp dữ liệu này vào mô hình thế giới của mình, ta chuyển dữ liệu thành tri thức.

> ✅ **Tri thức** là thứ được chứa trong đầu chúng ta và thể hiện sự hiểu biết của chúng ta về thế giới. Tri thức thu được thông qua một quá trình **học tập** chủ động, tích hợp những mẩu thông tin chúng ta tiếp nhận vào mô hình thế giới đang được hình thành trong đầu.

Thông thường, chúng ta không định nghĩa tri thức một cách nghiêm ngặt mà liên hệ nó với các khái niệm khác có liên quan bằng cách sử dụng [Tháp DIKW](https://en.wikipedia.org/wiki/DIKW_pyramid). Tháp này bao gồm các khái niệm sau:

* **Dữ liệu** là thứ được thể hiện trên phương tiện vật lý, chẳng hạn như văn bản viết hoặc lời nói. Dữ liệu tồn tại độc lập với con người và có thể được truyền giữa mọi người.
* **Thông tin** là cách chúng ta diễn giải dữ liệu trong đầu. Ví dụ, khi nghe từ *máy tính*, chúng ta hiểu phần nào đó về nó.
* **Tri thức** là thông tin được tích hợp vào mô hình thế giới của chúng ta. Ví dụ, khi đã biết máy tính là gì, chúng ta bắt đầu hình dung được cách nó hoạt động, giá bao nhiêu và có thể dùng vào việc gì. Mạng lưới các khái niệm liên kết với nhau này tạo thành tri thức của chúng ta.
* **Trí tuệ** là một cấp độ khác trong sự hiểu biết của chúng ta về thế giới, và thể hiện *siêu tri thức*, ví dụ như hiểu biết về cách thức và thời điểm nên sử dụng tri thức.

<img src="../../../../translated_images/vi/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Hình ảnh [từ Wikipedia](https://commons.wikimedia.org/w/index.php?curid=37705247), bởi Longlivetheux - Tác phẩm của chính tác giả, CC BY-SA 4.0*

Vì vậy, vấn đề của **biểu diễn tri thức** là tìm ra cách hiệu quả để biểu diễn tri thức bên trong máy tính dưới dạng dữ liệu, sao cho máy có thể tự động sử dụng. Có thể hình dung đây là một phổ:

![Phổ biểu diễn tri thức](../../../../translated_images/vi/knowledge-spectrum.b60df631852c0217.webp)

> Hình ảnh của [Dmitry Soshnikov](http://soshnikov.com)

* Ở bên trái là những dạng biểu diễn tri thức rất đơn giản mà máy tính có thể sử dụng hiệu quả. Dạng đơn giản nhất là dạng thuật toán, trong đó tri thức được biểu diễn bằng một chương trình máy tính. Tuy nhiên, đây không phải cách tốt nhất để biểu diễn tri thức vì nó thiếu linh hoạt. Tri thức trong đầu chúng ta thường không mang tính thuật toán.
* Ở bên phải là những dạng biểu diễn như văn bản ngôn ngữ tự nhiên. Đây là dạng mạnh mẽ nhất, nhưng không thể dùng để suy luận tự động.

> ✅ Hãy dành một phút suy nghĩ xem bạn biểu diễn tri thức trong đầu và chuyển nó thành ghi chú như thế nào. Có định dạng cụ thể nào giúp bạn ghi nhớ tốt không?

## Phân loại các cách biểu diễn tri thức trên máy tính

Ta có thể phân loại các phương pháp biểu diễn tri thức trên máy tính thành những nhóm sau:

* **Biểu diễn dạng mạng** dựa trên thực tế rằng trong đầu chúng ta có một mạng lưới các khái niệm liên kết với nhau. Ta có thể thử tái tạo những mạng lưới tương tự dưới dạng đồ thị trong máy tính — cái gọi là **mạng ngữ nghĩa**.

1. **Bộ ba Đối tượng-Thuộc tính-Giá trị** hoặc **cặp thuộc tính-giá trị**. Vì một đồ thị có thể được biểu diễn trong máy tính dưới dạng danh sách các nút và cạnh, ta có thể biểu diễn mạng ngữ nghĩa bằng danh sách các bộ ba gồm đối tượng, thuộc tính và giá trị. Ví dụ, ta lập các bộ ba sau về ngôn ngữ lập trình:

Đối tượng | Thuộc tính | Giá trị
-------|-----------|------
Python | là | Ngôn ngữ định kiểu động
Python | được sáng tạo bởi | Guido van Rossum
Python | cú pháp khối lệnh | thụt lề
Ngôn ngữ định kiểu động | liên kết | kiểu với giá trị tại thời điểm chạy

> ✅ Hãy nghĩ xem có thể dùng các bộ ba để biểu diễn những loại tri thức khác như thế nào.

2. **Biểu diễn phân cấp** nhấn mạnh thực tế rằng chúng ta thường tạo ra một hệ thống phân cấp các đối tượng trong đầu. Ví dụ, ta biết chim hoàng yến là chim và mọi loài chim đều có cánh. Ta cũng biết phần nào chim hoàng yến thường có màu gì và tốc độ bay của chúng.

   - **Biểu diễn khung** dựa trên việc biểu diễn mỗi đối tượng hoặc lớp đối tượng dưới dạng một **khung** bao gồm các **ô**. Các ô có thể có giá trị mặc định, giới hạn giá trị hoặc thủ tục được lưu trữ để gọi khi cần lấy giá trị của một ô. Tất cả các khung tạo thành một hệ thống phân cấp tương tự hệ thống phân cấp đối tượng trong các ngôn ngữ lập trình hướng đối tượng.
   - **Kịch bản** là một dạng khung đặc biệt biểu diễn những tình huống phức tạp có thể diễn tiến theo thời gian.

**Python**

Ô | Giá trị | Giá trị mặc định | Khoảng |
-----|-------|---------------|----------|
Tên | Python | | |
Là một | Ngôn ngữ định kiểu động | | |
Kiểu viết biến | | CamelCase | |
Độ dài chương trình | | | 5–5000 dòng |
Cú pháp khối lệnh | Thụt lề | | |

3. **Biểu diễn thủ tục** dựa trên việc biểu diễn tri thức bằng danh sách các hành động có thể thực thi khi một điều kiện nhất định xảy ra.
   - Các luật sản xuất là những câu lệnh nếu-thì cho phép ta rút ra kết luận. Ví dụ, một luật đồ chơi có thể nói rằng **NẾU** một con vật có lông vũ **THÌ** phân loại nó là chim. Luật trong thực tế thường có ngoại lệ, vì vậy chuyên gia cần xem xét chúng trước khi hệ thống dựa vào đó.
   - Thuật toán có thể được xem là một dạng biểu diễn thủ tục khác, mặc dù hầu như không bao giờ được dùng trực tiếp trong các hệ thống dựa trên tri thức.

4. **Logic** ban đầu được Aristotle đề xuất như một cách biểu diễn tri thức phổ quát của con người.
   - Logic vị từ, với tư cách là một lý thuyết toán học, quá phong phú để có thể tính toán được; do đó, người ta thường dùng một tập con của nó, chẳng hạn các mệnh đề Horn được sử dụng trong Prolog.
   - Logic mô tả là một họ các hệ thống logic được dùng để biểu diễn và suy luận về hệ thống phân cấp đối tượng cũng như các dạng biểu diễn tri thức phân tán như *web ngữ nghĩa*.

## Hệ chuyên gia

Một trong những thành công ban đầu của AI biểu tượng là cái gọi là **hệ chuyên gia** — những hệ thống máy tính được thiết kế để hoạt động như chuyên gia trong một lĩnh vực vấn đề hạn chế. Chúng dựa trên một **cơ sở tri thức** được trích xuất từ một hoặc nhiều chuyên gia là con người, và có một **bộ máy suy luận** thực hiện một số suy luận dựa trên đó.

![Kiến trúc của con người](../../../../translated_images/vi/arch-human.5d4d35f1bba3ab1c.webp) | ![Hệ thống dựa trên tri thức](../../../../translated_images/vi/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Cấu trúc đơn giản hóa của hệ thần kinh con người | Kiến trúc của một hệ thống dựa trên tri thức

Hệ chuyên gia được xây dựng giống như hệ thống suy luận của con người, bao gồm **trí nhớ ngắn hạn** và **trí nhớ dài hạn**. Tương tự, trong các hệ thống dựa trên tri thức, ta phân biệt các thành phần sau:

* **Bộ nhớ vấn đề**: chứa tri thức về vấn đề đang được giải quyết, tức là nhiệt độ hoặc huyết áp của bệnh nhân, họ có bị viêm hay không, v.v. Tri thức này còn được gọi là **tri thức tĩnh**, vì nó chứa ảnh chụp nhanh những gì ta hiện biết về vấn đề — cái gọi là *trạng thái vấn đề*.
* **Cơ sở tri thức**: biểu diễn tri thức dài hạn về một lĩnh vực vấn đề. Tri thức được trích xuất thủ công từ các chuyên gia là con người và không thay đổi qua mỗi lần tham vấn. Vì cho phép ta chuyển từ trạng thái vấn đề này sang trạng thái khác, nó còn được gọi là **tri thức động**.
* **Bộ máy suy luận**: điều phối toàn bộ quá trình tìm kiếm trong không gian trạng thái vấn đề, đặt câu hỏi cho người dùng khi cần thiết. Nó cũng chịu trách nhiệm tìm ra các luật thích hợp để áp dụng cho từng trạng thái.

Ví dụ, hãy xem xét hệ chuyên gia sau đây dùng các đặc điểm thể chất để xác định một con vật:

![Cây AND-OR](../../../../translated_images/vi/AND-OR-Tree.5592d2c70187f283.webp)

> Hình ảnh của [Dmitry Soshnikov](http://soshnikov.com)

Sơ đồ này được gọi là **cây AND-OR**, và là biểu diễn đồ họa của một tập hợp các luật sản xuất. Vẽ cây rất hữu ích trong giai đoạn đầu trích xuất tri thức từ chuyên gia. Để biểu diễn tri thức bên trong máy tính, sử dụng các luật sẽ thuận tiện hơn:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Bạn có thể nhận thấy mỗi điều kiện ở vế trái của luật và hành động về cơ bản là các bộ ba đối tượng-thuộc tính-giá trị (OAV) . **Bộ nhớ làm việc** chứa tập hợp các bộ ba OAV tương ứng với vấn đề đang được giải quyết. Một **bộ máy luật** tìm các luật có điều kiện thỏa mãn rồi áp dụng chúng, thêm một bộ ba khác vào bộ nhớ làm việc.

> ✅ Hãy tự vẽ cây AND-OR về một chủ đề bạn thích!

### Suy luận tiến và suy luận lùi

Quá trình được mô tả ở trên được gọi là **suy luận tiến**. Quá trình này bắt đầu với một số dữ liệu ban đầu về vấn đề có trong bộ nhớ làm việc, rồi thực hiện vòng lặp suy luận sau:

1. Nếu thuộc tính mục tiêu đã có trong bộ nhớ làm việc — dừng và đưa ra kết quả
2. Tìm tất cả các luật có điều kiện hiện đang thỏa mãn — thu được **tập xung đột** gồm các luật.
3. Thực hiện **giải quyết xung đột** — chọn một luật sẽ được thực thi ở bước này. Có thể có nhiều chiến lược giải quyết xung đột khác nhau:
   - Chọn luật đầu tiên có thể áp dụng trong cơ sở tri thức
   - Chọn một luật ngẫu nhiên
   - Chọn một luật *cụ thể hơn* tức là luật thỏa mãn nhiều điều kiện nhất ở “vế trái” (LHS)
4. Áp dụng luật đã chọn và đưa mẩu tri thức mới vào trạng thái vấn đề
5. Lặp lại từ bước 1.

Tuy nhiên, trong một số trường hợp, ta có thể muốn bắt đầu khi chưa có tri thức nào về vấn đề và đặt câu hỏi để đi đến kết luận. Ví dụ, khi chẩn đoán y khoa, ta thường không thực hiện trước mọi xét nghiệm y tế rồi mới bắt đầu chẩn đoán bệnh nhân. Thay vào đó, ta muốn thực hiện xét nghiệm khi cần đưa ra quyết định.

Quá trình này có thể được mô hình hóa bằng cách sử dụng **suy luận lùi**. Quá trình này được dẫn dắt bởi **mục tiêu** — giá trị thuộc tính mà ta đang tìm kiếm:

1. Chọn tất cả các luật có thể cung cấp giá trị cho mục tiêu (tức là có mục tiêu ở RHS (“vế phải”)) — một tập xung đột
1. Nếu không có luật nào cho thuộc tính này, hoặc có luật yêu cầu hỏi người dùng về giá trị đó, hãy hỏi người dùng; nếu không thì:
1. Dùng chiến lược giải quyết xung đột để chọn một luật mà ta sẽ dùng làm *giả thuyết* — ta sẽ cố chứng minh giả thuyết đó
1. Lặp lại đệ quy quá trình cho mọi thuộc tính trong LHS của luật, cố gắng chứng minh chúng như các mục tiêu
1. Nếu quá trình thất bại ở bất kỳ thời điểm nào, hãy dùng luật khác ở bước 3.

> ✅ Trong những tình huống nào thì suy luận tiến phù hợp hơn? Còn suy luận lùi thì sao?

### Triển khai hệ chuyên gia

Có thể triển khai hệ chuyên gia bằng nhiều công cụ khác nhau:

* Lập trình trực tiếp bằng một ngôn ngữ lập trình bậc cao. Đây không phải ý tưởng tốt nhất, vì ưu điểm chính của hệ thống dựa trên tri thức là tách biệt tri thức khỏi suy luận; về lý thuyết, chuyên gia trong lĩnh vực vấn đề cần có thể viết luật mà không cần hiểu chi tiết về quá trình suy luận
* Sử dụng **vỏ hệ chuyên gia**, tức là một hệ thống được thiết kế riêng để bổ sung tri thức bằng một ngôn ngữ biểu diễn tri thức nào đó.

## ✍️ Bài tập: Suy luận về động vật

Xem [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) để tham khảo ví dụ triển khai hệ chuyên gia suy luận tiến và suy luận lùi.

> **Lưu ý**: Ví dụ này khá đơn giản và chỉ giúp hình dung hệ chuyên gia trông như thế nào. Khi bắt đầu tạo một hệ thống như vậy, bạn sẽ chỉ nhận thấy hành vi có vẻ *thông minh* khi số lượng luật đạt đến một mức nhất định, khoảng hơn 200 luật. Đến một lúc nào đó, các luật trở nên quá phức tạp để ghi nhớ hết; khi ấy, bạn có thể bắt đầu thắc mắc tại sao hệ thống lại đưa ra những quyết định nhất định. Tuy nhiên, đặc điểm quan trọng của hệ thống dựa trên tri thức là bạn luôn có thể *giải thích* chính xác cách đưa ra bất kỳ quyết định nào.

## Bản thể luận và web ngữ nghĩa

Vào cuối thế kỷ 20, có một sáng kiến sử dụng biểu diễn tri thức để chú giải tài nguyên Internet, nhằm giúp tìm được các tài nguyên phù hợp với những truy vấn rất cụ thể. Sáng kiến này được gọi là **Web ngữ nghĩa**, và dựa trên một số khái niệm:

- Một phương pháp biểu diễn tri thức đặc biệt dựa trên **[logic mô tả](https://en.wikipedia.org/wiki/Description_logic)** (DL). Phương pháp này tương tự biểu diễn tri thức bằng khung vì xây dựng hệ thống phân cấp các đối tượng có thuộc tính, nhưng có ngữ nghĩa logic hình thức và khả năng suy luận. Có cả một họ DL cân bằng giữa khả năng biểu đạt và độ phức tạp thuật toán của suy luận.
- Biểu diễn tri thức phân tán, trong đó mọi khái niệm được biểu diễn bằng một mã định danh toàn cục gọi là IRI, cho phép tạo ra các hệ thống phân cấp tri thức trải rộng trên Internet.
- Một họ tiêu chuẩn mô tả tri thức: RDF (Khung mô tả tài nguyên), RDFS (Lược đồ RDF), và OWL (Ngôn ngữ bản thể học Web). RDF có thể được viết bằng nhiều định dạng văn bản, chẳng hạn như Turtle và RDF/XML, vì vậy RDF không bị giới hạn ở XML.

Một khái niệm cốt lõi trong Web ngữ nghĩa là khái niệm về **Bản thể học**. Đây là đặc tả tường minh về một miền vấn đề bằng cách sử dụng một hình thức biểu diễn tri thức chính thức nào đó. Bản thể học đơn giản nhất có thể chỉ là một hệ thống phân cấp các đối tượng trong miền vấn đề, nhưng những bản thể học phức tạp hơn sẽ bao gồm các quy tắc có thể dùng để suy luận.

RDF lưu trữ mỗi sự kiện dưới dạng một **bộ ba**: chủ thể, vị từ, đối tượng. Chủ thể và vị từ thường được xác định bằng IRI, trông giống như địa chỉ web. Đối tượng có thể là IRI hoặc một giá trị thông thường, chẳng hạn như ngày tháng. Ví dụ, các bộ ba minh họa sau đây cho biết ngày tạo và người tạo:

<img src="../../../../translated_images/vi/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ `example.com` mã định danh ngày tạo chỉ mang tính minh họa, không phải thuật ngữ tiêu chuẩn hóa. Mã định danh người tạo là một thuật ngữ thuộc bộ từ vựng Dublin Core.

Các bộ ba RDF tương tự bộ ba đối tượng-thuộc tính-giá trị ở phần trước của bài học, nhưng có tên gọi khác. Chủ thể RDF đóng vai trò của đối tượng trước đó, vị từ đóng vai trò của thuộc tính, còn đối tượng RDF đóng vai trò của giá trị.

Trong trường hợp phức tạp hơn, nếu muốn xác định một danh sách người tạo, ta có thể sử dụng một số cấu trúc dữ liệu được định nghĩa trong RDF.

<img src="../../../../translated_images/vi/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Các sơ đồ phía trên do [Dmitry Soshnikov](http://soshnikov.com)

Tiến trình xây dựng Web ngữ nghĩa phần nào bị chậm lại do sự thành công của các công cụ tìm kiếm và kỹ thuật xử lý ngôn ngữ tự nhiên, vốn cho phép trích xuất dữ liệu có cấu trúc từ văn bản. Tuy nhiên, trong một số lĩnh vực, người ta vẫn nỗ lực đáng kể để duy trì các bản thể học và cơ sở tri thức. Một vài dự án đáng chú ý:

* [WikiData](https://wikidata.org/) là một tập hợp các cơ sở tri thức có thể đọc bằng máy, gắn với Wikipedia. Phần lớn dữ liệu được khai thác từ các *hộp thông tin*, đoạn nội dung có cấu trúc bên trong các trang Wikipedia. Bạn có thể [truy vấn](https://query.wikidata.org/) Wikidata bằng SPARQL, một ngôn ngữ truy vấn đặc biệt dành cho Web ngữ nghĩa. Đây là một truy vấn mẫu hiển thị những màu mắt phổ biến nhất ở người:

```sparql
#defaultView:BubbleChart
SELECT ?eyeColorLabel (COUNT(?human) AS ?count)
WHERE
{
  ?human wdt:P31 wd:Q5.       # human instance-of homo sapiens
  ?human wdt:P1340 ?eyeColor. # human eye-color ?eyeColor
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?eyeColorLabel
```

* [DBpedia](https://www.dbpedia.org/) là một nỗ lực khác tương tự WikiData.

> ✅ Nếu muốn thử nghiệm việc xây dựng bản thể học của riêng mình hoặc mở các bản thể học hiện có, bạn có thể dùng một trình biên tập bản thể học trực quan tuyệt vời có tên là [Protégé](https://protege.stanford.edu/). Hãy tải xuống hoặc sử dụng trực tuyến.

<img src="../../../../translated_images/vi/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Trình biên tập Web Protégé đang mở bản thể học Gia đình Romanov. Ảnh chụp màn hình của Dmitry Soshnikov*

## ✍️ Bài tập: Bản thể học gia đình


Hãy xem [sổ tay về bản thể học gia đình](FamilyOntology.ipynb) để tìm hiểu ví dụ về việc sử dụng các kỹ thuật Web ngữ nghĩa nhằm suy luận về quan hệ gia đình. Ta sẽ lấy một cây gia đình được biểu diễn theo định dạng GEDCOM phổ biến cùng với một bản thể học về quan hệ gia đình, rồi xây dựng đồ thị gồm tất cả các mối quan hệ gia đình cho một nhóm cá nhân nhất định.

## Đồ thị khái niệm Microsoft

Trong hầu hết các trường hợp, bản thể học được tạo dựng cẩn thận bằng tay. Tuy nhiên, cũng có thể **khai thác** bản thể học từ dữ liệu phi cấu trúc, chẳng hạn như văn bản ngôn ngữ tự nhiên.

Một nỗ lực như vậy do Microsoft Research thực hiện, và kết quả là [Đồ thị khái niệm Microsoft](https://www.microsoft.com/en-us/research/project/probase/) (dự án nghiên cứu Probase).

Đây là một tập hợp lớn các thực thể được nhóm lại với nhau bằng cách sử dụng `is-a` quan hệ kế thừa. Nó cho phép trả lời những câu hỏi như “Microsoft là gì?” — chẳng hạn câu trả lời có thể là “một công ty với xác suất 0,87 và một thương hiệu với xác suất 0,75”.

Dự án ban đầu cũng công bố một tệp văn bản có thể tải xuống, chứa các cặp thực thể. Bài tập bên dưới sử dụng ConceptNet thay vì API Microsoft Concept Graph ban đầu.

## ✍️ Bài tập: Đồ thị khái niệm

Hãy thử [sổ tay Concept Graph](MSConceptGraph.ipynb) để khám phá cách các quan hệ trong ConceptNet có thể giúp phân loại bài báo thành một số nhóm.

## Kết luận

Ngày nay, AI thường được xem là từ đồng nghĩa với *Học máy* hoặc *Mạng nơ-ron*. Tuy nhiên, con người cũng có khả năng suy luận tường minh, điều mà hiện nay mạng nơ-ron chưa xử lý được. Trong các dự án thực tế, suy luận tường minh vẫn được sử dụng để thực hiện những tác vụ cần có lời giải thích hoặc cần có khả năng điều chỉnh hành vi của hệ thống một cách có kiểm soát.

## 🚀 Thử thách

Trong sổ tay Bản thể học gia đình đi kèm bài học này, bạn có thể thử nghiệm với các quan hệ gia đình khác. Hãy thử khám phá những mối liên hệ mới giữa mọi người trong cây gia đình.

## [Câu đố sau bài giảng](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Ôn tập & Tự học

Hãy tìm hiểu trên internet để khám phá những lĩnh vực mà con người đã tìm cách định lượng và hệ thống hóa tri thức. Hãy xem Thang phân loại Bloom, rồi ngược dòng lịch sử để tìm hiểu cách con người cố gắng lý giải thế giới của mình. Khám phá công trình của Linnaeus về việc tạo ra hệ thống phân loại sinh vật, và tìm hiểu cách Dmitri Mendeleev xây dựng phương pháp mô tả và phân nhóm các nguyên tố hóa học. Bạn có thể tìm thấy những ví dụ thú vị nào khác?

**Bài tập**: [Xây dựng một bản thể học](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->