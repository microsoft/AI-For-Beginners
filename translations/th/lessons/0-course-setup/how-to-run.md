# วิธีเรียกใช้โค้ด

หลักสูตรนี้มีตัวอย่างที่เรียกใช้ได้และแบบฝึกปฏิบัติจำนวนมาก ซึ่งคุณน่าจะต้องการเรียกใช้ ในการทำเช่นนี้ คุณต้องสามารถเรียกใช้โค้ด Python ใน Jupyter Notebooks ที่จัดเตรียมไว้เป็นส่วนหนึ่งของหลักสูตรนี้ได้ คุณมีตัวเลือกหลายวิธีในการเรียกใช้โค้ด:

## เรียกใช้ภายในเครื่องคอมพิวเตอร์ของคุณ

หากต้องการเรียกใช้โค้ดภายในเครื่องคอมพิวเตอร์ คุณจำเป็นต้องติดตั้ง Python ขอแนะนำให้ติดตั้ง **[miniconda](https://conda.io/en/latest/miniconda.html)** ซึ่งเป็นการติดตั้งที่ค่อนข้างมีขนาดเล็กและรองรับ `conda` ตัวจัดการแพ็กเกจสำหรับ **สภาพแวดล้อมเสมือนของ Python ที่แตกต่างกัน**.

หลังจากติดตั้ง miniconda แล้ว ให้โคลน repository และสร้างสภาพแวดล้อมเสมือนสำหรับหลักสูตรนี้:

```bash
git clone http://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

> **หมายเหตุสำหรับ Windows**: หากสร้าง environment ไม่สำเร็จขณะติดตั้ง `gdk-pixbuf` โดยใช้ `UnicodeDecodeError` ที่กล่าวถึง `gbk` codec ให้เปิดใช้โหมด UTF-8 ของ Python ในเทอร์มินัล แล้วลองอีกครั้ง ใช้รูปแบบคำสั่งให้ตรงกับเทอร์มินัลที่คุณใช้งาน:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Command Prompt (`cmd.exe`) หรือ Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash รวมถึง Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> หากการลองที่ไม่สำเร็จทำให้ `ai4beg` environment ค้างอยู่ ให้ปิดใช้งานและลบ environment นั้นก่อนลองอีกครั้ง หากมี environment ที่กำลังใช้งานอยู่ ให้ใช้ `conda deactivate` ก่อนเป็นอันดับแรก:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### การใช้ Visual Studio Code ร่วมกับ Python Extension

หลักสูตรนี้เหมาะแก่การใช้งานที่สุดเมื่อเปิดใน [Visual Studio Code](http://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) พร้อมกับ [Python Extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste).

> **หมายเหตุ**: เมื่อคุณโคลนและเปิดไดเรกทอรีใน VS Code แล้ว โปรแกรมจะแนะนำให้ติดตั้งส่วนขยาย Python โดยอัตโนมัติ นอกจากนี้ คุณยังต้องติดตั้ง miniconda ตามที่อธิบายไว้ข้างต้นด้วย

> **หมายเหตุ**: หาก VS Code แนะนำให้คุณเปิด repository อีกครั้งในคอนเทนเนอร์ ให้ปฏิเสธเพื่อใช้การติดตั้ง Python ภายในเครื่อง 

### การใช้ Jupyter ในเบราว์เซอร์

คุณยังสามารถใช้สภาพแวดล้อม Jupyter ผ่านเบราว์เซอร์บนคอมพิวเตอร์ของคุณได้ ทั้ง Jupyter แบบคลาสสิกและ JupyterHub ต่างก็มีสภาพแวดล้อมสำหรับพัฒนาที่สะดวก พร้อมการเติมโค้ดอัตโนมัติ การเน้นสีโค้ด และอื่น ๆ

หากต้องการเริ่ม Jupyter ในเครื่อง ให้ไปที่ไดเรกทอรีของหลักสูตร แล้วเรียกใช้:

```bash
jupyter notebook
```
หรือ
```bash
jupyterhub
```
จากนั้นคุณสามารถไปยังไฟล์ `.ipynb` ไฟล์ใดก็ได้ เปิดไฟล์ แล้วเริ่มทำงานได้

### การเรียกใช้ในคอนเทนเนอร์

อีกทางเลือกหนึ่งแทนการติดตั้ง Python คือเรียกใช้โค้ดในคอนเทนเนอร์ เนื่องจาก repository ของเรามี `.devcontainer` โฟลเดอร์พิเศษที่ระบุวิธีสร้างคอนเทนเนอร์สำหรับ repository นี้ VS Code จึงมีตัวเลือกให้เปิดโค้ดอีกครั้งในคอนเทนเนอร์ วิธีนี้ต้องติดตั้ง Docker และมีความซับซ้อนมากกว่า เราจึงแนะนำสำหรับผู้ใช้ที่มีประสบการณ์มากกว่า

## การเรียกใช้บนคลาวด์

หากคุณไม่ต้องการติดตั้ง Python ในเครื่องและมีทรัพยากรคลาวด์ให้ใช้งาน ทางเลือกที่ดีคือเรียกใช้โค้ดบนคลาวด์ คุณทำได้หลายวิธีดังนี้:

* ใช้ **[GitHub Codespaces](https://github.com/features/codespaces)**, ซึ่งเป็นสภาพแวดล้อมเสมือนที่สร้างให้คุณบน GitHub และเข้าถึงได้ผ่านอินเทอร์เฟซเบราว์เซอร์ของ VS Code หากคุณเข้าถึง Codespaces ได้ เพียงคลิกปุ่ม **Code** ใน repository แล้วเริ่ม codespace ก็พร้อมเริ่มใช้งานได้ทันที
* ใช้ **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) มีทรัพยากรประมวลผลบนคลาวด์ให้ใช้ฟรี เพื่อให้คนอย่างคุณได้ทดลองใช้โค้ดบน GitHub ที่หน้าแรกมีปุ่มสำหรับเปิด repository ใน Binder ซึ่งจะพาคุณไปยังเว็บไซต์ Binder อย่างรวดเร็ว จากนั้นระบบจะสร้างคอนเทนเนอร์เบื้องหลังและเปิดอินเทอร์เฟซเว็บ Jupyter ให้คุณโดยอัตโนมัติ

> **หมายเหตุ**: เพื่อป้องกันการใช้งานในทางที่ผิด Binder จะบล็อกการเข้าถึงทรัพยากรเว็บบางส่วน ซึ่งอาจทำให้โค้ดบางส่วนที่ดึงโมเดลและ/หรือชุดข้อมูลจากอินเทอร์เน็ตสาธารณะทำงานไม่ได้ คุณอาจต้องหาวิธีแก้ไขบางอย่าง นอกจากนี้ ทรัพยากรประมวลผลที่ Binder ให้มาก็ค่อนข้างจำกัด การฝึกจึงใช้เวลานาน โดยเฉพาะในบทเรียนช่วงหลังที่ซับซ้อนกว่า

## การเรียกใช้บนคลาวด์ด้วย GPU

บทเรียนช่วงหลังบางบทในหลักสูตรนี้จะได้ประโยชน์อย่างมากจากการรองรับ GPU ตัวอย่างเช่น การฝึกโมเดลอาจช้ามากหากไม่มี GPU มีตัวเลือกอยู่สองสามวิธี โดยเฉพาะหากคุณเข้าถึงคลาวด์ได้ผ่าน [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)หรือผ่านสถาบันของคุณ:

* สร้าง [Data Science Virtual Machine](https://docs.microsoft.com/learn/modules/intro-to-azure-data-science-virtual-machine/?WT.mc_id=academic-77998-cacaste) แล้วเชื่อมต่อกับเครื่องนั้นผ่าน Jupyter จากนั้นคุณก็สามารถโคลน repository ลงในเครื่องและเริ่มเรียนรู้ได้ VM ซีรีส์ NC รองรับ GPU

> **หมายเหตุ**: การสมัครใช้งานบางประเภท รวมถึง Azure for Students ไม่ได้รองรับ GPU มาให้โดยค่าเริ่มต้น คุณอาจต้องส่งคำขอรับคอร์ GPU เพิ่มเติมผ่านฝ่ายสนับสนุนด้านเทคนิค

* สร้าง [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) จากนั้นใช้ฟีเจอร์ Notebook ที่นั่น [วิดีโอนี้](https://azure-for-academics.github.io/quickstart/azureml-papers/) แสดงวิธีโคลน repository ลงใน Azure ML notebook และเริ่มใช้งาน

คุณยังสามารถใช้ Google Colab ซึ่งมี GPU ให้ใช้งานฟรีบางส่วน และอัปโหลด Jupyter Notebooks ไปที่นั่นเพื่อเรียกใช้ทีละรายการได้

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->