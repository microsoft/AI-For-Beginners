# AGENTS.md

## ภาพรวมโปรเจกต์

AI for Beginners เป็นหลักสูตรที่ครอบคลุมพื้นฐานปัญญาประดิษฐ์ ระยะเวลา 12 สัปดาห์ รวม 24 บทเรียน ที่เก็บข้อมูลเพื่อการศึกษานี้ประกอบด้วยบทเรียนภาคปฏิบัติที่ใช้ Jupyter Notebooks แบบทดสอบ และแล็บลงมือทำ หลักสูตรครอบคลุมหัวข้อต่อไปนี้:

- AI เชิงสัญลักษณ์ด้วยการแทนความรู้และระบบผู้เชี่ยวชาญ
- โครงข่ายประสาทเทียมและการเรียนรู้เชิงลึกด้วย TensorFlow และ PyTorch
- เทคนิคและสถาปัตยกรรมด้านคอมพิวเตอร์วิทัศน์
- การประมวลผลภาษาธรรมชาติ (NLP) รวมถึง transformers และ BERT
- หัวข้อเฉพาะทาง: อัลกอริทึมเชิงพันธุกรรม การเรียนรู้แบบเสริมกำลัง และระบบหลายเอเจนต์
- จริยธรรม AI และหลักการใช้ AI อย่างมีความรับผิดชอบ

**เทคโนโลยีหลัก:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (สำหรับแอปแบบทดสอบ)

**สถาปัตยกรรม:** ที่เก็บเนื้อหาด้านการศึกษาที่มี Jupyter Notebooks จัดหมวดหมู่ตามหัวข้อ เสริมด้วยแอปแบบทดสอบที่สร้างด้วย Vue.js และรองรับหลายภาษาอย่างครอบคลุม

## คำสั่งตั้งค่า

### สภาพแวดล้อมการพัฒนาหลัก (Python/Jupyter)

หลักสูตรออกแบบมาให้ใช้งานด้วย Python และ Jupyter Notebooks แนวทางที่แนะนำคือใช้ miniconda:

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

### ทางเลือก: ใช้ devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### การตั้งค่าแอปแบบทดสอบ

แอปแบบทดสอบเป็นแอป Vue.js แยกต่างหาก ซึ่งอยู่ใน `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## เวิร์กโฟลว์การพัฒนา

### การใช้งาน Jupyter Notebooks

1. **การพัฒนาในเครื่อง:**
   - เปิดใช้งานสภาพแวดล้อม conda: `conda activate ai4beg`
   - เริ่ม Jupyter: `jupyter notebook` หรือ `jupyter lab`
   - ไปยังโฟลเดอร์บทเรียนและเปิด `.ipynb` ไฟล์
   - เรียกใช้เซลล์แบบโต้ตอบเพื่อเรียนตามบทเรียน

2. **VS Code พร้อมส่วนขยาย Python:**
   - เปิดที่เก็บข้อมูลใน VS Code
   - ติดตั้งส่วนขยาย Python
   - VS Code จะตรวจหาและใช้สภาพแวดล้อม conda โดยอัตโนมัติ
   - เปิด `.ipynb` ไฟล์ได้โดยตรงใน VS Code

3. **การพัฒนาบนคลาวด์:**
   - **GitHub Codespaces:** คลิก "Code" → "Codespaces" → "Create codespace on main"
   - **Binder:** ใช้ป้าย Binder ใน README เพื่อเปิดใช้งานผ่านเบราว์เซอร์
   - หมายเหตุ: Binder มีทรัพยากรจำกัดและมีข้อจำกัดในการเข้าถึงเว็บบางประการ

### การรองรับ GPU สำหรับบทเรียนขั้นสูง

บทเรียนช่วงหลังได้รับประโยชน์อย่างมากจากการเร่งความเร็วด้วย GPU:

- **Azure Data Science VM:** ใช้ VM ซีรีส์ NC ที่รองรับ GPU
- **Azure Machine Learning:** ใช้ฟีเจอร์โน้ตบุ๊กพร้อมการประมวลผลด้วย GPU
- **Google Colab:** อัปโหลดโน้ตบุ๊กทีละไฟล์ (รองรับ GPU ฟรี)

### การพัฒนาแอปแบบทดสอบ

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## คำแนะนำในการทดสอบ

นี่คือที่เก็บข้อมูลเพื่อการศึกษาที่เน้นเนื้อหาการเรียนรู้ ไม่ใช่การทดสอบซอฟต์แวร์ จึงไม่มีชุดทดสอบแบบทั่วไป

### แนวทางการตรวจสอบ:

1. **Jupyter Notebooks:** เรียกใช้เซลล์ตามลำดับเพื่อตรวจสอบว่าตัวอย่างโค้ดทำงานได้
2. **การทดสอบแอปแบบทดสอบ:** ทดสอบด้วยตนเองผ่านเซิร์ฟเวอร์สำหรับการพัฒนา
3. **การตรวจสอบคำแปล:** ตรวจสอบเนื้อหาที่แปลแล้วในโฟลเดอร์ `translations/` โฟลเดอร์
4. **การตรวจโค้ดแอปแบบทดสอบด้วย Lint:** `npm run lint` ใน `etc/quiz-app/`

### การเรียกใช้ตัวอย่างโค้ด:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## รูปแบบโค้ด

### รูปแบบโค้ด Python

- ใช้แนวทางมาตรฐานของ Python สำหรับโค้ดเพื่อการศึกษา
- เขียนโค้ดให้ชัดเจนและอ่านง่าย โดยให้ความสำคัญกับการเรียนรู้มากกว่าการปรับแต่งประสิทธิภาพ
- ใส่คำอธิบายแนวคิดสำคัญไว้ในคอมเมนต์
- เหมาะกับ Jupyter Notebook: หากเป็นไปได้ เซลล์ควรทำงานได้ด้วยตัวเอง
- ไม่มีข้อกำหนดการตรวจโค้ดที่เข้มงวดสำหรับเนื้อหาบทเรียน

### JavaScript/Vue.js (แอปแบบทดสอบ)

- การตั้งค่า ESLint ใน `etc/quiz-app/eslint.config.js`
- เรียกใช้ `npm run lint` เพื่อตรวจสอบปัญหา หรือ `npm run lint -- --fix` เพื่อแก้ไขปัญหา
- ใช้แนวทาง Vue 3 Options API ร่วมกับ Vite และ Node.js 24 LTS
- สถาปัตยกรรมแบบคอมโพเนนต์

### การจัดระเบียบไฟล์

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

## การสร้างและการปรับใช้

### เนื้อหา Jupyter

ไม่จำเป็นต้องมีกระบวนการสร้าง — เรียกใช้ Jupyter Notebooks ได้โดยตรง

### แอปแบบทดสอบ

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

### เว็บไซต์เอกสารประกอบ

ที่เก็บข้อมูลนี้ใช้ Docsify สำหรับเอกสารประกอบ:
- `index.html` ใช้เป็นจุดเริ่มต้น
- ไม่ต้องสร้าง — ให้บริการโดยตรงผ่าน GitHub Pages
- เข้าถึงได้ที่: https://microsoft.github.io/AI-For-Beginners/

## แนวทางการมีส่วนร่วม

### ขั้นตอนการส่ง Pull Request

1. **รูปแบบชื่อเรื่อง:** ตั้งชื่อเรื่องให้ชัดเจนและสื่อความหมาย เพื่ออธิบายการเปลี่ยนแปลง
2. **ข้อกำหนด CLA:** ต้องลงนามใน Microsoft CLA (การตรวจสอบอัตโนมัติ)
3. **แนวทางด้านเนื้อหา:**
   - เน้นด้านการศึกษาและใช้แนวทางที่เป็นมิตรกับผู้เริ่มต้น
   - ทดสอบตัวอย่างโค้ดทั้งหมดในโน้ตบุ๊ก
   - ตรวจสอบให้แน่ใจว่าโน้ตบุ๊กทำงานได้ตั้งแต่ต้นจนจบ
   - ปรับปรุงคำแปลหากแก้ไขเนื้อหาภาษาอังกฤษ
4. **การเปลี่ยนแปลงแอปแบบทดสอบ:** เรียกใช้ `npm run lint` ก่อนคอมมิต

### การมีส่วนร่วมในการแปล

- การแปลดำเนินการโดยอัตโนมัติผ่าน GitHub Actions โดยใช้ co-op-translator
- ให้นำคำแปลที่ทำด้วยตนเองไปไว้ใน `translations/<language-code>/`
- คำแปลของแบบทดสอบอยู่ใน `etc/quiz-app/src/assets/translations/`
- ภาษาที่รองรับ: มากกว่า 40 ภาษา (ดูรายชื่อทั้งหมดใน README)

### หัวข้อที่กำลังเปิดรับการมีส่วนร่วม

ดู `etc/CONTRIBUTING.md` เพื่อดูความต้องการในปัจจุบัน:
- ส่วนการเรียนรู้แบบเสริมกำลังเชิงลึก
- การปรับปรุงการตรวจจับวัตถุ
- ตัวอย่างการรู้จำเอนทิตีที่มีชื่อ
- ตัวอย่างการฝึก embedding แบบกำหนดเอง

## การกำหนดค่าสภาพแวดล้อม

### ข้อกำหนดการพึ่งพา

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

### ตัวแปรสภาพแวดล้อม

การใช้งานพื้นฐานไม่จำเป็นต้องตั้งค่าตัวแปรสภาพแวดล้อมพิเศษ

สำหรับการปรับใช้บน Azure (แอปแบบทดสอบ):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (Azure ตั้งค่าให้อัตโนมัติ)

## การดีบักและการแก้ไขปัญหา

### ปัญหาที่พบบ่อย

**ปัญหา:** สร้างสภาพแวดล้อม conda ไม่สำเร็จ
- **วิธีแก้ไข:** อัปเดต conda ก่อน: `conda update conda -y`
- ตรวจสอบให้แน่ใจว่ามีพื้นที่ดิสก์เพียงพอ (แนะนำให้มี 50GB)

**ปัญหา:** ไม่พบเคอร์เนล Jupyter
- **วิธีแก้ไข:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**ปัญหา:** ไม่พบ GPU ในโน้ตบุ๊ก
- **วิธีแก้ไข:** 
  - ตรวจสอบการติดตั้ง CUDA: `nvidia-smi`
  - ตรวจสอบ GPU ของ PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - ตรวจสอบ GPU ของ TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**ปัญหา:** แอปแบบทดสอบเริ่มทำงานไม่ได้
- **วิธีแก้ไข:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**ปัญหา:** Binder หมดเวลาหรือบล็อกการดาวน์โหลด
- **วิธีแก้ไข:** ใช้ GitHub Codespaces หรือการตั้งค่าในเครื่องเพื่อให้เข้าถึงทรัพยากรได้ดียิ่งขึ้น

### ปัญหาหน่วยความจำ

บทเรียนบางบทต้องใช้ RAM มาก (แนะนำให้มี 8GB ขึ้นไป):
- ใช้ VM บนคลาวด์สำหรับบทเรียนที่ใช้ทรัพยากรมาก
- ปิดแอปพลิเคชันอื่นขณะฝึกโมเดล
- ลดขนาด batch ในโน้ตบุ๊กหากหน่วยความจำไม่เพียงพอ

## หมายเหตุเพิ่มเติม

### สำหรับผู้สอนหลักสูตร

- ดู `lessons/0-course-setup/for-teachers.md` สำหรับแนวทางการสอน
- บทเรียนสามารถเรียนแยกกันได้ และสามารถสอนตามลำดับหรือเลือกสอนเป็นรายบทได้
- ระยะเวลาโดยประมาณ: 12 สัปดาห์ สัปดาห์ละ 2 บทเรียน

### ทรัพยากรบนคลาวด์

- **Azure for Students:** นักเรียนและนักศึกษาสามารถรับเครดิตได้ฟรี
- **Microsoft Learn:** มีลิงก์ไปยังเส้นทางการเรียนรู้เพิ่มเติมตลอดเนื้อหา
- **Binder:** ใช้ฟรี แต่มีทรัพยากรจำกัดและข้อจำกัดด้านเครือข่ายบางประการ

### ตัวเลือกการเรียกใช้โค้ด

1. **ในเครื่อง (แนะนำ):** ควบคุมได้เต็มที่ ประสิทธิภาพดีที่สุด และรองรับ GPU
2. **GitHub Codespaces:** VS Code บนคลาวด์ เหมาะสำหรับการเข้าถึงอย่างรวดเร็ว
3. **Binder:** Jupyter บนเบราว์เซอร์ ใช้ฟรีแต่มีข้อจำกัด
4. **Azure ML Notebooks:** ตัวเลือกสำหรับองค์กรที่รองรับ GPU
5. **Google Colab:** อัปโหลดโน้ตบุ๊กทีละไฟล์ และมีแพ็กเกจ GPU ฟรีให้ใช้

### การใช้งานโน้ตบุ๊ก

- ออกแบบโน้ตบุ๊กให้เรียกใช้ทีละเซลล์เพื่อการเรียนรู้
- โน้ตบุ๊กจำนวนมากจะดาวน์โหลดชุดข้อมูลเมื่อเรียกใช้ครั้งแรก (อาจใช้เวลา)
- บางโมเดลต้องใช้ GPU เพื่อให้ฝึกได้ในระยะเวลาที่เหมาะสม
- หากทำได้ จะใช้โมเดลที่ฝึกไว้ล่วงหน้าเพื่อลดความต้องการทรัพยากรประมวลผล

### ข้อควรพิจารณาด้านประสิทธิภาพ

- บทเรียนคอมพิวเตอร์วิทัศน์ในช่วงหลัง (CNNs, GANs) ได้ประโยชน์จาก GPU
- บทเรียน NLP ที่ใช้ transformer อาจต้องใช้ RAM มาก
- การฝึกโมเดลตั้งแต่เริ่มต้นให้ความรู้ แต่ใช้เวลานาน
- ตัวอย่างการถ่ายโอนการเรียนรู้ช่วยลดเวลาฝึก

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->