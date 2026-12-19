# Cách chạy mã

Chương trình học này có nhiều ví dụ và bài thực hành có thể thực thi mà bạn sẽ muốn chạy. Để làm được điều đó, bạn cần có khả năng thực thi mã Python trong Jupyter Notebooks được cung cấp cùng chương trình học này. Bạn có một số lựa chọn để chạy mã:

## Chạy cục bộ trên máy tính

Để chạy mã cục bộ trên máy tính, bạn cần cài đặt Python. Một lựa chọn được đề xuất là cài đặt **[miniconda](https://conda.io/en/latest/miniconda.html)** — đây là bản cài đặt khá nhẹ, hỗ trợ `conda` trình quản lý gói dành cho các **môi trường ảo**.

Sau khi cài đặt miniconda, hãy sao chép kho lưu trữ và tạo một môi trường ảo để sử dụng cho khóa học này:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Khóa học sử dụng TensorFlow 2.21 cùng với NumPy 1.26, SciPy 1.13 và pandas 2.2.2. Tệp `environment.yml` ấn định Python 3.12, còn môi trường Binder sử dụng phiên bản 3.11. Nếu tự tạo môi trường, hãy dùng Python 3.11 hoặc 3.12 để có thể cài đặt đồng thời toàn bộ các gói đã được ấn định phiên bản.

Một số bài học được viết cho các phiên bản TensorFlow hoặc PyTorch khác, và một vài bài có ghi chú điều đó trong README hoặc sổ ghi chép. Hãy đọc những ghi chú như vậy trước khi cài đặt thêm gói. Nếu bài học cần các phiên bản khác, hãy tạo môi trường riêng cho bài học đó thay vì nâng cấp các gói trong `ai4beg`.

> **Lưu ý dành cho Windows**: Nếu quá trình tạo môi trường không thành công khi cài đặt `gdk-pixbuf` bằng `UnicodeDecodeError` có nhắc đến `gbk` codec, hãy bật chế độ UTF-8 của Python trong terminal rồi thử lại. Dùng cú pháp phù hợp với terminal bạn đang sử dụng:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Command Prompt (`cmd.exe`) hoặc Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, bao gồm Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Nếu lần thử không thành công để lại môi trường `ai4beg` ở đó, hãy hủy kích hoạt và xóa môi trường đó trước khi thử lại. Trước tiên, hãy dùng `conda deactivate` nếu đang có một môi trường hoạt động:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Sử dụng Visual Studio Code với phần mở rộng Python

Mở chương trình học trong [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) cùng với [phần mở rộng Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) và [phần mở rộng Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Mở một sổ ghi chép và dùng **Chọn Kernel** ở góc trên bên phải để chọn
môi trường `ai4beg` của bạn. Kernel là tiến trình Python chạy các
ô; chọn đúng kernel sẽ giúp các gói bạn đã cài đặt khả dụng.
Xem [hướng dẫn về sổ ghi chép trong VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) nếu không thấy môi trường.

> **Lưu ý**: Nếu VS Code đề xuất mở lại kho lưu trữ trong một vùng chứa, bạn nên từ chối để sử dụng bản cài đặt Python cục bộ. 

### Sử dụng Jupyter trong trình duyệt

Bạn cũng có thể sử dụng Jupyter Notebook hoặc JupyterLab trong trình duyệt trên máy tính của mình.
Cả hai đều cung cấp một môi trường tương tác để chỉnh sửa và chạy các ô trong sổ ghi chép.

Để khởi động Jupyter cục bộ, hãy kích hoạt môi trường bằng `conda activate ai4beg`, chuyển đến thư mục của khóa học rồi chạy:

```bash
jupyter notebook
```
hoặc
```bash
jupyter lab
```
Sau đó, bạn có thể điều hướng đến bất kỳ tệp `.ipynb` nào, mở chúng và bắt đầu làm việc.

Khi kiểm tra một ví dụ, hãy chạy các ô lần lượt từ trên xuống dưới trong một kernel mới. Kết quả cũ không cho biết mã hiện tại có chạy được hay không. Hãy xem lại mã trước khi chạy và không mở sổ ghi chép hoặc mô hình đã tải xuống từ các nguồn mà bạn không tin cậy.

> **Dành cho người đóng góp**: để kiểm thử sổ ghi chép và ghi lại kết quả, hãy xem [hướng dẫn thực thi sổ ghi chép](../../etc/notebook-tests/README.md).

### Chạy trong vùng chứa

Một lựa chọn thay cho việc cài đặt Python là chạy mã trong vùng chứa. Vì kho lưu trữ của chúng tôi cung cấp một thư mục đặc biệt `.devcontainer` hướng dẫn cách tạo vùng chứa cho kho lưu trữ này, VS Code cho phép mở lại mã trong một vùng chứa. Cách này cần cài đặt Docker và cũng phức tạp hơn, vì vậy chúng tôi đề xuất lựa chọn này cho người dùng có kinh nghiệm hơn.

## Chạy trên đám mây

Nếu không muốn cài đặt Python cục bộ và có quyền truy cập vào một số tài nguyên đám mây, chạy mã trên đám mây là một lựa chọn thay thế phù hợp. Có một số cách để thực hiện việc này:

* Sử dụng **[GitHub Codespaces](https://github.com/features/codespaces)**, là môi trường ảo được tạo cho bạn trên GitHub, có thể truy cập thông qua giao diện trình duyệt của VS Code. Nếu có quyền truy cập Codespaces, bạn chỉ cần nhấp vào nút **Code** trong kho lưu trữ, khởi chạy codespace là có thể bắt đầu ngay.
* Sử dụng **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) cung cấp miễn phí tài nguyên điện toán trên đám mây để những người như bạn thử nghiệm mã trên GitHub. Có một nút trên trang đầu để mở kho lưu trữ trong Binder — thao tác này sẽ nhanh chóng đưa bạn đến trang Binder, nơi tạo vùng chứa bên dưới và khởi chạy giao diện web Jupyter cho bạn một cách liền mạch.

> **Lưu ý**: Binder chặn quyền truy cập vào một số tài nguyên web, vì vậy các sổ ghi chép tải mô hình hoặc tập dữ liệu xuống có thể không hoạt động ở đó. Thay vì tìm cách vượt qua các giới hạn, hãy dùng môi trường cục bộ tương thích hoặc dịch vụ đám mây mà bạn có quyền truy cập. Binder cũng có tài nguyên điện toán hạn chế, nên quá trình huấn luyện có thể chậm ở các bài học sau.

## Chạy trên đám mây với GPU

Một số bài học ở phần sau của chương trình học này sẽ được hưởng lợi đáng kể từ hỗ trợ GPU. Chẳng hạn, quá trình huấn luyện mô hình có thể chậm đến khó chịu nếu không có GPU. Bạn có thể chọn một vài phương án, đặc biệt nếu có quyền truy cập đám mây thông qua [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)hoặc thông qua tổ chức của bạn:

* Tạo [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) và kết nối với máy này qua Jupyter. Sau đó, bạn có thể sao chép kho lưu trữ trực tiếp vào máy và bắt đầu học. Các máy ảo dòng NC có hỗ trợ GPU.

> **Lưu ý**: Một số gói đăng ký, bao gồm Azure for Students, không hỗ trợ GPU theo mặc định. Bạn có thể cần gửi yêu cầu hỗ trợ kỹ thuật để xin thêm lõi GPU.

* Tạo [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) rồi sử dụng tính năng Notebook tại đó. [Video này](https://azure-for-academics.github.io/quickstart/azureml-papers/) cho biết cách sao chép kho lưu trữ vào sổ ghi chép Azure ML và bắt đầu sử dụng.

Bạn cũng có thể dùng Google Colab, dịch vụ có hỗ trợ GPU miễn phí ở một mức nhất định, rồi tải Jupyter Notebooks lên đó để thực thi từng sổ một.

**Trước khi sử dụng GPU**

* Khả năng sử dụng GPU phụ thuộc vào phần cứng, hạn mức dịch vụ và gói đăng ký của bạn. Hãy kiểm tra giá và dừng tài nguyên điện toán đám mây khi hoàn tất.
* TensorFlow 2.11 trở lên không thể sử dụng GPU CUDA trên Windows nguyên bản. Hãy dùng WSL2 hoặc Linux, hoặc chạy trên CPU.
* Hãy làm theo [hướng dẫn cài đặt TensorFlow](https://www.tensorflow.org/install/pip) hoặc [trình chọn hướng dẫn cài đặt PyTorch](https://pytorch.org/get-started/locally/) dành cho nền tảng của bạn. Không kết hợp các phiên bản gói CUDA khác nhau.

## Tùy chọn: phần bổ sung về mô hình ngôn ngữ

Nơi chạy Jupyter và nơi chạy mô hình ngôn ngữ là hai lựa chọn riêng biệt. Bạn có thể học phần cốt lõi của khóa học trên máy tính của mình mà không cần tài khoản Azure, gói đăng ký hay khóa API mô hình. Nếu muốn thử mô hình ngôn ngữ song song với các bài học, có hai phần bổ sung tùy chọn: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) chạy mô hình trên máy tính của bạn, còn [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) sử dụng một bản triển khai mô hình trong gói đăng ký Azure của riêng bạn, việc này có thể phát sinh chi phí.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->