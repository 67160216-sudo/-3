1. collect_eeg.py — เก็บ Dataset Raw EEG ลง CSV
2. 2. features.py — กรองสัญญาณ, ตัดหัวเซต และสกัด Feature
3. 3. train_eval.py — เทรนคน 1 / เทสคน 2 (Cross-subject)
4. realtime_infer.py — รัน Real-time บน Pi 4 + ส่งสถานะไปให้เพื่อนดู
5. dashboard_app.py — หน้าแดชบอร์ดโชว์อารมณ์ของเพื่อนแบบสด


   วิธีใช้งานทีละขั้น
ติดตั้งแพ็กเกจ:

Bash
pip install numpy pandas scipy scikit-learn joblib flask requests pyserial
จับคู่ Bluetooth TGAM บน Pi 4 (ถ้าใช้บอร์ดจริง):

Bash
sudo rfcomm bind 0 <MAC_ADDRESS_TGAM> 1
เก็บ Dataset (สลับเซต Positive / Negative):

Bash
python collect_eeg.py --subject sub01 --emotion Positive --trial 1 --duration 60 --mock
python collect_eeg.py --subject sub01 --emotion Negative --trial 1 --duration 60 --mock
# ทำซ้ำหลาย trial แล้วเปลี่ยนเป็น --subject sub02 สำหรับ Test
เทรนและประเมิน Cross-subject:

Bash
python train_eval.py --train-subject sub01 --test-subject sub02
เปิดแดชบอร์ดฝั่งผู้ดู (เครื่องเพื่อนหรือ Pi 4):

Bash
python dashboard_app.py
แล้วเปิด http://<IP_ของเครื่องที่รัน_dashboard>:5000

รันทำนายสดและส่งค่าขึ้นแดชบอร์ด:

Bash
python realtime_infer.py --user-id friend_a --dashboard-url http://<IP_ของเครื่องที่รัน_dashboard
