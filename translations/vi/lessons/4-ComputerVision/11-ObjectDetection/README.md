# Phát hiện đối tượng

Các mô hình phân loại hình ảnh mà chúng ta đã tìm hiểu cho đến nay nhận một hình ảnh và đưa ra kết quả phân loại, chẳng hạn như lớp 'chữ số' trong bài toán MNIST. Tuy nhiên, trong nhiều trường hợp, chúng ta không chỉ muốn biết hình ảnh có những đối tượng nào mà còn muốn xác định chính xác vị trí của chúng. Đây chính là mục đích của **phát hiện đối tượng**.

## [Câu đố trước bài học](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Phát hiện đối tượng](../../../../../translated_images/vi/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Hình ảnh từ [trang web YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Cách tiếp cận ngây thơ để phát hiện đối tượng

Giả sử chúng ta muốn tìm một con mèo trong ảnh, một cách tiếp cận rất ngây thơ để phát hiện đối tượng sẽ là:

1. Chia ảnh thành nhiều ô
2. Chạy phân loại hình ảnh trên từng ô.
3. Những ô cho kết quả kích hoạt đủ cao có thể được xem là chứa đối tượng cần tìm.

![Phát hiện đối tượng ngây thơ](../../../../../translated_images/vi/naive-detection.e7f1ba220ccd08c6.webp)

> *Hình ảnh từ [Sổ tay bài tập](ObjectDetection.ipynb)*

Tuy nhiên, cách tiếp cận này chưa lý tưởng vì nó chỉ cho phép thuật toán xác định hộp giới hạn của đối tượng với độ chính xác rất thấp. Để xác định vị trí chính xác hơn, chúng ta cần chạy một dạng **hồi quy** để dự đoán tọa độ của các hộp giới hạn — và để làm vậy, chúng ta cần các tập dữ liệu chuyên biệt.

## Hồi quy để phát hiện đối tượng

[Bài đăng trên blog này](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) có phần giới thiệu dễ hiểu về cách phát hiện hình dạng.

## Tập dữ liệu phát hiện đối tượng

Bạn có thể gặp các tập dữ liệu sau cho tác vụ này:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 lớp
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 lớp, hộp giới hạn và mặt nạ phân đoạn

![COCO](../../../../../translated_images/vi/coco-examples.71bc60380fa6cceb.webp)

## Các chỉ số phát hiện đối tượng

### Giao trên hợp

Trong khi với phân loại hình ảnh, việc đo lường hiệu quả của thuật toán khá dễ dàng, thì với phát hiện đối tượng, chúng ta cần đo cả độ chính xác của lớp lẫn độ chính xác của vị trí hộp giới hạn được suy ra. Với yếu tố sau, chúng ta dùng chỉ số có tên là **Giao trên hợp** (IoU), chỉ số này đo mức độ chồng lấp giữa hai hộp (hoặc hai vùng bất kỳ) .

![IoU](../../../../../translated_images/vi/iou_equation.9a4751d40fff4e11.webp)

> *Hình 2 từ [bài đăng blog rất hay này về IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Ý tưởng rất đơn giản: lấy diện tích phần giao của hai hình chia cho diện tích phần hợp của chúng. Với hai vùng giống hệt nhau, IoU bằng 1; còn với hai vùng hoàn toàn không giao nhau, IoU bằng 0. Các trường hợp khác có giá trị từ 0 đến 1. Thông thường, chúng ta chỉ xét các hộp giới hạn có IoU cao hơn một giá trị nhất định.

### Độ chính xác trung bình

Giả sử chúng ta muốn đo lường mức độ nhận diện một lớp đối tượng $C$ . Để đo lường điều này, chúng ta dùng chỉ số **Độ chính xác trung bình** , được tính như sau:

1. Xét đường cong Precision-Recall, biểu diễn độ chính xác tùy theo giá trị ngưỡng phát hiện (từ 0 đến 1).
2. Tùy theo ngưỡng, số đối tượng được phát hiện trong ảnh sẽ nhiều hoặc ít hơn, đồng thời các giá trị precision và recall cũng khác nhau.
3. Đường cong sẽ có dạng như sau:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Hình ảnh từ [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Độ chính xác trung bình cho một lớp $C$ là diện tích bên dưới đường cong này. Cụ thể hơn, trục Recall thường được chia thành 10 phần và Precision được lấy trung bình trên tất cả các điểm đó:

$$
AP = {1\từ 0 đến 11}\tổng_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\trên 10})
$$

### AP và IoU

Chúng ta chỉ xét các kết quả phát hiện có IoU cao hơn một giá trị nhất định. Ví dụ, trong tập dữ liệu PASCAL VOC, thường giả định $\mbox{Ngưỡng IoU} = 0.5$ ; còn trong COCO, AP được đo ở nhiều giá trị $\mbox{Ngưỡng IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Hình ảnh từ [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Độ chính xác trung bình của các lớp - mAP

Chỉ số chính để đánh giá phát hiện đối tượng được gọi là **Độ chính xác trung bình của các lớp**, hay **mAP**. Đây là giá trị Độ chính xác trung bình, lấy trung bình trên tất cả các lớp đối tượng và đôi khi cả trên $\mbox{Ngưỡng IoU}$. Quy trình tính **mAP** được mô tả
[trong bài đăng blog này](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), và cả [ở đây với các ví dụ mã](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Loại bỏ phi cực đại

Các bộ phát hiện thường dự đoán nhiều hộp chồng lấp cho cùng một đối tượng. Để chỉ giữ lại một hộp cho mỗi đối tượng, gần như mọi bộ phát hiện đều kết thúc bằng bước **Loại bỏ phi cực đại** (NMS):

1. Sắp xếp các hộp theo điểm tin cậy và giữ lại hộp tốt nhất.
2. Loại bỏ mọi hộp còn lại chồng lấp với hộp được giữ lại, với IoU cao hơn ngưỡng (ví dụ: 0.5) - nhiều khả năng chúng mô tả cùng một đối tượng.
3. Lặp lại với các hộp còn lại.

Một **ngưỡng điểm số** riêng sẽ loại bỏ các hộp có độ tin cậy thấp. Hai tham số này cùng kiểm soát sự đánh đổi giữa bỏ sót đối tượng và cảnh báo sai. Bạn có thể tự triển khai IoU, NMS và AP trong [sổ tay PyTorch](ObjectDetectionPyTorch.ipynb).

## Các cách tiếp cận khác nhau để phát hiện đối tượng

Có hai nhóm thuật toán phát hiện đối tượng chính:

* **Mạng đề xuất vùng** (R-CNN, Fast R-CNN, Faster R-CNN). Ý tưởng chính là tạo ra các **vùng quan tâm** (ROI) rồi chạy CNN trên chúng để tìm mức kích hoạt cao nhất. Cách này hơi giống phương pháp ngây thơ, ngoại trừ việc các ROI được tạo ra thông minh hơn. Một trong những nhược điểm lớn của các phương pháp này là tốc độ chậm, vì cần chạy bộ phân loại CNN trên ảnh nhiều lần.
* **Một lượt** (YOLO, SSD, RetinaNet) . Trong các kiến trúc này, chúng ta thiết kế mạng để dự đoán cả lớp lẫn ROI chỉ trong một lượt.

### R-CNN: CNN dựa trên vùng

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) sử dụng [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) để tạo cấu trúc phân cấp của các vùng ROI, sau đó đưa chúng qua bộ trích xuất đặc trưng CNN và bộ phân loại SVM để xác định lớp đối tượng, đồng thời dùng hồi quy tuyến tính để xác định *tọa độ hộp giới hạn* . [Bài báo chính thức](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/vi/rcnn1.cae407020dfb1d1f.webp)

> *Hình ảnh từ van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/vi/rcnn2.2d9530bb83516484.webp)

> *Hình ảnh từ [bài đăng blog này](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

Cách tiếp cận này tương tự R-CNN, nhưng các vùng được xác định sau khi áp dụng các lớp tích chập.

![FRCNN](../../../../../translated_images/vi/f-rcnn.3cda6d9bb4188875.webp)

> Hình ảnh từ [bài báo chính thức](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Ý tưởng chính của cách tiếp cận này là dùng mạng nơ-ron để dự đoán ROI — mạng này được gọi là *Mạng đề xuất vùng*. [Bài báo](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/vi/faster-rcnn.8d46c099b87ef30a.webp)

> Hình ảnh từ [bài báo chính thức](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: Mạng tích chập hoàn toàn dựa trên vùng

Thuật toán này thậm chí còn nhanh hơn Faster R-CNN. Ý tưởng chính như sau:

1. Trích xuất đặc trưng bằng ResNet-101
1. Các đặc trưng được xử lý bằng **Bản đồ điểm số nhạy với vị trí**. Mỗi đối tượng thuộc $C$ lớp được chia thành $k\lần k$ vùng, và chúng ta huấn luyện mô hình để dự đoán các phần của đối tượng.
1. Với mỗi phần thuộc $k\lần k$ vùng, tất cả các mạng đều bỏ phiếu cho các lớp đối tượng; lớp có số phiếu cao nhất sẽ được chọn.

![hình ảnh r-fcn](../../../../../translated_images/vi/r-fcn.13eb88158b99a3da.webp)

> Hình ảnh từ [bài báo chính thức](https://arxiv.org/abs/1605.06409)

### YOLO - Bạn chỉ nhìn một lần

YOLO là thuật toán một lượt hoạt động theo thời gian thực. Ý tưởng chính như sau:

 * Ảnh được chia thành $S\lần S$ vùng
 * Với mỗi vùng, **CNN** dự đoán $n$ đối tượng có thể có, *tọa độ hộp giới hạn và* xác suất *độ tin cậy*=*IoU* * .

 ![YOLO](../../../../../translated_images/vi/yolo.a2648ec82ee8bb4e.webp)

> Hình ảnh từ [bài báo chính thức](https://arxiv.org/abs/1506.02640)

### Các thuật toán khác

* RetinaNet: [bài báo chính thức](https://arxiv.org/abs/1708.02002)
   - [Bản triển khai PyTorch trong Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Bản triển khai Keras](https://github.com/fizyr/keras-retinanet)
   - [Phát hiện đối tượng với RetinaNet](https://keras.io/examples/vision/retinanet/) trong Keras Samples
* SSD (Bộ phát hiện một lần chụp): [bài báo chính thức](https://arxiv.org/abs/1512.02325)

### Các bộ phát hiện hiện đại

Lĩnh vực phát hiện đối tượng phát triển rất nhanh, và các kiến trúc trên là nền tảng cho những phương pháp được sử dụng hiện nay:

* Họ mô hình **YOLO** tiếp tục phát triển vượt xa phiên bản ban đầu (YOLOv2, v3, ... và các mô hình được duy trì [Ultralytics YOLO](https://docs.ultralytics.com/) của). Các mô hình này phổ biến trong các ứng dụng thời gian thực và dễ sử dụng chỉ với vài dòng Python.
* **DETR** ([bài báo](https://arxiv.org/abs/2005.12872)) sử dụng transformer để dự đoán trực tiếp một *tập hợp* các hộp có kích thước cố định, nên không cần NMS hay các vùng đề xuất được thiết kế thủ công. Các mô hình DETR đã huấn luyện trước có sẵn trong thư viện [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Các bộ phát hiện Faster R-CNN, RetinaNet, SSD và những bộ khác đã huấn luyện trên COCO được cung cấp sẵn trong [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). Trên thực tế, bạn thường sẽ bắt đầu với một mô hình như vậy rồi tinh chỉnh mô hình trên dữ liệu của riêng mình.

## ✍️ Bài tập: Phát hiện đối tượng

Tiếp tục học qua các sổ tay sau:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - cách tiếp cận ngây thơ dựa trên các ô và mô hình hồi quy hộp giới hạn đơn giản trong Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - tự triển khai IoU, loại bỏ phi cực đại và Độ chính xác trung bình từ đầu, đồng thời chạy bộ phát hiện đối tượng đã huấn luyện trước `torchvision` trên ảnh thực tế.

## Kết luận

Trong bài học này, bạn đã tìm hiểu nhanh về các cách khác nhau để thực hiện phát hiện đối tượng!

## 🚀 Thử thách

Đọc các bài viết và sổ tay về YOLO này, rồi tự mình thử nghiệm

* [Bài đăng blog hay](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) mô tả YOLO
 * [Trang chính thức](https://pjreddie.com/darknet/yolo/)
 * Yolo: [bản triển khai Keras](https://github.com/experiencor/keras-yolo2), [sổ tay hướng dẫn từng bước](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [bản triển khai Keras](https://github.com/experiencor/keras-yolo2), [sổ tay hướng dẫn từng bước](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Câu đố sau bài học](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Ôn tập & Tự học

* [Phát hiện đối tượng](https://tjmachinelearning.com/lectures/1718/obj/) của Nikhil Sardana
* [Một bài so sánh hay về các thuật toán phát hiện đối tượng](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Đánh giá các thuật toán học sâu để phát hiện đối tượng](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Giới thiệu từng bước về các thuật toán phát hiện đối tượng cơ bản](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Triển khai Faster R-CNN bằng Python để phát hiện đối tượng](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Bài tập: Phát hiện đối tượng](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->