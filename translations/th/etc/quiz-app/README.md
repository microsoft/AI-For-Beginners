# แบบทดสอบ

แบบทดสอบเหล่านี้เป็นแบบทดสอบก่อนและหลังการบรรยายสำหรับหลักสูตร AI ที่ https://aka.ms/ai-beginners

## การเพิ่มชุดแบบทดสอบที่แปลแล้ว

เพิ่มคำแปลแบบทดสอบโดยสร้างโครงสร้างแบบทดสอบที่สอดคล้องกันในโฟลเดอร์ `assets/translations` แบบทดสอบต้นฉบับอยู่ใน `assets/translations/en`. แบบทดสอบแบ่งออกเป็นหลายกลุ่มตามบทเรียน โปรดตรวจสอบว่าหมายเลขตรงกับส่วนแบบทดสอบที่ถูกต้อง หลักสูตรนี้มีแบบทดสอบทั้งหมด 40 ข้อ โดยเริ่มนับจาก 0

หลังจากแก้ไขคำแปลแล้ว ให้แก้ไขไฟล์ index.js ในโฟลเดอร์คำแปลเพื่อนำเข้าไฟล์ทั้งหมดตามรูปแบบที่กำหนดใน `en`.

แก้ไขไฟล์ `index.js` ใน `assets/translations` เพื่อนำเข้าไฟล์คำแปลใหม่

จากนั้นแก้ไขเมนูดรอปดาวน์ใน `App.vue` ของแอปนี้เพื่อเพิ่มภาษาของคุณ ใช้ตัวย่อที่แปลแล้วให้ตรงกับชื่อโฟลเดอร์ภาษาของคุณ

สุดท้าย แก้ไขลิงก์แบบทดสอบทั้งหมดในบทเรียนที่แปลแล้ว หากมี โดยเพิ่มภาษานี้เป็นพารามิเตอร์ query: `?loc=fr` ตัวอย่างเช่น

## การตั้งค่าโปรเจ็กต์

ใช้ Node.js 24 LTS แอปนี้ใช้ Vue 3 และ Vite ข้อความแบบทดสอบยังคงอยู่ในไฟล์คำแปล
ที่มีอยู่เดิม ไม่จำเป็นต้องใช้ Vue I18n เพื่อเลือกไฟล์เหล่านี้

```
npm ci
```

### คอมไพล์และโหลดซ้ำอัตโนมัติสำหรับการพัฒนา

```
npm run serve
```

### คอมไพล์และย่อขนาดสำหรับใช้งานจริง

```
npm run build
```

### ตรวจสอบโค้ด

```
npm run lint
```

หากต้องการใช้การแก้ไขที่มีอยู่ ให้เรียกใช้ `npm run lint -- --fix`.

### ทดสอบแอปเวอร์ชันใช้งานจริง

```
npx playwright install chromium
npm run build
npm test
```

การทดสอบบนเบราว์เซอร์ครอบคลุมการนำทางในแบบทดสอบ การให้คะแนน การเลือกภาษา และพารามิเตอร์ภาษาที่
ไม่รองรับ เรียกใช้ `npm audit --audit-level=low` เพื่อตรวจสอบ
ช่องโหว่ที่ทราบในทั้งทรัพยากรที่ต้องใช้ขณะทำงานและทรัพยากรสำหรับการพัฒนา

### ปรับแต่งการกำหนดค่า

ดู [เอกสารอ้างอิงการกำหนดค่า Vite](https://vite.dev/config/).

เครดิต: ขอขอบคุณผู้สร้างแอปแบบทดสอบเวอร์ชันดั้งเดิม: https://github.com/arpan45/simple-quiz-vue

## การปรับใช้บน Azure

คู่มือทีละขั้นตอนเพื่อช่วยให้คุณเริ่มต้นใช้งาน:

1. Fork ที่เก็บ GitHub
ตรวจสอบให้แน่ใจว่าโค้ดเว็บแอปแบบสแตติกของคุณอยู่ในที่เก็บ GitHub ของคุณ ให้ fork ที่เก็บนี้

2. สร้าง Azure Static Web App
- สร้างและ [บัญชี Azure](http://azure.microsoft.com)
- ไปที่ [พอร์ทัล Azure](https://portal.azure.com) 
- คลิก “Create a resource” แล้วค้นหา “Static Web App”
- คลิก “Create”

3. กำหนดค่า Static Web App
- ข้อมูลพื้นฐาน: Subscription: เลือก Azure subscription ของคุณ
- Resource Group: สร้าง resource group ใหม่หรือใช้กลุ่มที่มีอยู่
- Name: ระบุชื่อสำหรับเว็บแอปแบบสแตติกของคุณ
- Region: เลือกภูมิภาคที่ใกล้กับผู้ใช้ของคุณมากที่สุด

- #### รายละเอียดการปรับใช้:
- Source: เลือก “GitHub”
- บัญชี GitHub: อนุญาตให้ Azure เข้าถึงบัญชี GitHub ของคุณ
- องค์กร: เลือกองค์กร GitHub ของคุณ
- ที่เก็บ: เลือกที่เก็บที่มีเว็บแอปแบบสแตติกของคุณ
- Branch: เลือก branch ที่ต้องการใช้ปรับใช้

- #### รายละเอียดการบิลด์:
- ค่าที่ตั้งไว้ล่วงหน้าสำหรับการบิลด์: เลือกเฟรมเวิร์กที่ใช้สร้างแอปของคุณ (เช่น React, Angular, Vue เป็นต้น).
- ตำแหน่งแอป: ระบุโฟลเดอร์ที่มีโค้ดแอปของคุณ (เช่น / หากอยู่ในโฟลเดอร์ราก).
- ตำแหน่ง API: หากคุณมี API ให้ระบุตำแหน่งของ API (ไม่บังคับ).
- ตำแหน่งเอาต์พุต: ระบุโฟลเดอร์ที่สร้างเอาต์พุตจากการบิลด์ (เช่น build หรือ dist).

4. ตรวจสอบและสร้าง
ตรวจสอบการตั้งค่าของคุณแล้วคลิก “Create” Azure จะตั้งค่าทรัพยากรที่จำเป็นและสร้างเวิร์กโฟลว์ GitHub Actions ในที่เก็บของคุณ

5. เวิร์กโฟลว์ GitHub Actions
Azure จะสร้างไฟล์เวิร์กโฟลว์ GitHub Actions ในที่เก็บของคุณโดยอัตโนมัติ (.github/workflows/azure-static-web-apps-<name>.yml). เวิร์กโฟลว์นี้จะจัดการกระบวนการบิลด์และการปรับใช้

6. ตรวจสอบการปรับใช้
ไปที่แท็บ “Actions” ในที่เก็บ GitHub ของคุณ
คุณควรเห็นเวิร์กโฟลว์ที่กำลังทำงาน เวิร์กโฟลว์นี้จะบิลด์และปรับใช้เว็บแอปแบบสแตติกของคุณบน Azure
เมื่อเวิร์กโฟลว์ทำงานเสร็จ แอปของคุณจะพร้อมใช้งานผ่าน URL ของ Azure ที่ระบุ

### ตัวอย่างไฟล์เวิร์กโฟลว์

ตัวอย่างไฟล์เวิร์กโฟลว์ GitHub Actions อาจมีลักษณะดังนี้:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "etc/quiz-app # App source code path"
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### แหล่งข้อมูลเพิ่มเติม
- [เอกสารประกอบ Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [เอกสารประกอบ GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->