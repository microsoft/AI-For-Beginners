# การตรวจสอบเบื้องต้นของโมเดล

การตรวจสอบเล็กๆ สองอย่างที่ช่วยให้ผู้มีส่วนร่วมแสดงหลักฐานที่มีวันที่กำกับได้ว่า
สามารถใช้โมเดลในการเรียนการสอนได้ ให้เรียกใช้การตรวจสอบอย่างใดอย่างหนึ่งก่อนที่ตัวอย่างซึ่งต้องใช้โมเดล
จะถูกรวมเข้าหรือเผยแพร่ และเก็บผลลัพธ์ไว้กับ pull request

| เครื่องมือ | ตอบคำถามว่า | ไฟล์ |
|---|---|---|
| การตรวจสอบวงจรชีวิตเบื้องต้น | โมเดลคลาวด์นี้ ที่เวอร์ชัน ภูมิภาค และประเภทการติดตั้งใช้งานนี้โดยเฉพาะ ยังคงให้บริการอยู่หลังจากวันที่ตรวจทานไปแล้วหกเดือนตามปฏิทินหรือไม่ | `lifecycle_preflight.py` |
| การตรวจสอบ Foundry Local เบื้องต้น | สามารถใช้นามแฝง Foundry Local นี้ในการเรียนการสอนบนเครื่องที่มี SDK เวอร์ชันที่กำหนดไว้หรือไม่ | `foundry_local_preflight.py` |

เครื่องมือทั้งสองใช้เฉพาะไลบรารีมาตรฐานของ Python แต่ละเครื่องมือประกอบด้วย
ฟังก์ชันทั่วไปที่รับวันที่อ้างอิงและข้อมูล แล้วคืนผลการตัดสินพร้อม
เหตุผล และมีส่วนติดต่อบรรทัดคำสั่งแบบบาง การตรวจสอบวงจรชีวิตเบื้องต้นจะอ่านไฟล์ JSON สองไฟล์
ที่คุณระบุให้ และไม่เรียกใช้เครือข่าย การตรวจสอบ Foundry Local เบื้องต้นจะอ่าน
ไฟล์แค็ตตาล็อกที่บันทึกไว้ โดยมีเพียงการตรวจสอบเสริม `--live` เท่านั้นที่ใช้ SDK ที่ติดตั้งอยู่
เครื่องมือทั้งสองไม่ดาวน์โหลดโมเดลหรือเริ่มบริการ Foundry Local

| รหัสการออก | ผลการตัดสิน | ความหมาย |
|---|---|---|
| 0 | ACCEPTED | ทุกรายการผ่านกฎทุกข้อ |
| 1 | REJECTED | มีกฎอย่างน้อยหนึ่งข้อปฏิเสธรายการ |
| 2 | NOT EXECUTED | ไม่มีสิ่งใดได้รับการพิสูจน์: ไม่มีข้อมูล ไม่มีเครื่องมือ หรือไม่ได้ลงชื่อเข้าใช้ กรณีนี้ไม่ใช่ความล้มเหลวและไม่ใช่การอนุมัติ หากแยกวิเคราะห์บรรทัดคำสั่งไม่ได้ ก็จะออกด้วยรหัส 2 |

เครื่องมือแต่ละตัวพิมพ์ผลลัพธ์ JSON ไปยัง stdout และสรุปสั้นๆ ไปยัง stderr ใน
PowerShell ให้อ่านรหัสการออกจาก `$LASTEXITCODE`. `--output PATH` และยังเขียน
JSON ลงในไฟล์ UTF-8 ด้วย

ผลลัพธ์ที่ยอมรับเป็นบันทึกที่มีวันที่กำกับ ไม่ใช่การรับประกัน ผู้ให้บริการอาจเปลี่ยน
กำหนดการ รวมถึงการยุติการให้บริการฉุกเฉิน ให้เรียกใช้การตรวจสอบเบื้องต้นอีกครั้ง
ก่อนรวมการเปลี่ยนแปลงและก่อนเผยแพร่ จากนั้นทำทุกเดือน และทันที
หลังได้รับประกาศเกี่ยวกับวงจรชีวิต โดยตั้งใจไม่จัดทำรายชื่อโมเดลที่ "ปลอดภัย":
หลักฐานก็คือผลการตัดสิน การตรวจสอบเบื้องต้นไม่ได้ตรวจสอบสิทธิ์ โควตา
การเชื่อมต่อ หรือการรองรับเครื่องมือของการติดตั้งใช้งานบนคลาวด์

## เรียกใช้การทดสอบ

จากรากของที่เก็บ:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

การทดสอบไม่ต้องใช้เครือข่าย ไม่ต้องมีการสมัครใช้งาน Azure และไม่ต้องมี Foundry Local โดยจะใช้
ไฟล์ใน `fixtures/` และออบเจ็กต์จำลอง และจะล้มเหลวหากการตรวจสอบเบื้องต้นเปิดการเชื่อมต่อ
เครือข่าย การทดสอบผ่านบน Python 3.10, 3.11, 3.12, 3.13, 3.14 และ 3.15.2
(เรียกใช้บน Windows เท่านั้น เมื่อวันที่ 2026-12-12). การทดสอบบางรายการสร้าง `scratch-*`
โฟลเดอร์ชั่วคราวไว้ข้างไฟล์ทดสอบแล้วลบออก ให้ลบโฟลเดอร์ที่ยังหลงเหลือหลังจาก
การเรียกใช้ถูกขัดจังหวะ

## การตรวจสอบวงจรชีวิตเบื้องต้น

### ผลการตัดสิน

สำหรับตัวอย่างที่เผยแพร่ทุกชิ้น การตรวจสอบเบื้องต้นจะนำชุดข้อมูลของโมเดล เวอร์ชันที่แน่นอน
ตำแหน่งที่ตั้ง ประเภทการติดตั้งใช้งาน และนโยบายการอัปเกรด ไปตรวจสอบกับระเบียนวงจรชีวิต
ส่วนที่ขึ้นกับโมเดลซึ่งซ่อนอยู่ (เช่น ตัวให้คะแนน โมเดลสำหรับเครื่องมือ คำนิยามเอเจนต์ หรือ
ตัวกำหนดเส้นทาง) จะใช้กฎชุดเดียวกัน และหากส่วนที่ขึ้นต่อกันไม่ผ่าน ตัวอย่างนั้นจะถูกปฏิเสธ
ชื่อการติดตั้งใช้งานหรือตัวแปรสภาพแวดล้อมไม่ใช่ข้อมูลระบุตัวโมเดล ให้ระบุ
ว่าแก้ไขแล้วอ้างอิงไปยังสิ่งใด

วันตัดยอดคือวันที่อ้างอิงบวกหกเดือนตามปฏิทิน โดยจำกัดให้อยู่ในวันสุดท้าย
ของเดือน: 2026-12-11 ให้ผลเป็น 2027-06-11 และ 2026-08-31 ให้ผลเป็น 2027-02-28 ตัวอย่าง
จะได้รับการยอมรับก็ต่อเมื่อทั้งวันที่เลิกใช้และวันที่ยุติการให้บริการ
อยู่หลังวันตัดยอดอย่างเคร่งครัด หากหมุดหมายตรงกับวันตัดยอดจะถูกปฏิเสธ หลังจาก
การยุติการให้บริการ คำขอไปยังโมเดลจะส่งกลับ `410 Gone`.

เครื่องมือจะปฏิเสธโดยปริยาย การปฏิเสธมีอยู่สองประเภท:

| ประเภท | เมื่อใด | สิ่งที่ผู้มีส่วนร่วมทำได้ |
|---|---|---|
| ไม่ผ่านเกณฑ์ | หลักฐานระบุว่าโมเดลไม่เหมาะสม: เป็นรุ่นพรีวิว รุ่นเก่า อยู่ระหว่างเลิกใช้ เลิกใช้แล้ว หรือยุติการให้บริการแล้ว มีหมุดหมายอยู่ภายในช่วงเวลา หรือมีนโยบายการอัปเกรดหรือการติดตั้งใช้งานที่อาจเปลี่ยนไปใช้เวอร์ชันอื่น | เลือกโมเดลอื่น |
| ยังยืนยันไม่ได้ | หลักฐานขาดหาย ล้าสมัย ขัดแย้งกัน หรือเกี่ยวข้องกับภูมิภาค ประเภทการติดตั้งใช้งาน หรือเวอร์ชันอื่น หรือวันที่ระบุเป็นเพียงขอบเขตล่างที่ไม่อยู่หลังวันตัดยอด | แก้ไขหลักฐาน หรือเสนอเฉพาะแบบฝึกหัดในเครื่องเท่านั้น |

### ขอบเขตล่างและสถานะ

ระเบียนอาจระบุวันที่เป็นขอบเขตล่าง ซึ่งหมายถึง "ไม่เกิดขึ้นก่อน" ขอบเขตล่าง
ที่อยู่หลังวันตัดยอดจะผ่าน ส่วนวันที่ตรงกับหรืออยู่ก่อนวันดังกล่าวจะยืนยันไม่ได้ เพราะ
ไม่ทราบวันที่จริงว่าอยู่หลังวันนั้นหรือไม่ อนุญาตให้ใช้ขอบเขตล่างได้เฉพาะเมื่อ
ระเบียนระบุว่า `cloud` เป็น `public` และ `fine_tuned` เป็น `false`ไม่ว่าผู้เผยแพร่จะปฏิบัติตามวงจรชีวิตกรณีพิเศษหรือไม่นั้น
เป็นการตัดสินใจของผู้ตรวจทาน ไม่ใช่ของ
เครื่องมือ

อย่าคำนวณขอบเขตล่างจากการคำนวณตามนโยบายเพียงอย่างเดียว วันที่
ยุติการให้บริการที่เผยแพร่สำหรับ `gpt-5.2` เวอร์ชัน `2025-12-11` คือ 2027-06-08 ซึ่งเร็วกว่าวันที่ของเวอร์ชันบวก 18 เดือนอยู่สามวัน
วันที่ของเวอร์ชันบวก 18 เดือน (2027-06-11)ดังนั้น วันที่คำนวณจาก
นโยบายอาจช้ากว่าวันที่จริง ให้บันทึกขอบเขตล่างเฉพาะเมื่อมีเอกสาร
รับรอง และระบุชื่อเอกสารนั้นไว้ในหลักฐาน

เฉพาะ `GenerallyAvailable` (หรือ `GA`) เท่านั้นที่ผ่าน นอกจากนี้ Models API อาจรายงาน
`Stable`ซึ่งการตรวจสอบเบื้องต้นจะถือว่ายังยืนยันไม่ได้: ให้ยืนยันสถานะจากกำหนดการยุติการให้บริการ และบันทึก
พร้อมกับหลักฐาน `GenerallyAvailable` ข้อมูลนำเข้า

### ไฟล์ JSON สองไฟล์ ไฟล์ตัวอย่างใน

แสดงฟิลด์ทุกฟิลด์ `fixtures/lifecycle/` รายการทรัพย์สินเป็นออบเจ็กต์ที่มี

รายการ `samples` รายการแบบเดี่ยวก็ใช้ได้เช่นกัน (หนึ่งรายการ)สำหรับตัวอย่างที่เผยแพร่แต่ละชิ้น:
ฟิลด์

| ความหมาย | ไฟล์โน้ตบุ๊ก สคริปต์ หรือบทเรียนที่ใช้โมเดล |
|---|---|
| `sample_path` | ไม่บังคับ ผู้เผยแพร่โมเดล |
| `publisher` | ชื่อโมเดลตามที่ผู้ให้บริการเผยแพร่ |
| `model` | เวอร์ชันที่ตรวจทานอย่างแน่นอน |
| `version` | และค่าที่ว่างเปล่าจะถูกปฏิเสธ `latest`, `default`, `auto` ภูมิภาค Azure ของการติดตั้งใช้งาน |
| `location` | SKU ของการติดตั้งใช้งาน เช่น |
| `deployment_type` | ยอมรับ `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` ด้วย นโยบายที่อาจย้ายการติดตั้งใช้งานไปยังเวอร์ชันอื่นจะถูกปฏิเสธ)ไม่บังคับ เวอร์ชันที่การติดตั้งใช้งานให้บริการอยู่ในขณะนี้ หากค่าแตกต่างจาก |
| `resolved_version` | จะถูกปฏิเสธ เนื่องจากเป็นนามแฝงที่เปลี่ยนไปแล้ว `version` ไม่บังคับ ส่วนที่ขึ้นต่อกันซึ่งซ่อนอยู่ แต่ละรายการมี |
| `dependencies` | และฟิลด์ชุดเดียวกัน เช่น โมเดลตัวให้คะแนน `role` ข้อมูลวงจรชีวิตเป็นออบเจ็กต์ที่มี |

รายการ `records` รายการแบบเดี่ยวก็ใช้ได้เช่นกัน (และ)
ฟิลด์ `authenticated`:

| ความหมาย | ชุดข้อมูลที่ระเบียนอธิบายอยู่ ระเบียนของภูมิภาคหรือประเภทการติดตั้งใช้งานอื่นไม่ใช่หลักฐานสำหรับรายการนี้ |
|---|---|
| `model`, `version`, `location`, `deployment_type` | ต้องมีทั้งสองรายการจึงจะอนุญาตให้ใช้ขอบเขตล่างได้: |
| `cloud`, `fine_tuned` | และ `public` ผ่าน `false`. |
| `stage` | `GenerallyAvailable` หรือ `GA` จะผ่าน `Preview` และ `Legacy` ถูกตัดออก เช่นเดียวกับ `Deprecating`, `Deprecated` และ `Retired`. |
| `deprecation_date`, `retirement_date` | วันที่ เช่น `2027-06-08` หรือวันที่และเวลา หากค่าว่างเปล่าหรือไม่ถูกต้อง จะยืนยันไม่ได้ |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` เมื่อวันที่เป็นเพียงขอบเขตล่าง |
| `deprecation_evidence`, `retirement_evidence` | ข้อความที่ระบุแหล่งที่มาของแต่ละวันที่ จำเป็นต้องมี |
| `sources` | แหล่งที่มาอย่างน้อยหนึ่งรายการ: ลิงก์เอกสารหรือคำสั่งที่เรียกใช้ |
| `checked_utc` | วันที่ UTC ที่อ่านข้อมูล หากวันที่ตรวจสอบเก่ากว่าวันที่อ้างอิงเกินหนึ่งเดือนตามปฏิทิน จะถือว่าล้าสมัย |
| `authenticated` | ผู้ใช้ระบุเอง: การตรวจสอบเบื้องต้นตรวจสอบค่านี้ไม่ได้ `false` หมายความว่าส่งออกข้อมูลโดยไม่ได้ลงชื่อเข้าใช้ ซึ่งไม่ใช่หลักฐาน และการเรียกใช้จะเป็น NOT EXECUTED |

### เรียกใช้

ส่ง `--reference-date` เพื่อให้ผลลัพธ์เหมือนกันทุกวัน; ไม่ต้องระบุ
หากต้องการใช้วันที่ปัจจุบันในเขตเวลา UTC

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  ACCEPTED  example-samples/eligible/chat-basic.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
  ACCEPTED  example-samples/eligible/chat-with-grader.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
Decision: ACCEPTED (2 accepted, 0 rejected)
```

รายการทรัพย์สินสำหรับทดสอบการถดถอยมี `gpt-5.2` เวอร์ชัน `2025-12-11`, `gpt-4o-mini`
เวอร์ชัน `2024-07-18` และโมเดล Mistral ที่มีการระบุการเลิกใช้ไว้ในเชิงอรรถของ
กำหนดการ ทั้งสามรายการถูกปฏิเสธในวันดังกล่าว:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_regression.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-5.2-retires-inside-window.ipynb  gpt-5.2 2025-12-11
      - deprecation_not_after_cutoff (unverified): the deprecation lower bound 2026-12-11 is on or before the cutoff 2027-06-11, so the real date is not shown to be later
      - retirement_not_after_cutoff (excluded): the retirement on 2027-06-08 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-4o-mini-already-deprecated.ipynb  gpt-4o-mini 2024-07-18
      - stage_not_ga (excluded): stage 'Deprecating' is no longer generally available
      - unknown_deprecation_date (unverified): the deprecation date is missing or is not a valid date
      - retirement_not_after_cutoff (excluded): the retirement on 2027-04-14 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/mistral-document-ai-2512-footnote.ipynb  mistral-document-ai-2512 1
      - deprecation_not_after_cutoff (excluded): the deprecation on 2026-12-15 is on or before the cutoff 2027-06-11
      - retirement_not_after_cutoff (excluded): the retirement on 2027-02-15 is on or before the cutoff 2027-06-11
Decision: REJECTED (0 accepted, 3 rejected)
```

ข้อมูลที่ส่งออกโดยไม่ได้ลงชื่อเข้าใช้ไม่ใช่หลักฐาน การเรียกใช้จะเป็น NOT
EXECUTED และไม่มีการเรียกใช้เครือข่าย:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

หากต้องการตรวจทานตัวอย่างของคุณเอง ให้ระบุไฟล์ของคุณกับคำสั่งเดียวกัน:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

รายการทรัพย์สินว่างเปล่า ไฟล์หายไปหรืออ่านไม่ได้ และไฟล์วงจรชีวิตที่ไม่มี
ระเบียน จะถือเป็น NOT EXECUTED เช่นกัน เพราะไม่มีการตรวจสอบสิ่งใด

### อ่านผลลัพธ์

ตัวอย่างแต่ละชิ้นจะมีระเบียนตรวจทานหนึ่งรายการในรายการ JSON `review_records` ให้นำ
ระเบียนไปวางใน pull request

| ฟิลด์ในระเบียนตรวจทาน | คีย์ JSON |
|---|---|
| พาธของตัวอย่าง | `sample_path` |
| โมเดลและเวอร์ชัน | `model`, `version` และ `resolved_version` |
| ตำแหน่งที่ตั้ง | `location` และ `deployment_type` |
| สถานะ | `stage` |
| หลักฐานของหมุดหมายทั้งสอง | `deprecation.evidence` และ `retirement.evidence`แต่ละรายการมี `date` และ `basis` (`exact` หรือ `lower_bound`) |
| แหล่งที่มา | `sources` |
| วันที่ตรวจสอบ UTC | `checked_utc` |
| ผู้ตรวจทาน | `reviewer` |
| วันตัดยอด | `cutoff` |
| ผลการตัดสิน | `decision`, `rejection_kind` และ `reasons` |
| การตรวจทานครั้งถัดไป | `next_review`: หนึ่งเดือนหลังจากวันที่อ้างอิง หรือเร็วกว่านั้นหากหมุดหมายกำลังจะเข้าสู่ช่วงเวลา มีเฉพาะตัวอย่างที่ได้รับการยอมรับเท่านั้นที่มีรายการนี้ |

คีย์ระดับบนสุด `network_calls` จะเป็น `0`เสมอ ซึ่งเป็นค่าคงที่ ไม่ใช่การ
วัดค่า: การทดสอบป้องกันจะตรวจสอบว่าไม่มีเครื่องมือใดนำเข้าโมดูลเครือข่าย
และการเรียกใช้ไม่เปิดซ็อกเก็ต

### รวบรวมข้อมูลแบบอ่านอย่างเดียว

ใช้แหล่งข้อมูลแบบอ่านอย่างเดียว และระบุชื่อแหล่งข้อมูลไว้ใน `sources`:

- กำหนดการยุติการให้บริการโมเดลและนโยบายการยุติการให้บริการบน Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  และ
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- รายการโมเดลระดับภูมิภาค (Models - List, API 2024-10-01)ซึ่งรายงาน
  `lifecycleStatus` และ `deprecation.inference`วันที่ยุติการให้บริการ:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  คำสั่งค้นหาของ Azure CLI `az cognitiveservices model list --location <region>`
  อ่านข้อมูลเมตาของโมเดลระดับภูมิภาค ยังไม่ได้ตรวจสอบรูปแบบผลลัพธ์ของคำสั่งนี้สำหรับ
  เครื่องมือนี้ ดังนั้นให้คัดลอกค่าลงใน JSON ด้วยตนเอง และระบุคำสั่งเป็น
  แหล่งที่มา

ตามเอกสารอ้างอิงสิทธิ์ของ Learn การแสดงรายการโมเดลต้องมี
`Microsoft.CognitiveServices/locations/models/read` และการแสดงรายการการติดตั้งใช้งาน
ต้องมี `Microsoft.CognitiveServices/accounts/deployments/read`บทบาท
Reader ในตัวมีสิทธิ์ `*/read` บนระนาบควบคุม จึงครอบคลุมทั้งสองกรณี ข้อมูลนี้มาจาก
เอกสารประกอบ ไม่ได้เรียกใช้กับการสมัครใช้งานจริง

ห้ามใส่คีย์ โทเค็น ID ของผู้เช่าหรือการสมัครใช้งาน หรือปลายทางไว้ในไฟล์เหล่านี้
การทดสอบจะสแกนไฟล์ในโฟลเดอร์นี้เพื่อหา GUID พาธทรัพยากร Azure และ
ชื่อโฮสต์ปลายทาง โทเค็นแบบ bearer สตริงที่ดูคล้ายคีย์ และพาธโปรไฟล์ผู้ใช้
แต่ไม่สามารถสแกนไฟล์ของคุณเองได้

### ตรวจสอบการติดตั้งใช้งานที่ใช้ร่วมกัน (ผู้สอน)

การติดตั้งใช้งานที่ใช้ร่วมกันคือการติดตั้งใช้งานที่ชั้นเรียนเข้าถึงผ่านการเชื่อมต่อโครงการหรือ
เกตเวย์ ขั้นตอนเหล่านี้อ่านเฉพาะข้อมูลเมตาเท่านั้น:

1. อ่านชื่อโมเดล เวอร์ชัน และผู้เผยแพร่ของ deployment (`properties.model`),
   SKU ของ deployment (`sku.name`) และตัวเลือกการอัปเกรด (`properties.versionUpgradeOption`).
   เอกสารอ้างอิง Deployments - List (API 2024-10-01) อธิบายข้อมูลเหล่านี้ไว้ที่:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   ยังไม่ได้ตรวจสอบคำสั่ง Azure CLI สำหรับแสดงรายการ deployment ในที่นี้
2. เขียนรายการบัญชีหนึ่งรายการ `deployment_type` คือชื่อ SKU ให้ใส่
   เวอร์ชันที่คุณตรวจสอบไว้ใน `version` และเวอร์ชันที่ deployment ให้บริการอยู่ในขณะนี้
   ใน `resolved_version`; หากไม่ตรงกันจะถูกปฏิเสธ นโยบายการอัปเกรดต้องเป็น
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` และ
   `OnceCurrentVersionExpired` สามารถย้าย deployment ไปยังเวอร์ชันอื่นได้ และ
   deployment ที่ไม่ได้ระบุเวอร์ชันอย่างชัดเจนจะได้รับค่าเริ่มต้นที่อาจเปลี่ยนแปลงได้
3. ระบุรายการทรัพยากรที่ต้องพึ่งพาซึ่งซ่อนอยู่ (ตัวประเมิน โมเดลเครื่องมือ นิยามเอเจนต์
   เราเตอร์) เป็น `dependencies`.
4. เมื่อมีการเชื่อมต่อโปรเจกต์หรือเกตเวย์อยู่หน้าโมเดล ให้ตรวจสอบ
   ทั้งสองฝั่งและเวอร์ชันแบ็กเอนด์ที่ใช้งานจริง การเชื่อมต่อที่ใช้งานได้ไม่ได้หมายความว่าโมเดล
   ได้รับอนุมัติแล้ว
5. เรียกใช้ preflight อีกครั้งหลังจากเปลี่ยนเวอร์ชัน ภูมิภาค หรือ SKU หลังจากมี
   ประกาศจากผู้ให้บริการ และทุกเดือน

## การตรวจสอบ preflight ของ Foundry Local

### สิ่งที่ตรวจสอบ

การตรวจสอบทำงานตามลำดับต่อไปนี้ โดยใช้ Python และ SDK จากสภาพแวดล้อม
ตรวจสอบแค็ตตาล็อกจากไฟล์แค็ตตาล็อกที่บันทึกไว้สองไฟล์ และตรวจสอบ probe จากการรันจริง:

1. Python เป็นเวอร์ชัน 3.11 ถึง 3.14 ซึ่งเป็นช่วงที่ SDK เวอร์ชันที่ตรึงไว้รองรับ
2. ที่ติดตั้งไว้ `foundry-local-sdk` ตรงกับรุ่นที่ตรึงไว้ทุกประการ
3. alias อยู่ในแค็ตตาล็อก โดยจะไม่ใช้โมเดลอื่นแทน
4. alias และตัวแปร CPU ของ alias มาจากแหล่ง `Public` และมีสัญญาอนุญาตแบบ
   `apache-2.0` หรือ `MIT` และตัวแปร CPU ระบุขนาดดาวน์โหลด โดย
   จะรายงานขนาดให้ผู้เรียนเห็นก่อนดาวน์โหลด
5. บทเรียนเอเจนต์ต้องมีแฟล็กการเรียกใช้เครื่องมือในแค็ตตาล็อกเป็น true หากแฟล็กเป็น false
   หรือแค็ตตาล็อกไม่ได้รายงานแฟล็กนี้ จะถือว่าไม่เข้าเกณฑ์ทั้งสองกรณี
6. probe ผ่าน โมเดลจะได้รับการยอมรับจากสิ่งที่ทำได้ ไม่ใช่จากแฟล็ก: โมเดล
   อาจรายงานแฟล็กเป็น true แต่ยังไม่ผ่านการเรียกใช้เครื่องมือครบวงจร บทเรียนแชต
   ต้องการคำตอบสั้นๆ ส่วนบทเรียนเอเจนต์ต้องเรียกใช้เครื่องมือครบวงจร

หากไม่มี `--live` จะไม่มีการรัน probe ดังนั้นผลที่ดีที่สุดคือ NOT EXECUTED
(`probe_not_run`หรือ `sdk_not_installed` เมื่อไม่มี SDK)มีเพียง
probe ที่ผ่านเท่านั้นที่ได้ผล ACCEPTED การปฏิเสธมีลำดับความสำคัญเหนือเหตุผล NOT EXECUTED เสมอ และ
จะแสดงทั้งสองรายการ

หากไม่พบ alias จะถือว่าถูกปฏิเสธในที่นี้ ในบทเรียน ให้ค้นหา alias ในโค้ด
ขณะรันและข้ามพร้อมข้อความที่ชัดเจน โดยห้ามใช้โมเดลอื่นแทน

### บันทึกแค็ตตาล็อก

เครื่องมืออ่านแค็ตตาล็อกจากไฟล์สองไฟล์ที่บันทึกจาก Foundry Local CLI:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

การเรียกใช้ CLI นั้นครั้งแรกจะเริ่มบริการ Foundry Local และอาจดาวน์โหลด
execution provider โดย preflight จะไม่เรียกใช้ CLI เลย Windows PowerShell 5.1
เขียนเป็น UTF-16 เมื่อคุณเปลี่ยนทิศทางเอาต์พุตด้วย `>`; เครื่องมืออ่านเฉพาะ UTF-8 และรายงาน
`catalog_unreadable` แทนการคาดเดา

### เรียกใช้งาน

บทเรียนเอเจนต์ที่ใช้ alias ซึ่งแฟล็กในแค็ตตาล็อกเป็น false:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen3-embedding-0.6b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen3-embedding-0.6b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen3-embedding-0.6b-generic-cpu:1, download 495 MB, licence apache-2.0, tool flag False
  - tool_flag_false: the catalog says this alias does not support tool calling
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: REJECTED
```

วันที่ตรวจสอบคือวันที่ปัจจุบันตาม UTC เครื่องนี้ไม่มี Foundry Local ดังนั้น
จึงแสดงการปฏิเสธไว้ข้างเหตุผล NOT EXECUTED ส่วน alias ที่ผ่าน
การตรวจสอบแค็ตตาล็อกทั้งหมดบนเครื่องที่ไม่มี Foundry Local จะได้ผล NOT EXECUTED ซึ่ง
ไม่ถือว่าล้มเหลวและไม่มีการดาวน์โหลด:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python และ SDK

| Python | SDK ที่ติดตั้ง | ผลลัพธ์ |
|---|---|---|
| 3.11 ถึง 3.14 | `foundry-local-sdk` 2.4.1 | ตรวจสอบแค็ตตาล็อกต่อ |
| 3.11 ถึง 3.14 | เวอร์ชันอื่นใด | REJECTED, `sdk_outside_pin`. |
| 3.11 ถึง 3.14 | ไม่มี | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 ขึ้นไป หรือต่ำกว่า 3.11 | ค่าใดก็ได้ | REJECTED, `python_version_unsupported`. |

ตรึงเวอร์ชัน SDK ใน requirements ของบทเรียนดังนี้:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

wheel เวอร์ชัน 2.4.1 และ 2.5.0 ประกาศ `Requires-Python: <3.15,>=3.11`หากไม่มี marker
pip บน Python 3.15 จะเลือกเวอร์ชันเก่าในสาย 1.2.x โดยไม่แจ้งเตือน (เคยพบ
เวอร์ชัน 1.2.4) แทนที่จะล้มเหลว เมื่อมี marker นี้ pip จะแจ้งข้อผิดพลาดอย่างชัดเจน ห้ามเรียกใช้
`pip install foundry-local`: ชื่อนี้เป็นแพ็กเกจ placeholder ของบุคคลที่สามที่ไม่เกี่ยวข้อง
ติดตั้งจากแหล่งแพ็กเกจที่องค์กรของคุณอนุมัติ preflight มีข้อกำหนด
เข้มงวดกว่า `==`ของ pip: เวอร์ชันก่อนเผยแพร่ เวอร์ชันหลังเผยแพร่ หรือเวอร์ชัน local เช่น
`2.4.1+cpu` จะ `sdk_outside_pin`.

การทดสอบเบื้องต้นที่บันทึกไว้เมื่อเลือกเวอร์ชันที่ตรึง แสดงให้เห็นว่าโฟลว์เครื่องมือสภาพอากาศ
อย่างเป็นทางการตอบได้ถูกต้องด้วย `qwen2.5-0.5b` บน SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
และ 2.4.1 แต่ SDK 2.5.0 ปฏิเสธ ให้รัน probe จริงก่อนเปลี่ยน
เวอร์ชันที่ตรึงไว้

### probe แบบรันจริง

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

เมื่อใช้ `--live` โดยไม่มีไฟล์แค็ตตาล็อก รายการ alias และตัวแปรจะมาจาก
SDK ที่ติดตั้งไว้ หากมีไฟล์แค็ตตาล็อกทั้งสองไฟล์ จะใช้ข้อมูลแค็ตตาล็อกจากไฟล์ และใช้ SDK
สำหรับ probe เท่านั้น `--cache-dir` กำหนดให้ SDK ใช้แคชโมเดล

- ตัวแปรต้องอยู่ในแคช local แล้ว ตัวแปรที่ไม่มีในแคชจะ
  ถูกข้าม (NOT EXECUTED, `probe_skipped`) และจะไม่ถูกดาวน์โหลด
- บทเรียนแชตผ่านเมื่อได้รับคำตอบความยาว 1 ถึง 40 คำ
- บทเรียนเอเจนต์ผ่านเมื่อเรียกใช้เครื่องมือแบบอ่านอย่างเดียวครบวงจร
  `lookup_course_topic`: โมเดลต้องเรียกใช้เครื่องมือโดยใช้ชื่อที่ถูกต้องและ
  อาร์กิวเมนต์ที่ถูกต้อง การค้นหาต้องพบหัวข้อ และคำตอบสุดท้ายต้อง
  ใช้ผลลัพธ์นั้น
- ข้อความข้อผิดพลาดของ probe จะถูกตัดให้เหลือ 500 อักขระ และอาจมีพาธ local ดังนั้น
  ควรอ่านก่อนแชร์
- preflight จะไม่เรียกฟังก์ชัน SDK ที่ดาวน์โหลดโมเดลหรือ
  execution provider ลงทะเบียนโมเดล หรือเริ่มเว็บเซอร์วิส การทดสอบจะล้มเหลวหาก
  ชื่อใดชื่อหนึ่งเหล่านั้นปรากฏในโค้ด
- ยังไม่ได้รันเส้นทางการทำงานจริงกับ SDK จริง ดูท้ายไฟล์นี้

### วงจรชีวิตของโมเดล local

ไม่พบนโยบายวงจรชีวิตหรือการเลิกใช้งานของ Foundry Local ให้บันทึกว่า "ไม่พบ
ประกาศ" พร้อมวันที่และแหล่งข้อมูลที่ตรวจสอบไว้ใน pull request และ
ตรวจสอบอีกครั้งก่อนเผยแพร่และทุกเดือน preflight ไม่สามารถดำเนินการนี้
แทนคุณได้ โดยตรวจพบได้เพียงว่า alias ออกจากแค็ตตาล็อกแล้ว (`alias_missing`).

alias แบบ `phi-3` จะเพิ่มคำเตือน `older_family`: ควรเลือกใช้ตระกูลที่ใหม่กว่าใน
ตัวอย่างใหม่ นี่เป็นเพียงแนวทางให้เลือกใช้รุ่นที่ใหม่กว่า ไม่ใช่ประกาศเลิกใช้งาน และคำเตือน
จะไม่เปลี่ยนผลการตัดสิน

## กฎและการทดสอบ

ทุกกฎ เหตุผล NOT EXECUTED และคำเตือน มีการทดสอบชื่อ `test_` รวมกับ
โค้ดของรายการนั้น การทดสอบป้องกันใน `tests/test_guards.py` จะล้มเหลวเมื่อตารางเหล่านี้กับ
โค้ดไม่ตรงกัน

### กฎวงจรชีวิต

| กฎ | ประเภท | ความหมาย | การทดสอบ |
|---|---|---|---|
| `inventory_incomplete` | ยังไม่ยืนยัน | ไม่มีพาธตัวอย่าง โมเดล ตำแหน่งที่ตั้ง หรือประเภท deployment | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | ยังไม่ยืนยัน | เวอร์ชันว่างเปล่าหรือเป็น latest, default หรือ auto แทนที่จะเป็นเวอร์ชันที่ตรวจสอบอย่างเจาะจง | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | ตัดออก | deployment ใช้เวอร์ชันที่ต่างจากเวอร์ชันที่ตรวจสอบ | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | ตัดออก | นโยบายการอัปเกรดสามารถย้าย deployment ไปยังเวอร์ชันอื่นได้ | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | ยังไม่ยืนยัน | ไม่มีการบันทึกนโยบายการอัปเกรด | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | ยังไม่ยืนยัน | ไม่มีระเบียนวงจรชีวิตสำหรับโมเดลและเวอร์ชันนี้ | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | ยังไม่ยืนยัน | ระเบียนครอบคลุมตำแหน่งที่ตั้งอื่น จึงไม่มีหลักฐานสำหรับตำแหน่งนี้ | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | ยังไม่ยืนยัน | ระเบียนครอบคลุม deployment ประเภทอื่น จึงไม่มีหลักฐานสำหรับประเภทนี้ | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | ยังไม่ยืนยัน | ระเบียนสองรายการสำหรับชุดค่าเดียวกันมีสถานะหรือวันที่ไม่ตรงกัน | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | ตัดออก | สถานะเป็นรุ่นตัวอย่าง | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | ตัดออก | สถานะเป็นรุ่นเก่า | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | ตัดออก | สถานะอยู่ระหว่างประกาศเลิกใช้ ประกาศเลิกใช้แล้ว หรือเลิกใช้งานแล้ว | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | ยังไม่ยืนยัน | สถานะไม่ใช่สถานะที่พร้อมใช้งานทั่วไป และไม่ใช่สถานะที่ preflight รู้จัก (เช่น Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | ยังไม่ยืนยัน | ไม่มีวันที่ประกาศเลิกใช้ หรือค่าที่ระบุไม่ใช่วันที่ | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | ยังไม่ยืนยัน | ไม่มีวันที่เลิกใช้งาน หรือค่าที่ระบุไม่ใช่วันที่ | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | ตัดออก | วันที่ประกาศเลิกใช้ตรงกับหรือก่อนวันตัดเกณฑ์ (ยังไม่ยืนยันเมื่อวันที่เป็นขอบเขตล่าง). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | ตัดออก | วันที่เลิกใช้งานตรงกับหรือก่อนวันตัดเกณฑ์ (ยังไม่ยืนยันเมื่อวันที่เป็นขอบเขตล่าง). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | ยังไม่ยืนยัน | ขอบเขตล่างใช้ได้เฉพาะกับ public cloud และโมเดลที่ไม่ได้ปรับแต่งเพิ่มเติมเท่านั้น | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | ยังไม่ยืนยัน | เหตุการณ์สำคัญไม่มีข้อความหลักฐานที่ระบุแหล่งที่มาของวันที่ | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | ยังไม่ยืนยัน | ระเบียนไม่ได้ระบุแหล่งข้อมูล | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | ยังไม่ยืนยัน | ไม่มีวันที่ตรวจสอบตาม UTC ค่าที่ระบุไม่ใช่วันที่ หรือวันที่ดังกล่าวอยู่หลังวันที่อ้างอิง | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | ยังไม่ยืนยัน | วันที่ตรวจสอบเก่ากว่าวันที่อ้างอิงมากกว่าหนึ่งเดือนตามปฏิทิน | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | ตัดออก หรือยังไม่ยืนยันเมื่อทรัพยากรที่ต้องพึ่งพาเป็น | ทรัพยากรที่ต้องพึ่งพาซึ่งซ่อนอยู่ (ตัวประเมิน โมเดลเครื่องมือ นิยามเอเจนต์ เราเตอร์) ไม่ผ่านกฎเดียวกัน | `LifecycleRuleTests.test_ineligible_dependency` |

### วงจรชีวิต: NOT EXECUTED

| เหตุผล | ประเภท | ความหมาย | การทดสอบ |
|---|---|---|---|
| `no_inventory` | ไม่ได้ดำเนินการ | บัญชีไม่มีตัวอย่างที่จัดส่ง จึงไม่มีสิ่งที่ต้องตรวจสอบ | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | ไม่ได้ดำเนินการ | ไม่มีระเบียนวงจรชีวิต จึงไม่สามารถแสดงหลักฐานได้ | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | ไม่ได้ดำเนินการ | ข้อมูลวงจรชีวิตถูกส่งออกโดยไม่ได้ลงชื่อเข้าใช้ จึงไม่ถือเป็นหลักฐาน | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | ไม่ได้ดำเนินการ | ไม่มีไฟล์ข้อมูล ไฟล์ไม่ใช่ JSON แบบ UTF-8 หรือมีโครงสร้างไม่ถูกต้อง | `LifecycleNotExecutedTests.test_data_unreadable` |

### กฎของ Foundry Local

| กฎ | ประเภท | ความหมาย | การทดสอบ |
|---|---|---|---|
| `python_version_unsupported` | ปฏิเสธ | Python อยู่นอกช่วง 3.11 ถึง 3.14 ที่ SDK เวอร์ชันที่ตรึงไว้รองรับ | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | ปฏิเสธ | foundry-local-sdk ที่ติดตั้งไม่ตรงกับรุ่นที่ตรึงไว้ทุกประการ | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | ปฏิเสธ | alias ไม่อยู่ในแค็ตตาล็อก โดยจะไม่ใช้โมเดลอื่นแทน | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | ปฏิเสธ | ระเบียน alias หรือตัวแปร CPU ของ alias ไม่ได้มาจากแหล่ง Public | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | ปฏิเสธ | ไม่มีสัญญาอนุญาต หรือไม่ใช่ apache-2.0 หรือ MIT | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | ปฏิเสธ | alias ไม่มีตัวแปร CPU | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | ปฏิเสธ | ตัวแปร CPU ไม่ได้ระบุขนาดดาวน์โหลด | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | ปฏิเสธ | บทเรียนสำหรับเอเจนต์ต้องเรียกใช้เครื่องมือ แต่แฟล็กในแค็ตตาล็อกเป็น false | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | ปฏิเสธ | บทเรียนสำหรับเอเจนต์ต้องเรียกใช้เครื่องมือ แต่ไม่มีแฟล็กในแค็ตตาล็อก | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | ปฏิเสธ | มีการเรียกใช้การทดสอบตรวจสอบแล้ว แต่โมเดลไม่ผ่าน ไม่ว่าแฟล็กจะระบุว่าอย่างไรก็ตาม | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: ไม่ได้ดำเนินการ

| เหตุผล | ประเภท | ความหมาย | การทดสอบ |
|---|---|---|---|
| `sdk_not_installed` | ไม่ได้ดำเนินการ | ไม่ได้ติดตั้ง foundry-local-sdk จึงไม่มี Foundry Local อยู่ที่นี่ | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | ไม่ได้ดำเนินการ | ไม่ได้ระบุข้อมูลแค็ตตาล็อก ส่งไฟล์แค็ตตาล็อกทั้งสองไฟล์ หรือใช้ --live | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | ไม่ได้ดำเนินการ | ไฟล์แค็ตตาล็อกหายไป ไม่ใช่ JSON ที่เข้ารหัส UTF-8 หรือมีโครงสร้างไม่ถูกต้อง | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | ไม่ได้ดำเนินการ | ไม่ได้ร้องขอการทดสอบตรวจสอบแบบสด ส่ง --live พร้อมกับ variant ที่แคชไว้ | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | ไม่ได้ดำเนินการ | ไม่มี variant นี้ในแคชโมเดลภายในเครื่อง ขั้นตอนตรวจสอบก่อนดำเนินการนี้จะไม่ดาวน์โหลด | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | ไม่ได้ดำเนินการ | ไม่สามารถเปิดรันไทม์แบบสดได้ | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: คำเตือน

| คำเตือน | ประเภท | ความหมาย | การทดสอบ |
|---|---|---|---|
| `older_family` | คำเตือน | ตระกูล phi-3 เก่ากว่า ตัวอย่างใหม่ควรเลือกใช้ตระกูลที่ใหม่กว่า | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | คำเตือน | การทดสอบตรวจสอบเสร็จสิ้น แต่การปิด SDK ล้มเหลว | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## กรณีอื่น ๆ และการทดสอบ

| กรณี | การทดสอบ |
|---|---|
| ยอมรับทูเพิลที่เข้าเกณฑ์และมีหลักฐานยืนยัน หากทั้งสองหมุดหมายอยู่ในภายหลัง | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| ปฏิเสธหมุดหมายที่ตรงกับวันตัดยอด | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| ยอมรับขอบเขตล่างที่อยู่หลังวันตัดยอดหนึ่งวัน | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| ปฏิเสธตัวอย่างหากหมุดหมายใดหมุดหมายหนึ่งอยู่ภายในช่วงเวลา | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| จำกัดวันตัดยอดไว้ที่วันสุดท้ายของเดือน | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` เวอร์ชัน 2025-12-11 เลิกใช้งานในวันที่ 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` เวอร์ชัน 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| การเลิกใช้งานที่ระบุไว้เฉพาะในเชิงอรรถ | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| ฟิกซ์เจอร์การปฏิเสธแต่ละรายการกระตุ้นกฎของตัวเอง | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| ปฏิเสธตัวอย่างเมื่อเกรดเดอร์เลิกใช้งานแล้ว | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| การส่งออกที่ไม่ได้ยืนยันตัวตน: ไม่ได้ดำเนินการ | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| ผลลัพธ์วงจรชีวิตทุกแบบรายงานว่าไม่มีการเรียกเครือข่าย | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| ยอมรับบทเรียนแชตเมื่อผ่านการทดสอบตรวจสอบแล้วเท่านั้น | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| ยอมรับบทเรียนสำหรับเอเจนต์เมื่อการสื่อสารไปกลับกับเครื่องมือผ่านแล้วเท่านั้น | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| เครื่องที่ไม่มี Foundry Local จะไม่ได้ดำเนินการใด ๆ และไม่มีการเปิดอะไร | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| การเรียกใช้แบบสดจะไม่แตะต้อง variant ที่ยังไม่แคช | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## ฟิกซ์เจอร์

ฟิกซ์เจอร์ทั้งหมดเป็น JSON แบบออฟไลน์ที่มี `description`. ไม่มีรายการใดเก็บ tenant,
subscription, ชื่อ deployment, คีย์ หรือ endpoint

| ฟิกซ์เจอร์ | เนื้อหา |
|---|---|
| `lifecycle/records.json` | บันทึกวงจรชีวิต รายการ `gpt-5.2`, `gpt-4o-mini` และ `mistral-document-ai-2512` บันทึกเหล่านี้เก็บค่าที่อ่านจากรายการโมเดลระดับภูมิภาคและกำหนดการเลิกใช้งานเมื่อ 2026-12-11 (การ `gpt-5.2` เลิกใช้งานเป็นขอบเขตล่าง). บันทึกทุก `example-*` รายการเป็นข้อมูลสังเคราะห์ |
| `lifecycle/records_unauthenticated.json` | การส่งออกที่พยายามทำโดยไม่ได้ลงชื่อเข้าใช้ |
| `lifecycle/inventory_eligible.json` | ตัวอย่างสังเคราะห์ที่ได้รับการยอมรับเมื่อ 2026-12-11 |
| `lifecycle/inventory_regression.json` | ตัวอย่างทดสอบการถดถอยทั้งสามรายการ ซึ่งถูกปฏิเสธทั้งหมดเมื่อ 2026-12-11 |
| `lifecycle/inventory_rejections.json` | ตัวอย่างสังเคราะห์ที่แต่ละรายการกระตุ้นกฎหนึ่งข้อ |
| `lifecycle/inventory_empty.json` | ไม่มีตัวอย่าง: ไม่ได้ดำเนินการ |
| `foundry_local/aliases.json` | โครงสร้างของ `foundry model list -o json`: บันทึกเก้ารายการที่คัดลอกจากการส่งออกจริง และข้อมูลสังเคราะห์สามรายการ `example-*` สำหรับกฎเกี่ยวกับแหล่งที่มา ใบอนุญาต และขนาด |
| `foundry_local/variants.json` | โครงสร้างของ `foundry model list --variants -o json`, โดยแบ่งเป็นข้อมูลจริงและข้อมูลสังเคราะห์ในสัดส่วนเดียวกัน |
| `foundry_local/environments.json` | ชุดค่าผสมของ Python และ SDK ที่ระบุชื่อ รวมถึง Python 3.15 และ SDK เวอร์ชัน 2.5.0 และ 1.2.4 รายการเหล่านี้เป็นคำอธิบาย ไม่ใช่ตัวแปลภาษาจริง |
| `foundry_local/probe_results.json` | ผลการทดสอบตรวจสอบที่ใช้เป็นตัวจำลองการทดสอบ ความล้มเหลวทั้งสองรายการบันทึกมาจาก SDK 2.5.0 ส่วนรูปแบบที่ผ่านและไม่ได้แคชเป็นข้อมูลที่สร้างขึ้น |

พาธในบัญชีรายการเป็นเพียงตัวแทน ไม่ใช่ไฟล์ใน repository นี้
วันที่ในบันทึกจริงอ่านเมื่อ 2026-12-11 และจะล้าสมัย โปรดปรับปรุง
ข้อมูลเหล่านี้จากแหล่งที่มาก่อนนำไปใช้ประกอบการตัดสินใจใหม่

## สิ่งที่ยังไม่ได้ตรวจสอบ

- ยังไม่ได้เรียกใช้การทดสอบตรวจสอบ Foundry Local แบบสดกับ SDK จริง การทดสอบ
  จำลองการทำงานนี้ผ่าน SDK ปลอมเท่านั้น (`tests/_fake_sdk.py`).
- ยังไม่ได้ตรวจสอบว่าการเริ่มต้น SDK หรือการแสดงรายการแค็ตตาล็อกทำให้เกิด
  คำขอเครือข่ายหรือไม่ ให้ถือว่า `--live` อาจใช้เครือข่าย
- ยังไม่ได้ตรวจสอบวิธีที่แค็ตตาล็อก SDK เชื่อมโยงกับแหล่ง `Public` ข้อมูล ในการเรียกใช้ที่
  บันทึกไว้ครั้งหนึ่ง SDK แสดง alias 52 รายการ ขณะที่ CLI แสดง 53 รายการ โดยไม่มี
  `deepseek-r1-1.5b`. แค็ตตาล็อกแบบสดรายงาน alias ดังกล่าวเป็น `alias_missing` และการส่งออกจาก
  CLI เป็น `no_cpu_variant`. ทั้งคู่ปฏิเสธ
- ยังไม่ได้ตรวจสอบรูปแบบผลลัพธ์ของ `az cognitiveservices model list` และของคำสั่งที่
  แสดงรายการ deployment
- ความล้มเหลวที่บันทึกไว้ใช้ SDK 2.5.0 ไม่ใช่เวอร์ชัน 2.4.1 ที่ตรึงไว้ การทดสอบ
  `lookup_course_topic` ตรวจสอบยังไม่ได้เรียกใช้กับเวอร์ชัน 2.4.1
- สมมติว่าใช้ variant ของ CPU หนึ่งรายการต่อ alias โดยใช้รายการแรกที่แสดง
- เวลาและวันที่ที่ไม่มีเขตเวลาระบุจะถือว่าเป็น UTC
- การทดสอบ guard เป็นเพียงตัวเตือนเมื่อเกิดปัญหา ไม่ใช่ข้อพิสูจน์ โดยตรวจดู imports และชื่อ และ
  ไม่สามารถยืนยันได้ว่าไม่มีเส้นทางโค้ดใดเรียกใช้เครือข่าย
- ทดสอบบน Windows เท่านั้น โดยใช้ Python 3.10 ถึง 3.15.2 กรณี Python 3.15
  ของขั้นตอนตรวจสอบก่อนดำเนินการของ Foundry Local ตรวจด้วยสภาพแวดล้อมที่อธิบายไว้
  ไม่ใช่ด้วย SDK บนตัวแปลภาษา 3.15 จริง เนื่องจาก SDK เวอร์ชันที่ตรึงไว้ไม่
  รองรับ 3.15

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->