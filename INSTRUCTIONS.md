# คู่มือการติดตั้งและใช้งาน Web Vision Detection ğŸ‘ğŸ”

โปรเจกต์นี้ใช้ AI (YOLOv8) ในการตรวจจับและนับจำนวนคนจากหน้าจอคอมพิวเตอร์ โดยเน้นการดึงภาพจาก Google Chrome (YouTube) แบบ Real-time

---

## 1. สิ่งที่ต้องมีในเครื่อง (Prerequisites)
*   **Python 3.10 ขึ้นไป** (แนะนำ Python 3.11 หรือ 3.12 เพื่อความเสถียรสูงสุด แต่โปรเจกต์นี้รองรับ 3.14)
*   **Google Chrome** (สำหรับเปิด YouTube)

---

## 2. การติดตั้ง (Setup)

หากคุณเพิ่งโหลดโปรเจกต์มาใหม่ ให้ทำตามขั้นตอนดังนี้ใน Terminal/PowerShell:

1.  **สร้างสภาพแวดล้อมจำลอง (Virtual Environment):**
    ```powershell
    python -m venv .venv
    ```

2.  **ติดตั้ง Library ที่จำเป็น:**
    ```powershell
    .\.venv\Scripts\pip.exe install -r requirements.txt
    ```
    *หากต้องการความสามารถเสริม (MediaPipe):*
    ```powershell
    .\.venv\Scripts\pip.exe install mediapipe
    ```

---

## 3. วิธีการใช้งาน (How to Run)

1.  **เตรียมหน้าจอ:** เปิด Google Chrome และเข้าหน้า YouTube (หรือหน้าเว็บที่มีคนแสดงอยู่)
2.  **รันโปรแกรม:**
    ```powershell
    .\.venv\Scripts\python.exe main.py
    ```
3.  **การแสดงผล:**
    *   จะปรากฏหน้าต่าง **"YouTube Vision Analysis"**
    *   **กรอบสีขาว:** ตรวจพบคน (Person)
    *   **กรอบสีเหลือง:** ตรวจพบคนและใบหน้าชัดเจน (Face Detected)
    *   **Dashboard มุมซ้ายบน:** แสดงจำนวนคนรวมที่นับได้ (Total People)

4.  **การปิดโปรแกรม:** 
    *   คลิกที่หน้าต่างภาพแล้วกดปุ่ม **`q`** บนคีย์บอร์ด
    *   หรือกด **`Ctrl + C`** ในหน้า Terminal

---

## 4. โครงสร้างไฟล์
*   `main.py`: ไฟล์หลักสำหรับรันโปรแกรม
*   `requirements.txt`: รายการ Library ที่ต้องใช้
*   `.venv/`: โฟลเดอร์เก็บ Library (ห้ามลบ)
*   `yolov8n.pt`: ไฟล์สมอง AI (จะถูกโหลดมาอัตโนมัติเมื่อรันครั้งแรก)

---

## 5. หมายเหตุสำหรับ Python 3.14 (เวอร์ชันทดลอง)
เนื่องจาก Python 3.14 เป็นเวอร์ชันใหม่มาก Library บางตัวเช่น **TensorFlow** (สำหรับแยกเพศชาย/หญิง) อาจยังไม่รองรับในขณะนี้ ระบบจึงจะเน้นการ **นับจำนวนคนรวม** เป็นหลักเพื่อความเสถียร

---
*จัดทำโดย Gemini CLI Assistant*
