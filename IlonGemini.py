import streamlit as st
from google import genai  # E'tibor bering, endi yangi kutubxonani chaqiryapmiz!
from PIL import Image

# 1. Sahifa sozlamalari
st.set_page_config(page_title="Ilon AI V3 (Gemini 2.5)", page_icon="🐍", layout="centered")

st.title("🐍 Sudraluvchilarni Aniqlash (Gemini 2.5 Vision)")
st.markdown("""
Bu dastur to'g'ridan-to'g'ri **Google Gemini 2.5 Flash** sun'iy intellektiga ulangan. 
Yuklangan rasm yirik bulutli serverlarda tahlil qilinib, eng aniq ma'lumotlar taqdim etiladi.
""")

# Xavfsizlik bo'yicha QAT'IY ogohlantirish
st.error("""
**🛑 QAT'IY OGOHLANTIRISH (HAYOT-MAMOT MASALASI):** 
Ushbu dastur qanday xulosa berishidan qat'i nazar, **tabiatdagi noma'lum ilonlarga ASLO yaqinlashmang va tegmang!** 
Sun'iy intellekt yuz foiz aniq ishlamaydi va zaharli ilonni zaharsiz deb adashtirishi mumkin. Dastur faqat ta'lim va ma'lumot uchun mo'ljallangan!
""")

# 2. API Kalitni so'rash
api_key = st.text_input("🔑 Gemini API Kalitingizni kiriting:", type="password")

st.write("---")
uploaded_file = st.file_uploader("📸 Ilon yoki kaltakesak rasmini yuklang", type=["jpg", "jpeg", "png"])

if uploaded_file is not None and api_key:
    # Rasmni ekranda ko'rsatish
    image = Image.open(uploaded_file)
    st.image(image, caption="Yuklangan rasm", use_container_width=True)

    if st.button("🔍 Gemini 2.5 orqali aniqlash", use_container_width=True):
        with st.spinner("Gemini 2.5 rasmni tahlil qilmoqda... kuting 🧠☁️"):
            try:
                # Yangi tizimda mijoz (client) yaratamiz
                client = genai.Client(api_key=api_key)
                
                # Gemini ga beriladigan QAT'IY va PROFESSIONAL buyruq
                prompt = """
                Sen O'zbekiston va Markaziy Osiyo sudraluvchilari bo'yicha eng kuchli professional zoolog-gerpetologsan.
                Foydalanuvchi yuborgan rasmdagi ilon yoki kaltakesakni vizual tahlil qil.
                Menga faqat o'zbek tilida, quyidagi tartibda aniq javob yoz:
                
                1. 🎯 **Asosiy taxmin:** Ilonning eng ehtimoliy nomi (O'zbekcha va Lotincha nomi).
                2. ☠️ **Xavflilik darajasi:** Bu ilon ZAHARLImi yoki ZAHARSIZmi? Buni juda aniq qilib, katta harflarda yoz!
                3. 📊 **O'xshash turlar:** Yana qanday turlarga o'xshaydi? (Top 2 ta muqobil variant).
                4. 🔍 **Sabab:** Nega aynan shu tur deb topganingni qisqacha tushuntir (naqshi, rangi, boshi va h.k).
                """
                
                # Yangi model (gemini-2.5-flash) ga so'rov yuborish
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=[prompt, image]
                )
                
                # Javobni ekranga chiqaramiz
                st.success("✅ Tahlil muvaffaqiyatli yakunlandi!")
                st.markdown(response.text)
                
            except Exception as e:
                st.error(f"❌ Xatolik yuz berdi: API kalit xato bo'lishi yoki internet uzilgan bo'lishi mumkin.\n\nBatafsil xato: {e}")
elif uploaded_file is not None and not api_key:
    st.warning("Iltimos, tahlilni boshlash uchun yuqoriga Gemini API kalitini kiriting!")