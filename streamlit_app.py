%%writefile DistanceCost.py
import streamlit as st

# 1. กำหนดค่าคงที่ (ใน Streamlit เราจะใช้ Widgets รับค่าแทน)


# 2. ฟังก์ชันหลักของแอป Streamlit
def main():
    st.title("🚗 การคำนวณค่าใช้จ่ายในการเดินทาง ⚡")
    st.markdown("---")

    # ส่วนรับอัตราค่าใช้จ่ายต่อกิโลเมตร
    st.header("1. อัตราค่าใช้จ่าย (บาท/กิโลเมตร)")
    
    # ใช้ st.number_input สำหรับรับตัวเลขจากผู้ใช้
    rate_fuel = st.number_input(
        "ระบุราคาค่าใช้จ่ายของ **รถยนต์** ต่อ 1 กิโลเมตร:",
        min_value=0,
        value=5,  # ค่าเริ่มต้น
        step=1
    )
    rate_elec = st.number_input(
        "ระบุราคาค่าใช้จ่ายของ **รถไฟฟ้า** ต่อ 1 กิโลเมตร:",
        min_value=0,
        value=1,  # ค่าเริ่มต้น
        step=1
    )

    st.markdown("---")
    
    # ส่วนรับระยะทาง
    st.header("2. ระยะทางที่ต้องการเดินทาง (กิโลเมตร)")
    distance = st.number_input(
        "ระบุระยะทาง กิโลเมตร:",
        min_value=0.0,
        value=10.0,  # ค่าเริ่มต้น
        step=0.1
    )
    
    st.markdown("---")

    # ส่วนเลือกประเภทยานพาหนะ
    st.header("3. เลือกประเภทยานพาหนะ")
    
    # ใช้ st.radio สำหรับการเลือกตัวเลือก
    type_vehicle = st.radio(
        "ประเภทยานพาหนะ:",
        ("รถยนต์", "รถไฟฟ้า"),
        index=0 # ตั้งค่าเริ่มต้นให้เลือก "รถยนต์"
    )

    # การคำนวณและการแสดงผล
    if st.button("คำนวณค่าใช้จ่าย"):
        if type_vehicle == "รถยนต์":
            choice_type = "รถยนต์"
            choice_rate = rate_fuel
            total_pay = distance * rate_fuel
        elif type_vehicle == "รถไฟฟ้า":
            choice_type = "รถไฟฟ้า"
            choice_rate = rate_elec
            total_pay = distance * rate_elec
        
        st.markdown("---")
        st.header("✅ สรุปผลการคำนวณ")
        
        # แสดงผลลัพธ์ในรูปแบบของตารางหรือข้อความที่จัดรูปแบบอย่างสวยงาม
        st.subheader(f"ยานพาหนะที่เลือก: **{choice_type}**")
        
        # ใช้ st.info หรือ st.success สำหรับข้อความสรุป
        st.info(f"**ระยะทางรวม:** {distance:,.2f} กิโลเมตร")
        st.info(f"**อัตราค่าใช้จ่ายต่อ กม.:** {choice_rate:,.2f} บาท/กิโลเมตร")
        
        st.success(f"**ค่าใช้จ่ายรวมทั้งหมด:** {total_pay:,.2f} บาท")
        st.balloons() # ลูกโป่งแสดงความยินดี
        
if __name__ == "__main__":
    main()
