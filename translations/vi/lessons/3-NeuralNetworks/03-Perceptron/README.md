# Giới thiệu về mạng nơ-ron: Perceptron

## [Bài trắc nghiệm trước buổi học](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Một trong những nỗ lực đầu tiên nhằm triển khai thứ gì đó tương tự mạng nơ-ron hiện đại được Frank Rosenblatt tại Phòng thí nghiệm Hàng không Cornell thực hiện vào năm 1957. Đây là một phiên bản phần cứng có tên “Mark-1”, được thiết kế để nhận dạng các hình hình học cơ bản như tam giác, hình vuông và hình tròn.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/vi/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/vi/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Hình ảnh [từ Wikipedia](https://en.wikipedia.org/wiki/Perceptron)

Một hình ảnh đầu vào được biểu diễn bằng một mảng tế bào quang điện 20x20, vì vậy mạng nơ-ron có 400 đầu vào và một đầu ra nhị phân. Một mạng đơn giản chứa một nơ-ron, còn được gọi là một **đơn vị logic ngưỡng**. Các trọng số của mạng nơ-ron hoạt động như những biến trở cần được điều chỉnh thủ công trong giai đoạn huấn luyện.

> ✅ Biến trở là một thiết bị cho phép người dùng điều chỉnh điện trở của mạch điện.

> Thời báo New York khi đó viết về perceptron: *phôi thai của một máy tính điện tử mà [the Navy] người ta kỳ vọng sẽ có thể đi, nói, nhìn, viết, tự sinh sản và nhận thức được sự tồn tại của chính nó.*

## Mô hình Perceptron

Giả sử mô hình của chúng ta có N đặc trưng, khi đó vectơ đầu vào sẽ là một vectơ có kích thước N. Perceptron là một mô hình **phân loại nhị phân** tức là nó có thể phân biệt hai lớp dữ liệu đầu vào. Ta giả sử rằng với mỗi vectơ đầu vào x, đầu ra của perceptron sẽ là +1 hoặc -1, tùy thuộc vào lớp. Đầu ra được tính theo công thức:

y(x) = f(w<sup>T</sup>x)

trong đó f là hàm kích hoạt dạng bước

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/vi/activation-func.b4924007c7ce7764.webp"/>

## Huấn luyện Perceptron

Để huấn luyện một perceptron, ta cần tìm một vectơ trọng số w giúp phân loại đúng phần lớn các giá trị, tức là cho ra mức **lỗi**. nhỏ nhất. Lỗi E này được xác định theo **tiêu chí perceptron** như sau:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

trong đó:

* tổng được tính trên những điểm dữ liệu huấn luyện i bị phân loại sai
* x<sub>i</sub> là dữ liệu đầu vào, còn t<sub>i</sub> lần lượt là -1 hoặc +1 đối với các ví dụ âm và dương.

Tiêu chí này được xem là một hàm của trọng số w và ta cần cực tiểu hóa nó. Thông thường, một phương pháp có tên là **hạ gradient** được sử dụng; ta bắt đầu với một số trọng số ban đầu w<sup>(0)</sup>, rồi cập nhật các trọng số ở mỗi bước theo công thức:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Ở đây &eta; là cái gọi là **tốc độ học**, và &nabla;E(w) biểu thị **gradient** của E. Sau khi tính gradient, ta thu được

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Thuật toán trong Python như sau:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## Kết luận

Trong bài học này, bạn đã tìm hiểu về perceptron, một mô hình phân loại nhị phân, và cách huấn luyện mô hình bằng vectơ trọng số.

## 🚀 Thử thách

Nếu muốn thử tự xây dựng perceptron, hãy thử dùng [tài liệu tham khảo thành phần Two-Class Averaged Perceptron](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) trong [trình thiết kế Azure ML](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Bài trắc nghiệm sau buổi học](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Ôn tập & Tự học

Để xem cách dùng perceptron giải quyết một bài toán đơn giản cũng như các vấn đề thực tế, đồng thời tiếp tục tìm hiểu, hãy truy cập [Perceptron](Perceptron.ipynb) sổ tay.

Đây cũng là một [bài viết thú vị về perceptron](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) nữa.

## [Bài tập](lab/README.md)

Trong bài học này, chúng ta đã triển khai perceptron cho tác vụ phân loại nhị phân và dùng nó để phân loại hai chữ số viết tay. Trong bài thực hành này, bạn được yêu cầu giải quyết toàn bộ bài toán phân loại chữ số, tức là xác định chữ số nào có khả năng tương ứng cao nhất với một hình ảnh cho trước.

* [Hướng dẫn](lab/README.md)
* [Sổ tay](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->