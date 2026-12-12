# AGENTS.md

## 项目概述

《AI for Beginners》是一套全面的人工智能基础课程，为期 12 周，共 24 节课。这个教育资源库包含使用 Jupyter Notebooks 的实践课程、测验和动手实验。课程涵盖：

- 采用知识表示和专家系统的符号人工智能
- 使用 TensorFlow 和 PyTorch 的神经网络与深度学习
- 计算机视觉技术与架构
- 自然语言处理 (NLP) 包括 Transformers 和 BERT
- 专题：遗传算法、强化学习、多智能体系统
- 人工智能伦理与负责任人工智能原则

**关键技术:** Python 3、Jupyter Notebooks、TensorFlow、PyTorch、Keras、OpenCV、Vue.js (用于测验应用)

**架构:** 教育内容资源库，按主题组织 Jupyter Notebooks，并配有基于 Vue.js 的测验应用和广泛的多语言支持。

## 设置命令

### 主要开发环境 (Python/Jupyter)

本课程旨在使用 Python 和 Jupyter Notebooks 运行。推荐使用 miniconda：

```bash
# Clone the repository
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners

# Create and activate conda environment
conda env create --name ai4beg --file environment.yml
conda activate ai4beg

# Start Jupyter Notebook
jupyter notebook
# OR
jupyter lab
```

### 替代方案：使用 devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### 测验应用设置

测验应用是一个独立的 Vue.js 应用，位于 `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## 开发工作流

### 使用 Jupyter Notebooks

1. **本地开发:**
   - 激活 conda 环境： `conda activate ai4beg`
   - 启动 Jupyter： `jupyter notebook` 或 `jupyter lab`
   - 导航到课程文件夹并打开 `.ipynb` 文件
   - 交互式运行单元格以学习课程内容

2. **使用 Python 扩展的 VS Code:**
   - 在 VS Code 中打开资源库
   - 安装 Python 扩展
   - VS Code 会自动检测并使用 conda 环境
   - 直接在 VS Code 中打开 `.ipynb` 文件

3. **云端开发:**
   - **GitHub Codespaces:** 单击“Code”→“Codespaces”→“Create codespace on main”
   - **Binder:** 使用 README 上的 Binder 徽章，在浏览器中启动
   - 注意：Binder 资源有限，并且存在一些网络访问限制

### 高级课程的 GPU 支持

后续课程将显著受益于 GPU 加速：

- **Azure Data Science VM:** 使用支持 GPU 的 NC 系列 VM
- **Azure Machine Learning:** 使用具备 GPU 计算能力的笔记本功能
- **Google Colab:** 逐个上传笔记本 (提供免费的 GPU 支持)

### 测验应用开发

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## 测试说明

这是一个以学习内容为重点的教育资源库，而非软件测试项目。它没有传统的测试套件。

### 验证方法：

1. **Jupyter Notebooks:** 按顺序执行单元格，以验证代码示例是否正常运行
2. **测验应用测试:** 通过开发服务器进行手动测试
3. **翻译验证:** 检查以下目录中的翻译内容 `translations/` 文件夹
4. **测验应用代码检查:** `npm run lint` 在 `etc/quiz-app/`

### 运行代码示例：

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## 代码风格

### Python 代码风格

- 教育代码遵循标准 Python 规范
- 代码应清晰易读，以便学习为先，不以优化为先
- 添加注释解释关键概念
- 适合 Jupyter Notebook：尽可能确保单元格可独立运行
- 课程内容没有严格的代码检查要求

### JavaScript/Vue.js (测验应用)

- ESLint 配置位于 `etc/quiz-app/eslint.config.js`
- 运行 `npm run lint` 以检查问题，或运行 `npm run lint -- --fix` 以应用修复
- 遵循 Vue 3 Options API 规范，使用 Vite 和 Node.js 24 LTS
- 基于组件的架构

### 文件组织

```
lessons/
  ├── 0-course-setup/          # Setup instructions
  ├── 1-Intro/                 # Introduction to AI
  ├── 2-Symbolic/              # Symbolic AI
  ├── 3-NeuralNetworks/        # Neural Networks basics
  ├── 4-ComputerVision/        # Computer Vision
  ├── 5-NLP/                   # Natural Language Processing
  ├── 6-Other/                 # Other AI techniques
  ├── 7-Ethics/                # AI Ethics
  └── X-Extras/                # Additional content

etc/
  ├── quiz-app/                # Vue.js quiz application
  └── quiz-src/                # Quiz source files

translations/                  # Multi-language translations
```

## 构建与部署

### Jupyter 内容

无需构建流程——Jupyter Notebooks 可直接运行。

### 测验应用

```bash
cd etc/quiz-app

# Development
npm run serve

# Production build
npm run build  # Outputs to etc/quiz-app/dist/

# Deploy to Azure Static Web Apps
# Azure automatically creates GitHub Actions workflow
# See etc/quiz-app/README.md for detailed deployment instructions
```

### 文档网站

此资源库使用 Docsify 编写文档：
- `index.html` 用作入口点
- 无需构建——通过 GitHub Pages 直接提供
- 访问地址： https://microsoft.github.io/AI-For-Beginners/

## 贡献指南

### 拉取请求流程

1. **标题格式:** 标题应清晰、具体地描述更改内容
2. **CLA 要求:** 必须签署 Microsoft CLA (自动检查)
3. **内容指南:**
   - 保持教育导向，并适合初学者
   - 测试笔记本中的所有代码示例
   - 确保笔记本从头到尾都能运行
   - 修改英文内容时，请更新翻译
4. **测验应用更改:** 运行 `npm run lint` 然后再提交

### 翻译贡献

- 翻译通过 GitHub Actions 使用 co-op-translator 自动完成
- 手动翻译请放在 `translations/<language-code>/`
- 测验翻译位于 `etc/quiz-app/src/assets/translations/`
- 支持的语言：40 多种 (完整列表请参阅 README)

### 当前贡献领域

请参阅 `etc/CONTRIBUTING.md` 了解当前需求：
- 深度强化学习章节
- 目标检测改进
- 命名实体识别示例
- 自定义嵌入训练示例

## 环境配置

### 必需依赖项

```bash
# Core Python packages (from requirements.txt)
tensorflow==2.17.0
torch (via conda)
torchvision (via conda)
keras==3.5.0
opencv (via conda)
scikit-learn
numpy==1.26
pandas==2.2.2
matplotlib==3.9
jupyter
```

### 环境变量

基本用法不需要特殊环境变量。

对于 Azure 部署 (测验应用):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (由 Azure 自动设置)

## 调试与故障排除

### 常见问题

**问题:** 无法创建 Conda 环境
- **解决方案:** 先更新 conda： `conda update conda -y`
- 确保有足够的磁盘空间 (建议预留 50GB)

**问题:** 找不到 Jupyter 内核
- **解决方案:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**问题:** 笔记本中未检测到 GPU
- **解决方案:** 
  - 验证 CUDA 安装： `nvidia-smi`
  - 检查 PyTorch GPU： `python -c "import torch; print(torch.cuda.is_available())"`
  - 检查 TensorFlow GPU： `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**问题:** 测验应用无法启动
- **解决方案:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**问题:** Binder 超时或阻止下载
- **解决方案:** 使用 GitHub Codespaces 或本地设置，以获得更好的资源访问能力

### 内存问题

部分课程需要大量 RAM (建议使用 8GB 以上):
- 资源密集型课程请使用云 VM
- 训练模型时关闭其他应用程序
- 如果内存不足，请减小笔记本中的批次大小

## 补充说明

### 课程讲师须知

- 请参阅 `lessons/0-course-setup/for-teachers.md` 获取教学指导
- 课程内容相互独立，可按顺序授课，也可单独选用
- 预计用时：12 周，每周 2 节课

### 云资源

- **Azure for Students:** 为学生提供免费额度
- **Microsoft Learn:** 其中链接了补充学习路径
- **Binder:** 免费，但资源有限且存在一些网络限制

### 代码运行选项

1. **本地 (推荐):** 完全控制、性能最佳，并支持 GPU
2. **GitHub Codespaces:** 基于云的 VS Code，适合快速访问
3. **Binder:** 基于浏览器的 Jupyter，免费但资源有限
4. **Azure ML Notebooks:** 提供 GPU 支持的企业级选项
5. **Google Colab:** 逐个上传笔记本，并可使用免费 GPU 配额

### 使用笔记本

- 笔记本旨在通过逐个运行单元格来辅助学习
- 许多笔记本会在首次运行时下载数据集 (可能需要一些时间)
- 部分模型需要 GPU 才能在合理时间内完成训练
- 尽可能使用预训练模型以减少计算需求

### 性能注意事项

- 后续的计算机视觉课程 (CNN、GAN) 可受益于 GPU 加速
- NLP Transformer 课程可能需要大量 RAM
- 从头开始训练有助于学习，但耗时较长
- 迁移学习示例可缩短训练时间

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->