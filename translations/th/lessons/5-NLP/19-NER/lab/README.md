# NER

งานมอบหมายในห้องปฏิบัติการจาก [หลักสูตร AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## โจทย์

ในห้องปฏิบัติการนี้ คุณต้องฝึกโมเดลการรู้จำเอนทิตีที่มีชื่อ (NER) สำหรับคำศัพท์ทางการแพทย์

## ชุดข้อมูล

ในการฝึกโมเดล NER เราจำเป็นต้องมีชุดข้อมูลที่ติดป้ายกำกับเอนทิตีทางการแพทย์อย่างเหมาะสม [ชุดข้อมูล BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) มีเอนทิตีโรคและสารเคมีที่ติดป้ายกำกับจากบทความมากกว่า 1,500 ฉบับ คุณสามารถดาวน์โหลดชุดข้อมูลได้หลังจากลงทะเบียนบนเว็บไซต์

ชุดข้อมูล BC5CDR มีลักษณะดังนี้:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

ในชุดข้อมูลนี้ สองบรรทัดแรกเป็นชื่อเรื่องและบทคัดย่อของบทความ จากนั้นจะเป็นเอนทิตีแต่ละรายการพร้อมตำแหน่งเริ่มต้นและสิ้นสุดภายในส่วนชื่อเรื่องและบทคัดย่อ นอกจากประเภทของเอนทิตีแล้ว คุณยังจะได้รับ ID ออนโทโลยีของเอนทิตีนี้ภายในออนโทโลยีทางการแพทย์บางรายการด้วย

คุณจะต้องเขียนโค้ด Python เพื่อแปลงข้อมูลนี้เป็นการเข้ารหัส BIO

## โครงข่าย

การลองทำ NER ครั้งแรกสามารถทำได้โดยใช้โครงข่าย LSTM เช่นเดียวกับตัวอย่างที่คุณได้เห็นระหว่างบทเรียน อย่างไรก็ตาม ในงานด้าน NLP [สถาปัตยกรรม Transformer](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))และโดยเฉพาะอย่างยิ่ง [โมเดลภาษา BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) ให้ผลลัพธ์ที่ดีกว่ามาก โมเดล BERT ที่ผ่านการฝึกล่วงหน้าจะเข้าใจโครงสร้างทั่วไปของภาษา และสามารถปรับแต่งให้เหมาะกับงานเฉพาะได้โดยใช้ชุดข้อมูลและทรัพยากรการคำนวณที่ค่อนข้างน้อย

เนื่องจากเราวางแผนจะนำ NER ไปใช้กับงานด้านการแพทย์ การใช้โมเดล BERT ที่ฝึกด้วยข้อความทางการแพทย์จึงเป็นเรื่องสมเหตุสมผล Microsoft Research ได้เผยแพร่โมเดลที่ผ่านการฝึกล่วงหน้าซึ่งเรียกว่า [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (ก่อนหน้านี้มีชื่อว่า *PubMedBERT*; ดู [บทความตีพิมพ์](https://arxiv.org/abs/2007.15779)). โมเดลนี้ได้รับการฝึกตั้งแต่เริ่มต้นด้วยบทคัดย่อจากคลังข้อมูล [PubMed](https://pubmed.ncbi.nlm.nih.gov/) นี้

สิ่งที่ *เป็นมาตรฐานโดยพฤตินัย* สำหรับการฝึกโมเดล Transformer คือไลบรารี [Hugging Face Transformers](https://huggingface.co/) นอกจากนี้ยังมีคลังโมเดลที่ผ่านการฝึกล่วงหน้าซึ่งดูแลโดยชุมชน รวมถึง BiomedBERT ด้วย หากต้องการโหลดและใช้โมเดลนี้ เราต้องใช้โค้ดเพียงไม่กี่บรรทัด:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

สิ่งนี้จะทำให้เราได้ `model` เอง ซึ่งสร้างขึ้นสำหรับงานจำแนกประเภทโทเค็นโดยใช้ `classes` จำนวนคลาส รวมถึง `tokenizer` ออบเจ็กต์ที่สามารถแบ่งข้อความอินพุตออกเป็นโทเค็นได้ คุณจะต้องแปลงชุดข้อมูลเป็นรูปแบบ BIO โดยคำนึงถึงการแยกโทเค็นของ BiomedBERT ด้วย คุณสามารถใช้ [โค้ด Python ส่วนนี้](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) เป็นแนวทางได้

## สรุป

งานนี้ใกล้เคียงกับงานจริงที่คุณอาจต้องทำอย่างมาก หากต้องการค้นหาข้อมูลเชิงลึกเพิ่มเติมจากข้อความภาษาธรรมชาติจำนวนมาก ในกรณีของเรา เราสามารถนำโมเดลที่ฝึกแล้วไปใช้กับ [ชุดข้อมูลบทความที่เกี่ยวข้องกับ COVID](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) และดูว่าเราจะค้นพบข้อมูลเชิงลึกอะไรได้บ้าง [บทความบล็อกนี้](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) และ [บทความวิจัยนี้](https://www.mdpi.com/2504-2289/6/1/4) อธิบายงานวิจัยที่สามารถทำได้กับคลังบทความนี้โดยใช้ NER

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->