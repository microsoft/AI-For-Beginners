# Học tăng cường sâu

Học tăng cường (RL) được xem là một trong những mô hình học máy cơ bản, bên cạnh học có giám sát và học không giám sát. Trong khi học có giám sát dựa vào tập dữ liệu với kết quả đã biết, RL dựa trên **học thông qua thực hành**. Ví dụ, khi lần đầu chơi một trò chơi trên máy tính, chúng ta bắt đầu chơi dù chưa biết luật, và chẳng bao lâu sau có thể cải thiện kỹ năng chỉ bằng cách chơi và điều chỉnh hành vi.

## [Câu đố trước bài học](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Để thực hiện RL, chúng ta cần:

* Một **môi trường** hoặc **trình mô phỏng** đặt ra luật chơi. Chúng ta cần có khả năng chạy thử nghiệm trong trình mô phỏng và quan sát kết quả.
* Một **hàm phần thưởng**, cho biết thử nghiệm của chúng ta thành công đến mức nào. Khi học chơi một trò chơi trên máy tính, phần thưởng sẽ là điểm số cuối cùng.

Tác tử sử dụng phần thưởng để điều chỉnh hành vi qua nhiều lượt chơi, dù không nhất thiết lượt nào cũng tiến bộ. Một số môi trường đưa ra phản hồi sau mỗi hành động, trong khi những môi trường khác chỉ cung cấp phần thưởng thưa thớt hoặc bị trì hoãn. Một phần thưởng đơn lẻ không phải lúc nào cũng cho biết hành động trước đó đóng góp bao nhiêu vào kết quả cuối cùng.

Trong RL, chúng ta thường thực hiện nhiều thử nghiệm. Trong mỗi thử nghiệm, cần cân bằng giữa việc làm theo chiến lược tối ưu đã học được cho đến lúc đó (**khai thác**) và khám phá những trạng thái mới có thể có (**khám phá**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) là phiên bản kế nhiệm được duy trì của OpenAI Gym. Thư viện này cung cấp một giao diện chung cho các môi trường như CartPole và Mountain Car; một số môi trường cần cài đặt thêm gói. Xem [hướng dẫn sử dụng cơ bản](https://gymnasium.farama.org/introduction/basic_usage/) để biết cách thiết lập.

> Các notebook CartPole bên dưới sử dụng Gymnasium. Một notebook dùng TensorFlow và hai notebook dùng PyTorch. Để trực quan hóa tùy chọn, cần có `classic-control` gói bổ sung (`pip install "gymnasium[classic-control]"`) và màn hình hiển thị. Kết quả huấn luyện thay đổi theo từng lần chạy và có thể cần huấn luyện thêm để tác tử giữ thăng bằng cho cây sào.

## Giữ thăng bằng CartPole

Có lẽ tất cả các bạn đều đã thấy những thiết bị giữ thăng bằng hiện đại như *Segway* hoặc *xe scooter tự cân bằng*. Chúng có thể tự động giữ thăng bằng bằng cách điều chỉnh bánh xe để phản ứng với tín hiệu từ gia tốc kế hoặc con quay hồi chuyển. Trong phần này, chúng ta sẽ học cách giải một bài toán tương tự — giữ thăng bằng cho một cây sào. Bài toán này giống với tình huống nghệ sĩ xiếc phải giữ một cây sào thăng bằng trên tay, nhưng ở đây cây sào chỉ chuyển động trong 1D.

Một phiên bản đơn giản hóa của bài toán giữ thăng bằng được gọi là bài toán **CartPole** Trong môi trường cartpole, ta có một thanh trượt nằm ngang có thể di chuyển sang trái hoặc phải, và mục tiêu là giữ một cây sào thẳng đứng trên thanh trượt khi nó di chuyển.

<img alt="a cartpole" src="../../../../../translated_images/vi/cartpole.f52a67f27e058170.webp" width="200"/>

Để tạo và sử dụng môi trường này, chúng ta cần vài dòng mã Python:

```python
import gymnasium as gym
env = gym.make("CartPole-v1")

# The seeds make this random run repeatable.
observation, info = env.reset(seed=42)
env.action_space.seed(42)
done = False
total_reward = 0
while not done:
    action = env.action_space.sample()
    observation, reward, terminated, truncated, info = env.step(action)
    total_reward += reward
    done = terminated or truncated

print(f"Total reward: {total_reward}")
env.close()
```

Mọi môi trường đều có thể được truy cập theo cùng một cách:
* `env.reset()` bắt đầu một lượt chơi. Lệnh này trả về quan sát đầu tiên và một `info` từ điển chứa thông tin bổ sung.
* `env.step(action)` thực hiện một hành động và trả về năm giá trị: quan sát tiếp theo, phần thưởng, `terminated`, `truncated` và `info`.
  * `terminated` là `True` khi tác vụ đạt đến trạng thái kết thúc. Trong CartPole, điều này xảy ra khi cây sào nghiêng quá mức hoặc xe trượt đi quá xa khỏi tâm.
  * `truncated` là `True` khi một giới hạn bên ngoài, chẳng hạn số bước tối đa, kết thúc lượt chơi.
  * Cả hai trường hợp đều kết thúc lượt chơi, vì vậy ta lặp cho đến khi `terminated or truncated`.

Tại sao lại có hai cờ? Sau khi hết thời gian, cây sào có thể vẫn tiếp tục giữ thăng bằng, nên thuật toán học có thể sử dụng ước tính riêng về phần thưởng còn có thể nhận được. Việc học từ ước tính của chính bạn về phần thưởng tương lai thay vì chờ phần thưởng thực tế được gọi là **bootstrapping**. Sau khi cây sào đổ, không thể nhận thêm gì nữa, nên cũng không có gì cần ước tính. Bạn sẽ gặp lại ý tưởng này trong các notebook actor-critic.

Ví dụ này chạy không cần màn hình hiển thị và sử dụng chính sách ngẫu nhiên, nên nó không huấn luyện tác tử. Để mở cửa sổ trực quan, hãy tạo một môi trường riêng với `render_mode="human"`; việc kết xuất hình ảnh cần màn hình tương thích và các phần phụ thuộc classic-control.

> Nhiều hướng dẫn cũ được viết cho các phiên bản trước của gói `gym` , trong đó `step()` trả về bốn giá trị. Nếu bạn thấy `ValueError: too many values to unpack (expected 4)`, mã đang chờ bốn giá trị; Gymnasium trả về năm giá trị như minh họa ở trên.

Trong ví dụ trên, chúng ta thực hiện một hành động ngẫu nhiên ở mỗi bước, vì vậy lượt thử nghiệm kết thúc rất nhanh:

![cartpole không giữ thăng bằng](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Mục tiêu của thuật toán RL là huấn luyện một mô hình — được gọi là **chính sách** &pi; — mô hình này sẽ trả về hành động tương ứng với một trạng thái cho trước. Ta cũng có thể xem chính sách là có tính xác suất, chẳng hạn với mỗi trạng thái *s* và hành động *a* nó sẽ trả về xác suất &pi;(*a*|*s*) rằng ta nên thực hiện *a* ở trạng thái *s*.

## Thuật toán độ dốc chính sách

Cách dễ thấy nhất để mô hình hóa một chính sách là tạo một mạng nơ-ron nhận các trạng thái làm đầu vào và trả về các hành động tương ứng (hay đúng hơn là xác suất của tất cả các hành động). Theo một nghĩa nào đó, bài toán này tương tự tác vụ phân loại thông thường, với điểm khác biệt lớn là chúng ta không biết trước nên thực hiện hành động nào ở mỗi bước.

Ý tưởng ở đây là ước tính các xác suất đó. Với mỗi bước, ta tính **lợi tức chiết khấu**: gồm phần thưởng tại bước đó cộng với các phần thưởng tương lai, được nhân với các lũy thừa liên tiếp của &gamma; (ví dụ: 0.99). Do đó, phần thưởng càng xa trong tương lai càng ít ảnh hưởng hơn khi xét từ bước đó. Cập nhật chính sách làm tăng khả năng chọn những hành động gắn với lợi tức cao hơn.

> Tìm hiểu thêm về thuật toán Độ dốc chính sách và xem thuật toán hoạt động trong [notebook ví dụ](CartPole-RL-TF.ipynb).

## Thuật toán Actor-Critic

Một phiên bản cải tiến của phương pháp Độ dốc chính sách được gọi là **Actor-Critic**. Ý tưởng chính là huấn luyện mạng nơ-ron để trả về hai kết quả:

* Chính sách, xác định hành động cần thực hiện. Phần này được gọi là **actor**
* Ước tính tổng phần thưởng mà ta có thể nhận được ở trạng thái này — phần này được gọi là **critic**.

Không giống như vai trò đối kháng trong [GAN](../../4-ComputerVision/10-GANs/README.md), actor và critic phối hợp với nhau: critic ước tính lợi tức kỳ vọng và hỗ trợ huấn luyện actor. Chúng có thể dùng chung một số lớp mạng.

Vì biết cả phần thưởng tích lũy thực tế lẫn kết quả mà critic trả về trong quá trình thử nghiệm, ta có thể dễ dàng xây dựng một hàm mất mát nhằm giảm chênh lệch giữa chúng. Nhờ đó, ta có **mất mát của critic**. Ta có thể tính **mất mát của actor** bằng cách sử dụng cùng phương pháp như trong thuật toán độ dốc chính sách.

Sau khi chạy một trong các thuật toán đó, ta có thể kỳ vọng CartPole hoạt động như sau:

![cartpole giữ thăng bằng](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## RL dựa trên giá trị: Mạng Q sâu (DQN)

Các phương pháp độ dốc chính sách, bao gồm actor-critic, học trực tiếp **chính sách** . Một nhóm thuật toán RL khác học xem mỗi hành động có **giá trị** ra sao, rồi suy ra chính sách từ các giá trị đó.

Đối tượng trung tâm là **hàm Q** (Q là viết tắt của *chất lượng*). *Q*(*s*, *a*) là tổng phần thưởng chiết khấu mà ta kỳ vọng nhận được nếu thực hiện hành động *a* ở trạng thái *s*, rồi tiếp tục chơi tốt nhất có thể. Nếu biết *Q*, thì việc chọn chính sách rất đơn giản — ở mỗi trạng thái, ta chỉ cần chọn hành động có giá trị cao nhất:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ Trong phần Actor-Critic, *critic* ước tính giá trị của một **trạng thái** *V*(*s*). Hàm Q cũng tương tự, nhưng ước tính giá trị của một **cặp trạng thái-hành động**, nhờ đó ta có thể chọn giữa các hành động mà không cần một actor riêng.

### Phương trình Bellman

Hàm Q có một tính chất đệ quy khá hữu ích. Giá trị của việc thực hiện hành động *a* ở trạng thái *s* là phần thưởng *r* mà ta nhận ngay lập tức, cộng với giá trị chiết khấu của hành động tốt nhất ở trạng thái tiếp theo *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Ở đây &gamma; là cùng hệ số chiết khấu mà ta đã dùng cho phương pháp độ dốc chính sách. Phương pháp **Q-learning** cổ điển lưu trữ *Q* trong một bảng (mỗi trạng thái một hàng, mỗi hành động một cột) và liên tục điều chỉnh từng ô theo hướng vế phải của phương trình này. Tốc độ học &alpha; kiểm soát độ lớn của mỗi lần cập nhật:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Bảng chỉ hiệu quả khi có ít trạng thái. Trong CartPole, trạng thái gồm 4 số liên tục nên có vô số trạng thái. Ý tưởng của **Mạng Q sâu (DQN)** là thay bảng bằng một mạng nơ-ron nhận trạng thái và trả về một giá trị Q cho mỗi hành động (với CartPole là hai giá trị: “đẩy sang trái” và “đẩy sang phải”). Ta huấn luyện mạng như một mô hình hồi quy, trong đó giá trị mục tiêu được lấy từ phương trình Bellman:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Notebook sử dụng **mất mát Huber** (`smooth_l1_loss` với ngưỡng mặc định là 1): hàm mất mát có dạng bậc hai khi sai số nhỏ và tuyến tính khi sai số lớn, vì vậy các sai số lớn thỉnh thoảng xảy ra có ảnh hưởng ít hơn so với khi dùng sai số bình phương. Chỉ `terminated` mới cắt phần thưởng tương lai. Việc kết thúc do giới hạn thời gian sẽ dừng vòng lặp lượt chơi, nhưng vẫn cho phép bootstrapping từ quan sát cuối cùng.

### Các thủ thuật giúp DQN hoạt động

Huấn luyện mạng dựa trên chính các dự đoán của nó sẽ không ổn định, vì mục tiêu liên tục thay đổi trong lúc học và vì các bước liên tiếp trong một lượt chơi có tương quan rất cao (khác với các ví dụ đã xáo trộn trong một tập dữ liệu thông thường). Thuật toán DQN, nổi tiếng nhờ [các kết quả của DeepMind trên trò chơi Atari](https://www.nature.com/articles/nature14236), sử dụng ba thành phần để giải quyết vấn đề này:

* **Bộ đệm phát lại**. Ta lưu từng chuyển tiếp (*s*, *a*, *r*, *s'*, *terminated*) trong một bộ nhớ lớn rồi huấn luyện trên các lô ngẫu nhiên nhỏ lấy từ đó. Cách này giảm tương quan giữa các ví dụ trong một lô và cho phép tái sử dụng mỗi trải nghiệm nhiều lần.
* **Mạng mục tiêu**. Ta giữ một bản sao thứ hai của mạng, chỉ dùng để tính các mục tiêu, rồi cập nhật nó từ từ (thỉnh thoảng sao chép trọng số, hoặc pha trộn một phần trọng số ở mỗi bước). Mục tiêu được giữ cố định trong một khoảng thời gian, giúp bài toán hồi quy ổn định hơn nhiều.
* **&epsilon;Khám phá theo chiến lược -greedy**. Với xác suất &epsilon; ta thực hiện một hành động ngẫu nhiên; nếu không thì ta chọn hành động có giá trị Q cao nhất. Ta bắt đầu với &epsilon; gần bằng 1 (chủ yếu là **khám phá**) rồi giảm dần giá trị này (ngày càng nhiều **khai thác**), chính là sự cân bằng mà ta đã thảo luận ở đầu bài học.

### Phương pháp dựa trên giá trị và dựa trên chính sách

| | **Dựa trên giá trị** (Q-learning, DQN) | **Dựa trên chính sách** (Độ dốc chính sách, Actor-Critic) |
|---|---|---|
| Mạng học gì | Giá trị Q của mỗi hành động | Xác suất của mỗi hành động (và, với actor-critic, giá trị trạng thái) |
| Cách chọn hành động | Giá trị Q cao nhất (chính sách là *ẩn*) | Lấy mẫu từ mạng chính sách (chính sách là *tường minh*) |
| Không gian hành động | Chỉ có hành động rời rạc (cần tìm giá trị lớn nhất trên các hành động) | Rời rạc hoặc liên tục |
| Khám phá | &epsilon;-greedy, được thêm thủ công | Bắt nguồn từ tính ngẫu nhiên của chính sách |
| Tái sử dụng dữ liệu | Cao — trải nghiệm cũ vẫn hữu ích (bộ đệm phát lại) | Thấp — thường mỗi trải nghiệm chỉ được dùng cho một lần cập nhật |
| Điểm yếu thường gặp | Có thể không ổn định và nhạy với siêu tham số | Phương sai cao, cần nhiều lượt chơi |

**Nên chọn phương pháp nào?** DQN là một lựa chọn khi có một tập nhỏ các hành động rời rạc, chẳng hạn đẩy xe CartPole sang trái hoặc phải. Với hành động liên tục, chẳng hạn mô-men xoắn của khớp robot, hãy cân nhắc phương pháp độ dốc chính sách hoặc actor-critic được thiết kế cho hành động liên tục. Bảng này mô tả các cách triển khai nhập môn, không phải mọi biến thể của từng phương pháp.

## ✍️ Bài tập: Độ dốc chính sách, Actor-Critic và DQN

Tiếp tục học với các notebook sau:

* [RL trong TensorFlow](CartPole-RL-TF.ipynb)
* [RL trong PyTorch](CartPole-RL-PyTorch.ipynb)
* [Mạng Q sâu (DQN) trong PyTorch](CartPole-DQN-PyTorch.ipynb)

### Biên bản chạy DQN

**ĐÃ CHẠY ĐẦY ĐỦ, ngày 12 tháng 12 năm 2026:** Cả 11 ô mã đều chạy trong một vùng chứa Docker Linux mới, không có quyền truy cập mạng, với Python 3.12.16, PyTorch 2.15.0+cu132 (Chỉ dùng CPU), Gymnasium 1.4.0, NumPy 1.26.4 và Matplotlib 3.9.4. Vùng chứa bị giới hạn ở hai CPU; PyTorch sử dụng một luồng CPU. Lần huấn luyện với seed 0 đã chạy đủ 400 lượt và 46,301 bước môi trường. Thời gian huấn luyện thực tế là 83.2 giây; toàn bộ notebook mất 89.688 giây.

Điểm trung bình huấn luyện tốt nhất trong 20 tập của checkpoint được chọn là 282.4. Trong 10 tập đánh giá riêng biệt (các seed từ 10000 đến 10009), chính sách tham lam đạt phần thưởng trung bình 277.6, độ lệch chuẩn 60.3 và phạm vi 188–420. Đường cơ sở ngẫu nhiên trong 50 tập (các seed từ 10000 đến 10049) đạt trung bình 20.2, độ lệch chuẩn 8.0 và phạm vi 9–50. Notebook bao gồm các kết quả thực tế và biểu đồ huấn luyện. Lần chạy này tốt hơn so với hành động ngẫu nhiên, nhưng **không** giải được CartPole trong giới hạn 500 bước.

**CHƯA CHẠY:** Việc thực thi trên GPU, kết xuất tương tác, các hệ điều hành khác và những thử nghiệm thử thách tùy chọn. Các kết quả này mô tả một seed huấn luyện, không thể hiện độ tin cậy qua nhiều seed hay bảo đảm kết quả tương tự trên máy tính khác.

## Các tác vụ RL khác

Ngày nay, Học tăng cường là một lĩnh vực nghiên cứu phát triển nhanh chóng. Một số ví dụ thú vị về Học tăng cường là:

* Dạy máy tính chơi **trò chơi Atari**. Một tác nhân có thể dùng hình ảnh màn hình làm quan sát và dùng CNN để trích xuất đặc trưng; môi trường cung cấp phần thưởng. Môi trường Atari cần một `ale-py` gói riêng; xem [hướng dẫn cài đặt Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Dạy máy tính chơi các trò chơi trên bàn cờ, chẳng hạn như Cờ vua và cờ vây. Năm 2017, **AlphaZero** đã tự học cờ vua, shogi và cờ vây từ đầu bằng cách tự đấu với chính mình, đồng thời tiến bộ qua mỗi bước.
* Trong công nghiệp, RL được dùng để tạo các hệ thống điều khiển từ mô phỏng. Project Bonsai của Microsoft được xây dựng cho mục đích đó, nhưng hiện không còn khả dụng (trang sản phẩm đã bị gỡ bỏ).

## Kết luận

Chúng ta đã giới thiệu ba cách huấn luyện tác nhân từ phần thưởng: gradient chính sách, học actor-critic và Deep Q-Networks. Kết quả phụ thuộc vào môi trường, thuật toán và các lựa chọn ngẫu nhiên, vì vậy một lần huấn luyện không phải lúc nào cũng thành công. Điều đó là bình thường trong Học tăng cường; thử lại với thời gian huấn luyện lâu hơn hoặc các thiết lập khác cũng là một phần của quá trình.

Để đánh giá tác nhân một cách công bằng:

* Ghi lại các phiên bản thư viện, siêu tham số, môi trường và seed ngẫu nhiên bạn đã sử dụng.
* Kiểm tra chính sách đã huấn luyện trong các tập riêng biệt, với những seed không dùng khi huấn luyện.
* So sánh với một tác nhân chọn hành động ngẫu nhiên.
* Báo cáo mức trung bình và độ phân tán của lợi nhuận qua nhiều tập và nhiều lần huấn luyện, không chỉ báo cáo điểm số cao nhất.

Seed giúp dễ lặp lại một lần chạy hơn, nhưng kết quả vẫn có thể khác trên phần cứng hoặc phần mềm khác.

Đây mới chỉ là khởi đầu hành trình của bạn trong lĩnh vực RL. Phần Thử thách và Bài tập bên dưới giúp bạn thực hành, còn một khóa học riêng là cách tốt nhất để tìm hiểu sâu hơn.

## 🚀 Thử thách

Khám phá các ứng dụng được liệt kê trong mục 'Các tác vụ RL khác' và thử triển khai một ứng dụng!

## [Bài trắc nghiệm sau bài giảng](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Ôn tập & Tự học

Tìm hiểu thêm về Học tăng cường cổ điển trong [Chương trình học Machine Learning cho người mới bắt đầu](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Xem [video tuyệt vời này](https://www.youtube.com/watch?v=qv6UVOQ0F44) nói về cách máy tính có thể học chơi Super Mario.

## Bài tập: [Huấn luyện Mountain Car](lab/README.md)

Mục tiêu của bạn trong bài tập này là huấn luyện một tác nhân trong một môi trường Gymnasium khác: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->