import streamlit as st
import pandas as pd

# ตั้งค่าหน้าเว็บ
st.set_page_config(page_title="ระบบค้นหารหัสผ่านและซอฟต์แวร์", layout="wide")
st.title("ตรวจสอบข้อมูลซอฟต์แวร์และรหัสผ่าน")

# ข้อมูลระบบจากไฟล์ของคุณ
data = [
  {"id": "rent-1", "no": 1, "location": "ร.ร.มัธยมตากสินระยอง", "locationCategory": "โรงเรียน", "software": "Shadow Defender", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "eakavatroa*", "roomOrNote": "ห้อง 1210-1211"}, {"password": "Password1204", "roomOrNote": "ห้อง 1204"}, {"password": "Password1205", "roomOrNote": "ห้อง 1205"}, {"password": "Password1401", "roomOrNote": "ห้อง 1401"}, {"password": "Password1310", "roomOrNote": "ห้อง A311"}, {"password": "Password1402", "roomOrNote": "ห้อง 1402"}]},
  {"id": "rent-2", "no": 2, "location": "ร.ร.ระยองวิทยาคมปากน้ำ", "locationCategory": "โรงเรียน", "software": "Shadow Defender", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "eakavatroa*", "roomOrNote": "ทั่วไป / หลัก"}, {"password": "Santi2507", "roomOrNote": "ห้อง ผอ.COM44/44"}, {"password": "Password", "roomOrNote": "เครื่องสำรอง"}]},
  {"id": "rent-3", "no": 3, "location": "ร.ร.วัดป่าประดู่ (เครื่องซื้อ)", "locationCategory": "โรงเรียน", "software": "DeepFreeze", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "wpict", "roomOrNote": "IT1 2 3"}, {"password": "password", "roomOrNote": "IT 5 6"}]},
  {"id": "rent-4", "no": 4, "location": "ร.ร.เฉลิมพระเกียรติฯ", "locationCategory": "โรงเรียน", "software": "DeepFreeze", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "eakavatroa*", "roomOrNote": "ห้องคอมหลัก"}, {"password": "swry21000", "roomOrNote": "หอหญิง"}]},
  {"id": "rent-5", "no": 5, "location": "ร.ร.ระยองวิทยาคม", "locationCategory": "โรงเรียน", "software": "Shadow Defender", "bootRecovery": "Acronis media Legacy", "passwords": [{"password": "eakavatroa*"}]},
  {"id": "rent-6", "no": 6, "location": "ร.ร.ปลวกแดงพิทยาคม", "locationCategory": "โรงเรียน", "software": "Shadow Defender", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "CLA2005"}]},
  {"id": "rent-7", "no": 7, "location": "ร.ร.นิคมวิทยา", "locationCategory": "โรงเรียน", "software": "Shadow Defender / DeepFreeze", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "password", "roomOrNote": "ห้องทั่วไป", "software": "Shadow Defender"}, {"password": "library1234", "roomOrNote": "ห้องสมุด", "software": "DeepFreeze"}]},
  {"id": "rent-8", "no": 8, "location": "ร.ร.วังจันทร์", "locationCategory": "โรงเรียน", "software": "DeepFreeze", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "000000"}]},
  {"id": "rent-9", "no": 9, "location": "ร.ร.บ้านฉางกาญจนกุลวิทยา", "locationCategory": "โรงเรียน", "software": "Shadow Defender", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "12345678"}]},
  {"id": "rent-10", "no": 10, "location": "ร.ร.วัดห้วยโป่ง", "locationCategory": "โรงเรียน", "software": "DeepFreeze", "bootRecovery": "Acronis media Legacy", "passwords": [{"password": "eakavatroa*"}]},
  {"id": "rent-11", "no": 11, "location": "ร.ร.เพรักษมาตาวิทยา", "locationCategory": "โรงเรียน", "software": "Shadow Defender", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "eakavatroa*", "roomOrNote": "Roomcom1"}, {"password": "prw09052521", "roomOrNote": "Roomcom2"}]},
  {"id": "rent-12", "no": 12, "location": "ร.ร.ชำนาญวิทยา", "locationCategory": "โรงเรียน", "software": "Shadow Defender", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "csw@2563"}]},
  {"id": "rent-13", "no": 13, "location": "ร.ร.สุนทรภู่พิทยา", "locationCategory": "โรงเรียน", "software": "Shadow Defender", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "spsscom2"}]},
  {"id": "rent-14", "no": 14, "location": "ร.ร.อาชีวะตากสิน", "locationCategory": "โรงเรียน", "software": "DeepFreeze", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "trct2025"}]},
  {"id": "rent-15", "no": 15, "location": "ร.พ.ระยอง", "locationCategory": "โรงพยาบาล", "software": "DeepFreeze", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "p@ssword", "roomOrNote": "เครื่องINTERNET"}]},
  {"id": "rent-16", "no": 16, "location": "อ.บ.จ.ระยอง", "locationCategory": "อปท./อบจ.", "software": "ไม่ได้ใช้โปรแกรมล็อค", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "ไม่มีPassword", "roomOrNote": "ปลดล็อคอิสระ"}]},
  {"id": "rent-17", "no": 17, "location": "อ.บ.ต.ปลวกแดง", "locationCategory": "อปท./อบจ.", "software": "ไม่ได้ใช้โปรแกรมล็อค", "bootRecovery": "Acronis media Legacy", "passwords": [{"password": "ไม่มีPassword", "roomOrNote": "ปลดล็อคอิสระ"}]},
  {"id": "rent-18", "no": 18, "location": "ร.ร.มาบตาพุดพันพิทยาคาร", "locationCategory": "โรงเรียน", "software": "Shadow Defender", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "00913", "roomOrNote": "ห้อง IT 2"}, {"password": "00913", "roomOrNote": "ห้อง IT 3"}]},
  {"id": "rent-19", "no": 19, "location": "ร.ร.แกลง", "locationCategory": "โรงเรียน", "software": "DeepFreeze", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "425", "roomOrNote": "ห้อง 425"}, {"password": "426", "roomOrNote": "ห้อง 426"}, {"password": "lib", "roomOrNote": "ห้องสมุด"}, {"password": "mepklaeng21110", "roomOrNote": "ROOM524"}]},
  {"id": "rent-20", "no": 20, "location": "ร.ร.เทศบาลมาบตาพุด", "locationCategory": "โรงเรียน", "software": "Shadow Defender", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "000000000", "roomOrNote": "ROOMCOM1"}, {"password": "000000000", "roomOrNote": "ROOMCOM2"}, {"password": "000000000", "roomOrNote": "ROOMCOMROBOT"}]},
  {"id": "rent-21", "no": 21, "location": "ร.ร.เทศบาลอนุบาลระยอง2", "locationCategory": "โรงเรียน", "software": "Shadow Defender", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "password"}]},
  {"id": "rent-22", "no": 22, "location": "ร.ร.บ้านชุมแสง", "locationCategory": "โรงเรียน", "software": "Shadow Defender", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "bcs2565"}]},
  {"id": "rent-23", "no": 23, "location": "ร.ร.บ้านค่าย", "locationCategory": "โรงเรียน", "software": "DeepFreeze", "bootRecovery": "Acronis True Image UEFI", "passwords": [{"password": "qwerty21120"}]}
]

# ส่วนค้นหาข้อมูล
search_query = st.text_input("🔍 ค้นหาด้วยชื่อสถานที่, โปรแกรม หรือรหัสผ่าน:", "")

# กรองข้อมูลตามคำค้นหา
filtered_data = []
for item in data:
    # ตรวจสอบว่าคำค้นหาตรงกับข้อมูลหลักไหม
    match_main = (search_query.lower() in item["location"].lower() or 
                  search_query.lower() in item["locationCategory"].lower() or 
                  search_query.lower() in item["software"].lower() or 
                  search_query.lower() in item["bootRecovery"].lower())
    
    # ตรวจสอบข้อมูลรหัสผ่านด้านใน
    matching_passwords = []
    for p in item["passwords"]:
        room = p.get("roomOrNote", "")
        pwd = p.get("password", "")
        if search_query.lower() in room.lower() or search_query.lower() in pwd.lower() or match_main:
            matching_passwords.append(f"{room}: `{pwd}`" if room else f"`{pwd}`")
            
    if match_main or matching_passwords:
        filtered_data.append({
            "ลำดับ": item["no"],
            "สถานที่": item["location"],
            "หมวดหมู่": item["locationCategory"],
            "โปรแกรมล็อกเครื่อง": item["software"],
            "Boot Recovery": item["bootRecovery"],
            "รหัสผ่าน / หมายเหตุ": " | ".join(matching_passwords) if matching_passwords else "ไม่มีบันทึกรหัส"
        })

# แสดงผลในรูปแบบตารางที่อ่านง่าย
if filtered_data:
    df = pd.DataFrame(filtered_data)
    st.dataframe(df, use_container_width=True, hide_index=True)
else:
    st.warning("❌ ไม่พบข้อมูลที่ตรงกับคำค้นหา")
