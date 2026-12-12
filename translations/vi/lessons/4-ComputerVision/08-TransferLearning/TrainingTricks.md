# Thủ thuật huấn luyện học sâu

Khi mạng nơ-ron càng sâu, quá trình huấn luyện chúng càng trở nên khó khăn. Một vấn đề lớn được gọi là [gradient biến mất](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) hoặc [gradient bùng nổ](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Bài viết này](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) giới thiệu khá rõ về những vấn đề đó.

Để huấn luyện mạng sâu hiệu quả hơn, có thể áp dụng một số kỹ thuật.

## Giữ các giá trị trong khoảng hợp lý

Để các phép tính số ổn định hơn, ta muốn bảo đảm mọi giá trị trong mạng nơ-ron đều nằm trong một phạm vi hợp lý, thường là [-1..1] hoặc [0..1]. Đây không phải là yêu cầu quá nghiêm ngặt, nhưng các phép tính dấu phẩy động có đặc tính là không thể thao tác chính xác đồng thời với các giá trị có độ lớn khác nhau. Ví dụ, nếu cộng 10<sup>-10</sup> và 10<sup>10</sup>, ta có thể nhận được 10<sup>10</sup>, vì giá trị nhỏ hơn sẽ được “chuyển đổi” sang cùng bậc với giá trị lớn hơn, khiến phần định trị bị mất.

Hầu hết các hàm kích hoạt đều có tính phi tuyến quanh [-1..1], vì vậy việc đưa mọi dữ liệu đầu vào về phạm vi [-1..1] hoặc [0..1] là hợp lý.

## Khởi tạo trọng số ban đầu

Lý tưởng nhất là các giá trị vẫn nằm trong cùng một phạm vi sau khi truyền qua các lớp mạng. Vì vậy, điều quan trọng là khởi tạo trọng số sao cho giữ nguyên phân phối của các giá trị.

Phân phối chuẩn **N(0,1)** không phải là ý hay, bởi nếu ta có *n* đầu vào thì độ lệch chuẩn của đầu ra sẽ là *&radic;n*, và các giá trị có khả năng vượt ra ngoài khoảng [0..1] .

Các phương pháp khởi tạo sau thường được sử dụng:

 * Phân phối đều -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** đảm bảo rằng với các đầu vào có trung bình bằng 0 và độ lệch chuẩn bằng 1, cùng một giá trị trung bình/và độ lệch chuẩn sẽ được duy trì
 * **N(0,&radic;2/(n_in+n_out))** -- còn gọi là **khởi tạo Xavier** (`glorot`), phương pháp này giúp giữ tín hiệu trong phạm vi hợp lý khi truyền xuôi lẫn truyền ngược

## Chuẩn hóa theo lô

Ngay cả khi khởi tạo trọng số phù hợp, trong quá trình huấn luyện, trọng số vẫn có thể trở nên rất lớn hoặc rất nhỏ, khiến tín hiệu nằm ngoài phạm vi phù hợp. Ta có thể đưa tín hiệu trở lại phạm vi bằng cách sử dụng một trong các kỹ thuật **chuẩn hóa** . Có một số kỹ thuật như vậy (Chuẩn hóa trọng số, Chuẩn hóa lớp), nhưng kỹ thuật được dùng phổ biến nhất là Chuẩn hóa theo lô.

Ý tưởng của **chuẩn hóa theo lô** là xét tất cả các giá trị trong lô nhỏ rồi thực hiện chuẩn hóa (tức là trừ đi giá trị trung bình và chia cho độ lệch chuẩn) dựa trên các giá trị đó. Kỹ thuật này được triển khai dưới dạng một lớp mạng thực hiện chuẩn hóa sau khi áp dụng trọng số nhưng trước hàm kích hoạt. Nhờ đó, ta có thể đạt độ chính xác cuối cùng cao hơn và huấn luyện nhanh hơn.

Đây là [bài báo gốc](https://arxiv.org/pdf/1502.03167.pdf) về chuẩn hóa theo lô, [phần giải thích trên Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization)và [một bài viết blog giới thiệu hay](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (và bài viết [bằng tiếng Nga](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** là một kỹ thuật thú vị, loại bỏ ngẫu nhiên một tỷ lệ nơ-ron nhất định trong quá trình huấn luyện. Kỹ thuật này cũng được triển khai dưới dạng một lớp với một tham số (tỷ lệ nơ-ron cần loại bỏ, thường là 10%-50%), và trong quá trình huấn luyện, nó đặt ngẫu nhiên một số phần tử của vector đầu vào thành 0 trước khi chuyển vector đó đến lớp tiếp theo.

Dù ý tưởng này nghe có vẻ lạ, bạn có thể xem tác động của dropout lên quá trình huấn luyện bộ phân loại chữ số MNIST trong [`Dropout.ipynb`](Dropout.ipynb) sổ tay. Kỹ thuật này tăng tốc quá trình huấn luyện và giúp đạt độ chính xác cao hơn với ít epoch huấn luyện hơn.

Có thể giải thích tác động này theo một số cách:

 * Có thể xem đây là yếu tố gây nhiễu ngẫu nhiên cho mô hình, giúp quá trình tối ưu thoát khỏi cực tiểu cục bộ
 * Cũng có thể xem đây là *trung bình hóa mô hình ngầm*, vì có thể nói rằng trong quá trình dropout, ta đang huấn luyện một mô hình hơi khác

> *Một số người nói rằng khi người say cố học điều gì đó, sáng hôm sau họ sẽ nhớ tốt hơn người tỉnh táo, vì bộ não có một số nơ-ron hoạt động kém sẽ cố gắng thích nghi tốt hơn để nắm bắt ý nghĩa. Chúng tôi chưa tự kiểm chứng điều này có đúng hay không*

## Ngăn chặn quá khớp

Một khía cạnh rất quan trọng của học sâu là có thể ngăn chặn [quá khớp](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Dù có thể muốn sử dụng một mô hình mạng nơ-ron rất mạnh, ta luôn cần cân bằng số lượng tham số của mô hình với số lượng mẫu huấn luyện.

> Hãy chắc chắn rằng bạn hiểu khái niệm [quá khớp](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) mà chúng ta đã giới thiệu trước đó!

Có một số cách để ngăn chặn quá khớp:

 * Dừng sớm -- liên tục theo dõi lỗi trên tập xác thực và dừng huấn luyện khi lỗi xác thực bắt đầu tăng.
 * Suy giảm trọng số tường minh / Chính quy hóa -- thêm một khoản phạt vào hàm mất mát đối với các giá trị tuyệt đối lớn của trọng số, nhằm ngăn mô hình cho ra kết quả rất thiếu ổn định
 * Trung bình hóa mô hình -- huấn luyện nhiều mô hình rồi lấy trung bình các kết quả. Cách này giúp giảm phương sai.
 * Dropout (Trung bình hóa mô hình ngầm)

## Bộ tối ưu / Thuật toán huấn luyện

Một khía cạnh quan trọng khác của quá trình huấn luyện là chọn thuật toán huấn luyện phù hợp. Dù phương pháp **gradient descent** cổ điển là một lựa chọn hợp lý, đôi khi phương pháp này quá chậm hoặc gây ra các vấn đề khác.

Trong học sâu, ta sử dụng **Stochastic Gradient Descent** (SGD), tức là phương pháp gradient descent được áp dụng trên các lô nhỏ lấy ngẫu nhiên từ tập huấn luyện. Trọng số được điều chỉnh theo công thức sau:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Động lượng

Trong **SGD có động lượng**, ta giữ lại một phần gradient từ các bước trước. Điều này giống như khi ta đang di chuyển theo một hướng với quán tính, rồi bị tác động theo hướng khác: quỹ đạo không đổi ngay lập tức mà vẫn giữ lại một phần chuyển động ban đầu. Ở đây, ta đưa vào một vector khác v để biểu diễn *vận tốc*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Ở đây, tham số &gamma; cho biết mức độ ta tính đến quán tính: &gamma;=0 tương ứng với SGD cổ điển; &gamma;=1 là phương trình chuyển động thuần túy.

### Adam, Adagrad, v.v.

Vì trong mỗi lớp, ta nhân tín hiệu với một ma trận W<sub>i</sub>, tùy thuộc vào ||W<sub>i</sub>||, gradient có thể suy giảm và tiến gần đến 0 hoặc tăng không giới hạn. Đây là bản chất của vấn đề gradient/bùng nổ và biến mất.

Một trong những cách giải quyết vấn đề này là chỉ sử dụng hướng của gradient trong công thức và bỏ qua độ lớn tuyệt đối, tức là

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), trong đó ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Thuật toán này được gọi là **Adagrad**. Các thuật toán khác sử dụng cùng ý tưởng: **RMSProp**, **Adam**

> **Adam** được xem là một thuật toán rất hiệu quả cho nhiều ứng dụng, vì vậy nếu bạn không chắc nên dùng thuật toán nào thì hãy dùng Adam.

### Cắt gradient

Cắt gradient là phần mở rộng của ý tưởng trên. Khi ||&nabla;&lagran;|| &le; &theta;, ta dùng gradient ban đầu để tối ưu hóa trọng số; còn khi ||&nabla;&lagran;|| > &theta; - ta chia gradient cho chuẩn của nó. Ở đây, &theta; là một tham số; trong hầu hết trường hợp, ta có thể chọn &theta;=1 hoặc &theta;=10.

### Giảm dần tốc độ học

Thành công trong huấn luyện thường phụ thuộc vào tham số tốc độ học &eta;. Có thể suy ra rằng giá trị &eta; lớn hơn sẽ giúp huấn luyện nhanh hơn, điều ta thường mong muốn ở giai đoạn đầu của quá trình huấn luyện; sau đó, giá trị &eta; nhỏ hơn sẽ cho phép ta tinh chỉnh mạng. Vì vậy, trong hầu hết trường hợp, ta muốn giảm &eta; trong quá trình huấn luyện.

Có thể thực hiện việc này bằng cách nhân &eta; với một số (ví dụ 0.98) sau mỗi epoch huấn luyện, hoặc bằng cách sử dụng một **lịch trình tốc độ học**.

## Các kiến trúc mạng khác nhau

Việc chọn kiến trúc mạng phù hợp cho bài toán của bạn có thể khá khó. Thông thường, ta sẽ chọn một kiến trúc đã được chứng minh là hoạt động tốt cho tác vụ cụ thể của mình (hoặc một tác vụ tương tự). Đây là [phần tổng quan hay](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) về các kiến trúc mạng nơ-ron dùng cho thị giác máy tính.

> Điều quan trọng là chọn kiến trúc đủ mạnh cho số lượng mẫu huấn luyện mà ta có. Chọn mô hình quá mạnh có thể dẫn đến [quá khớp](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Một cách hay khác là sử dụng kiến trúc có thể tự điều chỉnh theo mức độ phức tạp cần thiết. Ở một mức độ nào đó, các kiến trúc **ResNet** và **Inception** có khả năng tự điều chỉnh. [Tìm hiểu thêm về các kiến trúc thị giác máy tính](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->