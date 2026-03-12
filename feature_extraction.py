import pandas as pd
import numpy as np
from scipy.stats import skew, kurtosis
import os
import glob

# ชี้ไปที่โฟลเดอร์ clean_data ที่เราเพิ่งคลีนไฟล์เสร็จ
folder_path = r'C:\งานมหาลัย\data\clean_data'
cleaned_files = glob.glob(os.path.join(folder_path, '*_cleaned.csv'))

features_list = []

if not cleaned_files:
    print(f"ไม่พบไฟล์ในโฟลเดอร์ {folder_path} ครับ")
else:
    print(f"กำลังสกัดฟีเจอร์จาก {len(cleaned_files)} ไฟล์...")
    for file in cleaned_files:
        try:
            # อ่านไฟล์คลีน
            df = pd.read_csv(file)
            
            # ตรวจสอบว่ามีคอลัมน์ Amplitude
            if 'Amplitude' in df.columns:
                amp = df['Amplitude'].values
                
                # --- คณิตศาสตร์สำหรับการสกัดฟีเจอร์ (Time-Domain) ---
                rms_val = np.sqrt(np.mean(amp**2))
                peak_val = np.max(np.abs(amp))
                
                # ป้องกันการหารด้วยศูนย์ กรณีเครื่องดับไม่มีค่าความสั่น
                crest_factor = peak_val / rms_val if rms_val != 0 else 0
                
                # เก็บข้อมูลสรุปของไฟล์นี้ลงใน Dictionary
                features = {
                    'File_Name': os.path.basename(file),
                    'Mean': np.mean(amp),
                    'Std_Dev': np.std(amp),
                    'Max': np.max(amp),
                    'Min': np.min(amp),
                    'RMS': rms_val,
                    'Peak': peak_val,
                    'Crest_Factor': crest_factor,
                    'Skewness': skew(amp),
                    'Kurtosis': kurtosis(amp)
                }
                features_list.append(features)
                print(f"สกัดฟีเจอร์สำเร็จ: {os.path.basename(file)}")
                
        except Exception as e:
            print(f"เกิดข้อผิดพลาดกับไฟล์ {os.path.basename(file)}: {e}")

    # นำข้อมูลที่สรุปแล้วทั้งหมดมารวมเป็น DataFrame (ตาราง)
    if features_list:
        features_df = pd.DataFrame(features_list)
        
        # เซฟไฟล์ Dataset ไว้ที่โฟลเดอร์ data หลัก (ถอยออกมา 1 ขั้น จะได้หาเจอง่ายๆ)
        output_csv = r'C:\งานมหาลัย\data\vibration_features_dataset.csv'
        features_df.to_csv(output_csv, index=False)
        
        print(f"\n✅ สร้าง Dataset สำหรับเทรนโมเดลสำเร็จ!")
        print(f"💾 บันทึกไฟล์ข้อมูล Master ไว้ที่: {output_csv}")
        
        # พรีวิวตารางให้ดู 5 แถวแรก (ถ้าใช้ Notebook จะเห็นเป็นตารางสวยงาม แต่ถ้ารันสคริปต์ปกติจะปริ้นต์เป็น Text)
        print("\n--- ตัวอย่างข้อมูล 5 แถวแรก ---")
        print(features_df.head())