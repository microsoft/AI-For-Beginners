# AI-For-Beginners 故障排除指南

本指南可帮助你解决使用或为以下项目做贡献时遇到的常见问题： [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) 代码库。每个问题都包含背景、症状、说明和分步解决方案。

---

## 目录

- [一般问题](#general-issues)
- [安装问题](#installation-issues)
- [配置问题](#configuration-issues)
- [运行笔记本](#running-notebooks)
- [性能问题](#performance-problems)
- [教材网站问题](#textbook-website-problems)
- [贡献相关问题](#contributing-issues)
- [常见问题](#faq)
- [获取帮助](#getting-help)

---

## 一般问题

### 1. 无法正确克隆代码库

**背景:** 克隆可以将代码库复制到你的计算机上。

**症状:**
- 错误： `fatal: repository not found`
- 错误： `Permission denied (publickey)`

**可能原因:**
- 代码库 URL 不正确
- 权限不足
- 未配置 SSH 密钥

**解决方案:**
1. **检查代码库 URL.**  
   使用 HTTPS URL：  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **如果 SSH 失败，请切换到 HTTPS.**  
   如果你看到 `Permission denied (publickey)`，请使用上面的 HTTPS 链接，而不是 SSH。
3. **配置 SSH 密钥 (可选).**  
   如果你想使用 SSH，请参阅 [GitHub 的 SSH 指南](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## 安装问题

### 2. Python 环境问题

**背景:** 此代码库依赖 Python 和各种库。

**症状:**
- 错误： `ModuleNotFoundError: No module named '<package>'`
- 运行脚本或笔记本时出现导入错误

**可能原因:**
- 未安装依赖项
- Python 版本不正确

**解决方案:**
1. **设置虚拟环境.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **安装依赖项.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **检查 Python 版本.**  
   使用 Python 3.11 或 3.12。Keras 3.15 和 Transformers 5.27 需要 Python 3.11 或更高版本。即使较新版本的 TensorFlow 支持 Python 3.13 或更高版本，课程指定的 NumPy 1.26、SciPy 1.13 和 pandas 2.2.2 版本也没有适用于这些 Python 版本的现成软件包。
   ```bash
   python --version
   ```

### 3. 未安装 Jupyter

**背景:** 笔记本是核心学习资源。

**症状:**
- 错误： `jupyter: command not found`
- 笔记本无法启动

**可能原因:**
- 未安装 Jupyter

**解决方案:**
1. **安装 Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   或者，如果使用 Anaconda：
   ```bash
   conda install notebook
   ```
2. **启动 Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. 依赖项版本冲突

**背景:** 如果软件包版本不匹配，项目可能无法正常运行。

**症状:**
- 关于版本不兼容的错误或警告

**可能原因:**
- Python 软件包过旧或存在冲突

**解决方案:**
1. **在干净的环境中安装.**  
   删除旧的 venv/conda 环境并新建一个。
2. **使用指定的版本.**  
   始终运行：
   ```bash
   pip install -r requirements.txt
   ```
   如果失败，请按照 README 中的说明手动安装缺少的软件包。
3. **`No module named 'importlib_resources'` 当笔记本调用 `tfds.load`.**
   `tensorflow-datasets` 时，会导入此软件包，但它仅声明支持 Python 3.9 以下版本。更新后的课程和 NLP TensorFlow 依赖项都列出了它。请重新安装这些依赖项，或运行：
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` 当你导入 `tensorflow_datasets`.**
   时，较旧的课程环境使用 TensorFlow 2.17，它将 protobuf 版本限制在 5 以下，因此与较新 TensorFlow Datasets 的元数据冲突。请使用更新后的 `requirements.txt`新建一个环境，而不是单独升级 protobuf。TensorFlow 目前保持在 2.21，以匹配 Binder 的 `tensorflow-text==2.21.1`；单独的 NLP 依赖项也保持在 `tf-keras` 2.21。不要单独将其中一个升级到 2.22。
5. **`ValueError: NoneType copy mode not allowed` 保存 Keras 模型时.**
   Keras 3.16 会将 `copy=None` 传递给 NumPy 来保存权重，但课程使用的 NumPy 1.26 不支持该参数值。依赖项指定了 Keras 3.15，它可以使用 NumPy 1.26 保存和重新加载模型。请重新安装更新后的依赖项，而不要在现有课程环境中更改 NumPy。

---

## 配置问题

### 5. 未设置环境变量

**背景:** 某些模块可能需要密钥、令牌或配置设置。

**症状:**
- 错误： `KeyError` 或关于缺少配置的警告

**可能原因:**
- 未设置所需的环境变量

**解决方案:**
1. **检查是否存在 `.env.example` 或类似文件.**
2. **创建一个 `.env` 文件并填写所需的值.**
3. **设置环境变量后，重新打开终端或 IDE.**

---

## 运行笔记本

### 6. 笔记本无法打开或运行

**背景:** Jupyter 笔记本需要正确配置。

**症状:**
- 笔记本无法启动
- 浏览器未自动打开

**可能原因:**
- 未安装 Jupyter
- 浏览器配置问题

**解决方案:**
1. **安装 Jupyter (请参阅上文的“安装问题”).**
2. **手动打开笔记本.**
   - 从终端复制 URL (例如， `http://localhost:8888/?token=...`) 然后将其粘贴到浏览器中。

### 7. 内核崩溃或冻结

**背景:** 笔记本内核可能会因资源限制或代码错误而崩溃。

**症状:**
- 内核停止运行或反复重启
- 内存不足错误

**可能原因:**
- 大型数据集
- 代码或软件包不兼容

**解决方案:**
1. **重启内核.**  
   在 Jupyter 中使用“重启内核”按钮。
2. **检查内存使用情况.**  
   关闭未使用的应用程序。
3. **在云平台上运行笔记本.**  
   使用 [Google Colab](https://colab.research.google.com/) 或 [Azure Machine Learning 中的笔记本](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## 性能问题

### 8. 笔记本运行缓慢

**背景:** 某些 AI 任务需要大量内存和 CPU 资源。

**症状:**
- 执行缓慢
- 笔记本电脑风扇噪音很大

**可能原因:**
- 大型数据集或模型
- 系统资源有限

**解决方案:**
1. **使用云平台.**
   - 将笔记本上传到 Colab，或在 Azure Machine Learning 笔记本中运行。
2. **缩小数据集.**
   - 练习时使用样例数据。
3. **关闭不必要的程序.**
   - 释放系统 RAM。

### 9. TensorFlow 笔记本似乎卡在卷积运算上

**背景:** TensorFlow 可以使用 Intel 的 oneDNN 库来加速 CPU 上的某些运算。该功能默认启用，TensorFlow 启动时会打印一行以 `oneDNN custom operations are on` 开头的内容。

**症状:**
- 在 CPU 上运行卷积网络的单元格（例如迁移学习课程中 `AdversarialCat_TF` 笔记本里的 VGG16 首次预测）运行了好几分钟，且有一两个 CPU 核心处于繁忙状态
- 同一单元格在另一台计算机上只需几秒钟即可完成

**可能原因:**
- 在我们进行测量的那台 Windows 计算机上，TensorFlow 2.22.0 使用默认设置进行 VGG16 首次预测耗时 281 秒，关闭 oneDNN 后则耗时 0.5 秒。我们不清楚哪些处理器和 TensorFlow 版本会受到影响，因此可以尝试此方法，但不要将其视为普遍规律。
- 首次导入较慢，或模型仍在下载。这是另一个问题：请先等待下载完成。

**解决方案:**
1. **停止笔记本并重启内核.**
2. **在导入 TensorFlow 前关闭 oneDNN.** 将以下几行放在第一个单元格中，并置于首次 `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   之前。如果已在此内核中导入 TensorFlow，请先重启内核，因为该设置只会读取一次。
3. **如果笔记本运行速度正常，则无需更改.** 这两种设置会以不同顺序执行计算，因此你看到的数值可能略有差异。

---

## 教材网站问题

### 10. 章节无法加载

**背景:** 在线教材用于展示课程和章节。

**症状:**
- 章节 (例如，Transformers/BERT) 缺失或无法打开

**已知问题:**  
- [问题 #303](https://github.com/microsoft/AI-For-Beginners/issues/303)：“教材网站上的‘18 Transformers. BERT.’无法打开。”原因是文件名错误 (`READMEtransformers.md` 而不是 `README.md`).

**解决方案:**
1. **检查文件重命名错误.**  
   如果你是贡献者，请确保章节文件命名为 `README.md`.
2. **报告缺失文件.**  
   在 GitHub 上提交问题，并注明章节名称和错误详情。

---

## 贡献相关问题

### 11. PR 未被接受或构建失败

**背景:** 贡献必须通过测试并遵循指南。

**症状:**
- 拉取请求被拒绝
- CI/CD 流水线错误

**可能原因:**
- 测试失败
- 未遵循编码规范

**解决方案:**
1. **阅读贡献指南.**
   - 遵循代码库的 [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **推送前在本地运行测试.**
3. **检查代码检查规则或格式要求.**

---

## 常见问题

### 我在哪里可以找到特定模块的帮助？
- 每个模块通常都有自己的 README。请从那里开始了解设置和使用技巧。

### 如何报告错误或请求新功能？
- [提交 GitHub Issue](https://github.com/microsoft/AI-For-Beginners/issues/new) 并清楚描述问题及复现步骤。

### 如果我的问题未列出，我可以寻求帮助吗？
- 可以! 请先搜索现有问题；如果找不到相关内容，再创建一个新问题。

---

## 获取帮助

- **查看问题:** [GitHub Issues](https://github.com/microsoft/AI-For-Beginners/issues)
- **提出问题:** 使用 GitHub Discussions 或提交 issue。
- **社区:** 有关聊天方式，请查看代码库链接中的/论坛选项。

---

_最后更新：2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->