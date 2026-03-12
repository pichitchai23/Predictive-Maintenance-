import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

# 1. โหลดข้อมูล Dataset ที่สกัดฟีเจอร์ไว้
file_path = r'C:\งานมหาลัย\data\vibration_features_dataset.csv'
try:
    df = pd.read_csv(file_path)
except FileNotFoundError:
    print(f"ไม่พบไฟล์ {file_path} ครับ")
    exit()

# 2. เลือกฟีเจอร์ที่ใช้สอนโมเดล (ตัดคอลัมน์ชื่อไฟล์ File_Name ออก)
features = ['Mean', 'Std_Dev', 'RMS', 'Peak', 'Crest_Factor', 'Skewness', 'Kurtosis']
X = df[features]

# 3. ปรับสเกลข้อมูล (Standardization) 
# จำเป็นมากเพราะฟีเจอร์แต่ละตัวมีหน่วยและสเกลไม่เท่ากัน (เช่น RMS ค่าน้อย Kurtosis ค่ามาก)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 4. สร้างและเทรนโมเดล Isolation Forest
# contamination=0.1 คือเราตั้งสมมติฐานว่า อาจจะมีข้อมูลที่เครื่องจักรสั่นผิดปกติอยู่ราวๆ 10%
print("กำลังเทรนโมเดล Isolation Forest...")
iso_forest = IsolationForest(n_estimators=100, contamination=0.1, random_state=42)
iso_forest.fit(X_scaled)

# 5. ทำนายผลลัพธ์
# โมเดลจะคืนค่าเป็น 1 (ปกติ) และ -1 (ผิดปกติ)
df['Anomaly_Label'] = iso_forest.predict(X_scaled)

# ดูคะแนนความผิดปกติ (ค่าน้อย/ติดลบ คือยิ่งแปลกแยก)
df['Anomaly_Score'] = iso_forest.decision_function(X_scaled)

# สร้างคอลัมน์ Status ให้อ่านง่ายๆ
df['Status'] = df['Anomaly_Label'].map({1: 'Normal', -1: 'Anomaly'})

# 6. สรุปผลลัพธ์บนหน้าจอ
anomalies = df[df['Status'] == 'Anomaly']
print("\n✅ รันโมเดลเสร็จสิ้น!")
print(f"🔍 ตรวจพบข้อมูลผิดปกติ (Anomaly) จำนวน {len(anomalies)} รายการ จากทั้งหมด {len(df)} รายการ\n")

if not anomalies.empty:
    print("--- ตัวอย่างไฟล์ที่พบความผิดปกติ (เรียงตามคะแนนความแปลกแยก) ---")
    # เรียงจากคะแนนน้อยไปมาก (ติดลบเยอะ = ผิดปกติมากสุด)
    print(anomalies.sort_values('Anomaly_Score')[['File_Name', 'RMS', 'Kurtosis', 'Anomaly_Score']].head(10).to_string(index=False))

# 7. เซฟไฟล์ผลลัพธ์เก็บไว้
output_path = r'C:\งานมหาลัย\data\vibration_anomaly_results.csv'
df.to_csv(output_path, index=False)
print(f"\n💾 บันทึกผลการวิเคราะห์ทั้งหมดเรียบร้อยที่: {output_path}")

# 8. พล็อตกราฟให้เห็นภาพ (แกน X: พลังงานความสั่น แกน Y: การกระแทก)
plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=df, 
    x='RMS', 
    y='Kurtosis', 
    hue='Status', 
    palette={'Normal': '#2ecc71', 'Anomaly': '#e74c3c'}, # เขียว=ปกติ, แดง=ผิดปกติ
    s=100, 
    alpha=0.8,
    edgecolor='black'
)

plt.title('Vibration Anomaly Detection: RMS vs Kurtosis', fontsize=14)
plt.xlabel('RMS (Overall Energy / Looseness)', fontsize=12)
plt.ylabel('Kurtosis (Impact / Bearing Fault)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(title='Machine Status')

# บันทึกกราฟเป็นรูปภาพ
plot_path = r'C:\งานมหาลัย\data\anomaly_plot.png'
plt.savefig(plot_path)
print(f"📈 บันทึกรูปกราฟไว้ที่: {plot_path}")

# แสดงกราฟบนหน้าต่าง Pop-up
plt.show()