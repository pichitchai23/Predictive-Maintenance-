import pandas as pd
import os
import glob

# กำหนด Path ที่เก็บไฟล์ CSV (ใช้ r นำหน้าเพื่อรองรับรูปแบบ Path ของ Windows)
folder_path = r'C:\งานมหาลัย\data-20260312T042055Z-1-001\data'

# สร้าง Folder ใหม่ชื่อ 'clean_data' เพื่อแยกเก็บไฟล์ที่คลีนแล้ว
output_folder = os.path.join(folder_path, 'clean_data')
os.makedirs(output_folder, exist_ok=True)

# หาไฟล์ CSV ทั้งหมดในโฟลเดอร์หลัก
csv_files = glob.glob(os.path.join(folder_path, '*.csv'))

if not csv_files:
    print(f"ไม่พบไฟล์ CSV ใน {folder_path} กรุณาตรวจสอบ Path อีกครั้ง")
else:
    for file in csv_files:
        try:
            # โหลดข้อมูล พร้อมสั่งให้ข้ามบรรทัดที่พัง (Bad Lines) เพื่อป้องกัน Error 12 fields
            df = pd.read_csv(file, on_bad_lines='skip')
            
            # ตรวจสอบว่ามี 8 คอลัมน์ตามฟอร์แมตเดิมหรือไม่
            if len(df.columns) == 8:
                # 1. Reshape Data: แยกข้อมูลออกเป็น 4 ชุด แล้วเปลี่ยนชื่อคอลัมน์
                df1 = df.iloc[:, [0, 1]].rename(columns={df.columns[0]: 'Time (mS)', df.columns[1]: 'Amplitude'})
                df2 = df.iloc[:, [2, 3]].rename(columns={df.columns[2]: 'Time (mS)', df.columns[3]: 'Amplitude'})
                df3 = df.iloc[:, [4, 5]].rename(columns={df.columns[4]: 'Time (mS)', df.columns[5]: 'Amplitude'})
                df4 = df.iloc[:, [6, 7]].rename(columns={df.columns[6]: 'Time (mS)', df.columns[7]: 'Amplitude'})
                
                # นำข้อมูลทั้ง 4 ชุดมาต่อกันในแนวตั้ง
                df_combined = pd.concat([df1, df2, df3, df4], ignore_index=True)
                
                # --- ขั้นตอน Data Cleaning ---
                df_combined.dropna(inplace=True)
                
                df_combined['Time (mS)'] = pd.to_numeric(df_combined['Time (mS)'], errors='coerce')
                df_combined['Amplitude'] = pd.to_numeric(df_combined['Amplitude'], errors='coerce')
                df_combined.dropna(inplace=True)
                
                df_combined.sort_values(by='Time (mS)', inplace=True)
                df_combined.reset_index(drop=True, inplace=True)
                
                # บันทึกเป็นไฟล์ใหม่ไปไว้ในโฟลเดอร์ clean_data
                base_filename = os.path.basename(file)
                output_filename = os.path.join(output_folder, base_filename.replace('.csv', '_cleaned.csv'))
                
                df_combined.to_csv(output_filename, index=False)
                
                print(f"คลีนสำเร็จและย้ายไปที่: clean_data\\{os.path.basename(output_filename)} (จำนวน {len(df_combined)} แถว)")
            else:
                print(f"ข้ามไฟล์ {os.path.basename(file)} เนื่องจากไม่ได้มี 8 คอลัมน์")
                
        except Exception as e:
            print(f"เกิดข้อผิดพลาดกับไฟล์ {os.path.basename(file)}: {e}")

    print("\n--- ดำเนินการคลีนข้อมูลเสร็จสิ้น ---")