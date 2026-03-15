# 🛠️ Vibration Anomaly Detection (Machine Learning)

โปรเจกต์วิเคราะห์และตรวจจับความผิดปกติของเครื่องจักร (ปั๊มและมอเตอร์) จากข้อมูลความสั่นสะเทือน (Vibration Waveform) ด้วยการสร้าง Data Pipeline และใช้ AI (Machine Learning) รุ่น Isolation Forest ในการชี้เป้าความผิดปกติ

## 📦 สิ่งที่ต้องติดตั้ง (Prerequisites)
เปิด Terminal ใน VS Code แล้วรันคำสั่งนี้เพื่อติดตั้งไลบรารีที่จำเป็น:
```bash
pip install pandas numpy scipy scikit-learn matplotlib seaborn


├── data\                        # นำไฟล์ .txt ต้นฉบับทั้งหมดมาวางในนี้
│   ├── clean_data\              # (ระบบจะสร้างให้อัตโนมัติ) เก็บไฟล์ที่คลีนแล้ว
│   ├── vibration_features_dataset.csv  # (ระบบจะสร้างให้อัตโนมัติ) ตารางฟีเจอร์รวม
│   ├── vibration_anomaly_results.csv   # (ระบบจะสร้างให้อัตโนมัติ) ผลลัพธ์ AI
│   └── anomaly_plot.png         # (ระบบจะสร้างให้อัตโนมัติ) กราฟแสดงผล
├── 1_clean_data.py              # สคริปต์สเตปที่ 1
├── 2_feature_extraction.py      # สคริปต์สเตปที่ 2
└── 3_main.py                    # สคริปต์สเตปที่ 3
