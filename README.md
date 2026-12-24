# 🧠 EEG Emotion Recognition System

**ระบบจำแนกอารมณ์จากคลื่นสมองด้วยเซนเซอร์ TGAM และ Machine Learning**

โปรเจกต์นี้มีวัตถุประสงค์เพื่อพัฒนาระบบต้นแบบสำหรับจำแนกสภาวะอารมณ์จากสัญญาณคลื่นสมอง EEG โดยใช้เซนเซอร์ TGAM (ThinkGear ASIC Module) ร่วมกับเทคนิค Machine Learning เพื่อวิเคราะห์และจำแนกข้อมูลออกเป็น 2 กลุ่ม ได้แก่ Positive และ Negative

ระบบพัฒนาด้วยภาษา Python มีส่วนประกอบหลัก ได้แก่ การเก็บข้อมูล EEG การประมวลผลสัญญาณ การฝึกโมเดล การประเมินประสิทธิภาพ การทำนายแบบ Real-time และ Dashboard สำหรับแสดงผล

---

## 📌 Project Overview

### วัตถุประสงค์

1. พัฒนาระบบเก็บข้อมูลคลื่นสมอง EEG จากเซนเซอร์ TGAM
2. สร้าง Dataset สำหรับใช้ในการฝึกและทดสอบโมเดล
3. ประมวลผลและสกัดคุณลักษณะ (Feature Extraction) จากสัญญาณ EEG
4. พัฒนาโมเดล Machine Learning สำหรับจำแนกอารมณ์
5. ประเมินประสิทธิภาพด้วยวิธี Cross-subject Evaluation
6. พัฒนาระบบทำนายอารมณ์แบบ Real-time
7. นำระบบไปติดตั้งและทดสอบบน Raspberry Pi 4

### เทคโนโลยีที่ใช้

| เทคโนโลยี | หน้าที่ |
|---|---|
| Python | ภาษาหลักในการพัฒนา |
| NumPy | ประมวลผลข้อมูลตัวเลข |
| Pandas | จัดการ Dataset |
| SciPy | ประมวลผลสัญญาณ EEG |
| Scikit-learn | ฝึกและประเมินโมเดล Machine Learning |
| Joblib | บันทึกและโหลดโมเดล |
| Flask | พัฒนา Dashboard และ API |
| PySerial | รับข้อมูลจาก Serial Port |
| VS Code | เครื่องมือพัฒนา |
| Git & GitHub | จัดเก็บและควบคุมเวอร์ชันโค้ด |
| Raspberry Pi 4 | อุปกรณ์สำหรับรันระบบต้นแบบ |
| TGAM | เซนเซอร์สำหรับรับสัญญาณ EEG |

---

## 🗺️ Development Roadmap

การพัฒนาแบ่งออกเป็น 6 เฟส โดยดำเนินการบนคอมพิวเตอร์ให้เสร็จสิ้นตั้งแต่เฟส 1–5 ก่อน จากนั้นจึงย้ายระบบไปยัง Raspberry Pi 4 ในเฟส 6

| เฟส | รายละเอียด | สถานที่ดำเนินการ |
|---|---|---|
| Phase 1 | เตรียมเครื่องมือและ Environment | Computer |
| Phase 2 | สร้างโครงสร้างโปรเจกต์และไฟล์ | Computer |
| Phase 3 | เก็บและจัดเตรียม Dataset | Computer |
| Phase 4 | Train Model และประเมินผล | Computer |
| Phase 5 | อัปโหลดโปรเจกต์ขึ้น GitHub | Computer |
| Phase 6 | ติดตั้งบน Raspberry Pi 4 และทดสอบจริง | Raspberry Pi 4 |

---

# ⚙️ Phase 1: เตรียมเครื่องและเครื่องมือ

## 1.1 โปรแกรมที่ต้องติดตั้ง

ก่อนเริ่มพัฒนา ให้ติดตั้งโปรแกรมดังต่อไปนี้

- Python 3.10–3.12
- Visual Studio Code
- Git for Windows
- VS Code Extension: Python (Microsoft)
- GitLens (ไม่บังคับ)
- Remote - SSH (เตรียมไว้สำหรับ Phase 6)

ตรวจสอบ Python ผ่าน PowerShell

```powershell
python --version
```

## 1.2 สร้างโฟลเดอร์โปรเจกต์

ตัวอย่างตำแหน่งจัดเก็บ

```powershell
D:\projects\eeg_emotion
```

เปิดโฟลเดอร์ผ่าน VS Code โดยเลือก

`File → Open Folder → eeg_emotion`

## 1.3 สร้าง Virtual Environment

เปิด Terminal ใน VS Code และรันคำสั่ง

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

ติดตั้งไลบรารีที่จำเป็น

```powershell
pip install numpy pandas scipy scikit-learn joblib flask requests pyserial
```

## 1.4 เลือก Python Interpreter

กด `Ctrl + Shift + P`

เลือกคำสั่ง

`Python: Select Interpreter`

จากนั้นเลือก

```text
.venv\Scripts\python.exe
```

> หาก PowerShell ไม่อนุญาตให้เปิดใช้งาน Activate.ps1 สามารถตั้งค่า Execution Policy สำหรับผู้ใช้ปัจจุบันได้ด้วยคำสั่ง

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

---

# 📁 Phase 2: สร้างโครงสร้างโปรเจกต์

สร้างไฟล์และโฟลเดอร์ตามโครงสร้างต่อไปนี้

```text
eeg_emotion/
│
├── .gitignore
├── requirements.txt
│
├── collect_eeg.py
├── features.py
├── train_eval.py
├── realtime_infer.py
├── dashboard_app.py
│
├── data/
│   └── (EEG Dataset CSV)
│
└── artifacts/
    └── (Trained Model and Scaler)
```

### หน้าที่ของไฟล์หลัก

| ไฟล์ | รายละเอียด |
|---|---|
| collect_eeg.py | เก็บข้อมูล EEG และสร้าง Dataset |
| features.py | ประมวลผลและสกัด Features |
| train_eval.py | ฝึกโมเดลและประเมินประสิทธิภาพ |
| realtime_infer.py | ทำนายผลแบบ Real-time |
| dashboard_app.py | เว็บ Dashboard และ API |
| requirements.txt | รายการไลบรารีที่ใช้ |
| .gitignore | กำหนดไฟล์ที่ไม่ต้องการอัปโหลด |
| data/ | จัดเก็บ Dataset |
| artifacts/ | จัดเก็บโมเดลที่ผ่านการฝึก |

## 2.1 สร้าง requirements.txt

บันทึกเวอร์ชันไลบรารีที่ติดตั้งใน Environment

```powershell
pip freeze > requirements.txt
```

## 2.2 ตั้งค่า .gitignore

สร้างไฟล์ `.gitignore` และเพิ่มเนื้อหาดังนี้

```gitignore
# Python
__pycache__/
*.py[cod]

# Virtual Environment
.venv/
venv/

# Dataset
data/*.csv
data/*.npy

# Temporary files
*.log
.DS_Store

# IDE
.vscode/
```

**หมายเหตุ:** ไม่ Ignore โฟลเดอร์ `artifacts/` เพื่อให้สามารถอัปโหลดโมเดลที่ผ่านการฝึกขึ้น GitHub ได้

---

# 📊 Phase 3: เก็บ Dataset

การเก็บข้อมูลแบ่งออกเป็น 2 ขั้นตอน ได้แก่ การทดสอบระบบด้วย Mock Data และการเก็บข้อมูล EEG จริงจากเซนเซอร์ TGAM

## 3.1 ทดสอบระบบด้วย Mock Data

ก่อนเชื่อมต่อเซนเซอร์จริง ให้ทดสอบ Pipeline ด้วยข้อมูลจำลองก่อน

รันคำสั่งใน PowerShell

```powershell
python collect_eeg.py --subject sub01 --emotion Positive --trial 1 --duration 30 --mock

python collect_eeg.py --subject sub01 --emotion Negative --trial 1 --duration 30 --mock

python collect_eeg.py --subject sub02 --emotion Positive --trial 1 --duration 20 --mock

python collect_eeg.py --subject sub02 --emotion Negative --trial 1 --duration 20 --mock
```

### ตรวจสอบ Dataset

เปิดไฟล์ CSV ในโฟลเดอร์ `data/` และตรวจสอบว่ามีคอลัมน์ดังนี้

```text
timestamp
subject_id
emotion
trial_id
raw_eeg
```

จำนวนข้อมูลที่คาดหวังโดยประมาณคำนวณจาก

```text
จำนวนข้อมูล = ระยะเวลา (วินาที) × Sampling Rate
```

ตัวอย่าง หาก Sampling Rate เท่ากับ 512 Hz และเก็บข้อมูล 30 วินาที จะได้ประมาณ 15,360 Samples

> Mock Data ใช้สำหรับตรวจสอบการทำงานของระบบเท่านั้น ไม่ควรนำไปใช้เป็นข้อมูล EEG จริงในการรายงานประสิทธิภาพของโมเดล

## 3.2 เก็บข้อมูล EEG จริง

หลังจากทดสอบ Pipeline ผ่านแล้ว ให้เก็บข้อมูลจริงจาก TGAM โดยสามารถรับข้อมูลผ่าน Serial หรือ Bluetooth บนคอมพิวเตอร์ก่อน จากนั้นนำไฟล์ CSV มาเก็บไว้ในโฟลเดอร์ `data/`

### การแบ่งผู้ทดลอง

| ผู้ทดลอง | บทบาท | การใช้งาน |
|---|---|---|
| sub01 | Training Subject | ใช้ฝึกโมเดล |
| sub02 | Testing Subject | ใช้ทดสอบโมเดล |

### แนวทางการเก็บข้อมูล

**Subject 01 — Training**

- เก็บข้อมูล Positive และ Negative
- แต่ละเซตใช้เวลาประมาณ 60–90 วินาที
- เก็บ 4–6 เซตต่อคลาส
- พักระหว่างเซต 30–60 วินาที
- ช่วงพักไม่ต้องกำหนด Label

**Subject 02 — Testing**

- เก็บข้อมูล Positive และ Negative
- แต่ละเซตใช้เวลาประมาณ 45–60 วินาที
- เก็บ 3–4 เซตต่อคลาส
- แยกข้อมูลจากชุด Training อย่างชัดเจน

### การตั้งชื่อไฟล์

ตั้งชื่อไฟล์ให้สอดคล้องกับ Subject ID ที่ใช้ในโปรแกรม

```text
data/
├── sub01_positive_01.csv
├── sub01_negative_01.csv
├── sub01_positive_02.csv
├── sub01_negative_02.csv
│
├── sub02_positive_01.csv
├── sub02_negative_01.csv
├── sub02_positive_02.csv
└── sub02_negative_02.csv
```

> ควรตรวจสอบรูปแบบชื่อไฟล์และรูปแบบข้อมูลให้ตรงกับเงื่อนไขที่กำหนดไว้ใน train_eval.py

---

# 🤖 Phase 4: Train Model และประเมินผล

หลังจากเตรียม Dataset เรียบร้อยแล้ว ให้เริ่มฝึกโมเดล Machine Learning

## 4.1 Train และ Cross-subject Evaluation

กำหนดให้

- Training Subject: sub01
- Testing Subject: sub02
- Sampling Rate: 512 Hz

รันคำสั่ง

```powershell
python train_eval.py --data-dir data --train-subject sub01 --test-subject sub02 --fs 512 --out-dir artifacts
```

ระบบจะนำข้อมูลจาก sub01 มาใช้ฝึกโมเดล และนำข้อมูลจาก sub02 มาใช้ทดสอบ เพื่อประเมินความสามารถในการจำแนกอารมณ์ระหว่างบุคคลที่แตกต่างกัน

## 4.2 ตัวชี้วัดประสิทธิภาพ

หลังจาก Train Model ให้บันทึกผลการประเมินดังต่อไปนี้

| Metric | รายละเอียด |
|---|---|
| Accuracy | ความถูกต้องโดยรวม |
| Precision | ความแม่นยำในการทำนายคลาส |
| Recall | ความสามารถในการตรวจจับคลาส |
| F1-score | ค่าเฉลี่ยเชิงสมดุลระหว่าง Precision และ Recall |
| Confusion Matrix | ตารางแสดงผลการจำแนกถูกและผิด |

**หลักฐานที่ต้องเก็บ**

- ภาพผลลัพธ์จาก Terminal
- ค่า Accuracy
- ค่า Precision
- ค่า Recall
- ค่า F1-score
- Confusion Matrix

## 4.3 ตรวจสอบเวอร์ชันไลบรารี

บันทึกเวอร์ชันของแพ็กเกจสำคัญ เพื่อใช้เปรียบเทียบกับ Environment บน Raspberry Pi 4

```powershell
python -c "import sklearn, numpy, joblib; print(sklearn.__version__, numpy.__version__, joblib.__version__)"
```

## 4.4 ทดสอบ Dashboard และ Real-time Inference

ก่อนย้ายระบบไป Raspberry Pi 4 ให้ทดสอบการทำงานบนคอมพิวเตอร์ให้เรียบร้อย

**Terminal A: เปิด Dashboard**

```powershell
python dashboard_app.py
```

เปิด Browser ที่

http://127.0.0.1:5000

**Terminal B: เปิดระบบ Real-time Inference**

```powershell
python realtime_infer.py --model artifacts/eeg_model.joblib --user-id friend_a --dashboard-url http://127.0.0.1:5000/api/update --mock
```

ตรวจสอบว่า Dashboard สามารถรับข้อมูลและแสดงผลการทำนายได้อย่างถูกต้อง

---

# 🐙 Phase 5: Upload Project to GitHub

เมื่อระบบผ่านการทดสอบบนคอมพิวเตอร์แล้ว ให้อัปโหลด Source Code และ Model ขึ้น GitHub

## 5.1 ตรวจสอบไฟล์ก่อน Upload

```powershell
git status
```

ตรวจสอบว่าไม่มีไฟล์ที่ไม่ต้องการอัปโหลด เช่น

- Virtual Environment
- Dataset ส่วนบุคคล
- ไฟล์ชั่วคราว
- ข้อมูลส่วนตัวหรือข้อมูลลับ

## 5.2 เริ่มต้น Git Repository

```powershell
git init
git branch -M main
git add .
git commit -m "Complete EEG training pipeline, dashboard, and model artifacts"
```

## 5.3 เชื่อมต่อ GitHub Repository

สร้าง Repository ใหม่บน GitHub จากนั้นเชื่อมต่อด้วยคำสั่ง

```powershell
git remote add origin https://github.com/<USER>/<REPO>.git
git push -u origin main
```

เปลี่ยน `<USER>` และ `<REPO>` ให้ตรงกับบัญชีและชื่อ Repository ของตนเอง

## 5.4 สำรอง Dataset

เนื่องจากไฟล์ CSV ในโฟลเดอร์ `data/` ถูกกำหนดไว้ใน `.gitignore` จึงไม่ถูกอัปโหลดขึ้น GitHub

ให้สำรอง Dataset แยกไว้ใน

- Google Drive
- ZIP Archive
- External Storage

เพื่อใช้ในการ Train Model ซ้ำบน Raspberry Pi 4 หากจำเป็น

---

# 🍓 Phase 6: Raspberry Pi 4 Deployment

หลังจากพัฒนาและทดสอบระบบบนคอมพิวเตอร์เสร็จแล้ว จึงย้ายโปรเจกต์ไปยัง Raspberry Pi 4

## 6.1 Clone Repository

เปิด Terminal บน Raspberry Pi 4

```bash
git clone https://github.com/<USER>/<REPO>.git
cd <REPO>
```

## 6.2 สร้าง Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

ติดตั้ง Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

> ควรตรวจสอบความเข้ากันได้ของเวอร์ชัน Python และแพ็กเกจบน Raspberry Pi 4 โดยเฉพาะ NumPy, SciPy และ Scikit-learn

## 6.3 ตรวจสอบการโหลดโมเดล

ทดสอบว่า Raspberry Pi 4 สามารถโหลดโมเดลที่อัปโหลดมาจาก GitHub ได้หรือไม่

```bash
python -c "import joblib; model = joblib.load('artifacts/eeg_model.joblib'); print('Model loaded successfully')"
```

หากโหลดโมเดลได้ ให้ดำเนินการขั้นตอนต่อไป

หากไม่สามารถโหลดโมเดลได้ ให้ตรวจสอบเวอร์ชันไลบรารีก่อน หากจำเป็นให้ส่ง Dataset จากคอมพิวเตอร์ไปยัง Raspberry Pi 4 ผ่าน SCP

ตัวอย่าง

```bash
scp -r data/ <USER>@<PI_IP>:~/eeg_emotion/
```

จากนั้น Train Model ใหม่

```bash
python train_eval.py --data-dir data --train-subject sub01 --test-subject sub02 --fs 512 --out-dir artifacts
```

## 6.4 เชื่อมต่อ TGAM ผ่าน Bluetooth

เชื่อมต่อเซนเซอร์ TGAM กับ Raspberry Pi 4 ผ่าน Bluetooth Serial โดยใช้ RFCOMM

ตัวอย่างคำสั่ง

```bash
sudo rfcomm bind 0 <DEVICE_MAC_ADDRESS>
```

ตรวจสอบอุปกรณ์ Serial

```bash
ls -l /dev/rfcomm*
```

จากนั้นปรับส่วนรับข้อมูลใน `realtime_infer.py` ให้รับสตรีม EEG จริงจาก TGAM แทนการใช้ Mock Data

**หมายเหตุ:** ต้องกำหนด Serial Port, Baud Rate และรูปแบบการถอดรหัสแพ็กเกจให้ตรงกับการเชื่อมต่อ TGAM ที่ใช้งานจริง

## 6.5 ทดสอบระบบจริง

หลังจากเชื่อมต่อ TGAM เรียบร้อยแล้ว ให้ดำเนินการดังนี้

1. เปิดระบบ Dashboard บน Raspberry Pi 4
2. เริ่มรับข้อมูล EEG จาก TGAM
3. ส่งข้อมูลเข้าสู่ระบบ Feature Extraction
4. นำ Features เข้าโมเดล Machine Learning
5. แสดงผลการจำแนกอารมณ์แบบ Real-time
6. ตรวจสอบการรับส่งข้อมูลระหว่าง TGAM, Raspberry Pi 4 และ Dashboard
7. บันทึกวิดีโอสาธิตการทำงานของระบบ

---

# 📦 Project Deliverables

รายการสิ่งที่ต้องจัดเตรียมสำหรับการส่งงาน

| ลำดับ | รายการ | รายละเอียด |
|---|---|---|
| 1 | Prototype System | ระบบต้นแบบที่สามารถทำงานได้ |
| 2 | GitHub Repository | Source Code และไฟล์ที่เกี่ยวข้อง |
| 3 | Dataset | ชุดข้อมูล EEG ที่ใช้ในการทดลอง |
| 4 | Trained Model | โมเดลที่ผ่านการฝึก |
| 5 | Evaluation Results | ตารางและภาพผลการประเมิน |
| 6 | Dashboard | หน้าจอแสดงผลการทำนาย |
| 7 | Raspberry Pi 4 | อุปกรณ์ที่ใช้รันระบบจริง |
| 8 | TGAM Integration | การเชื่อมต่อเซนเซอร์จริง |
| 9 | Demonstration Video | วิดีโอสาธิตระบบ |
| 10 | Documentation | เอกสารอธิบายการพัฒนาและขั้นตอนการทำงาน |

---

# 📈 Evaluation and Limitations

## Cross-subject Evaluation

การประเมินแบบ Cross-subject เป็นการทดสอบความสามารถของโมเดลกับข้อมูลจากบุคคลที่ไม่ได้ใช้ในการฝึกโมเดล

ในการทดลองนี้กำหนดให้

- Subject 01 เป็น Training Dataset
- Subject 02 เป็น Testing Dataset

วิธีนี้ช่วยประเมินว่าโมเดลสามารถเรียนรู้รูปแบบของสัญญาณ EEG และนำไปใช้งานกับบุคคลอื่นได้ดีเพียงใด

## Limitations

ข้อจำกัดของระบบต้นแบบที่ควรพิจารณา

1. **Single-channel EEG:** TGAM ใช้ช่องสัญญาณ EEG เพียงช่องเดียว จึงมีข้อจำกัดในการเก็บข้อมูลกิจกรรมสมองที่ซับซ้อน
2. **Individual Differences:** สัญญาณ EEG ของแต่ละบุคคลมีความแตกต่างกัน
3. **Signal Noise:** สัญญาณอาจได้รับผลกระทบจากการเคลื่อนไหว กล้ามเนื้อ และสภาพแวดล้อม
4. **Dataset Size:** จำนวนข้อมูลที่ใช้ฝึกโมเดลอาจยังไม่เพียงพอสำหรับการใช้งานในวงกว้าง
5. **Emotion Classification:** การจำแนก Positive และ Negative เป็นการจำแนกตาม Label ของการทดลอง ไม่ได้ยืนยันอารมณ์จริงของบุคคลอย่างสมบูรณ์

---

# 🚀 Final Workflow

```text
Computer Development
        |
        v
Phase 1: Environment Setup
        |
        v
Phase 2: Project Structure
        |
        v
Phase 3: Dataset Collection
        |
        v
Phase 4: Model Training & Evaluation
        |
        v
Phase 5: GitHub Upload
        |
        v
Raspberry Pi 4 Deployment
        |
        v
Phase 6: TGAM Integration
        |
        v
Real-time Emotion Recognition
        |
        v
Dashboard & Demonstration
```

---

## 📝 Project Status

สถานะการดำเนินงานของแต่ละเฟส

- [ ] Phase 1 — Environment Setup
- [ ] Phase 2 — Project Structure
- [ ] Phase 3 — Dataset Collection
- [ ] Phase 4 — Training & Evaluation
- [ ] Phase 5 — GitHub Upload
- [ ] Phase 6 — Raspberry Pi 4 Deployment

> **Project Goal:** พัฒนาระบบต้นแบบ EEG Emotion Recognition ที่สามารถเก็บข้อมูลจากเซนเซอร์ TGAM ประมวลผลด้วย Machine Learning และแสดงผลการจำแนกอารมณ์แบบ Real-time ผ่าน Raspberry Pi 4

---

**Developed with Python, Machine Learning, EEG & Raspberry Pi 4.**
