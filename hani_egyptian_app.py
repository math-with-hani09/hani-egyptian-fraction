import streamlit as st
from fractions import Fraction
import random

# استایل اختصاصی
st.markdown("""
    <style>
    .stApp {
        background-color: #fff8f0;
        font-family: 'Tahoma', sans-serif;
        color: #333;
    }
    h1, h2, h3 {
        color: #d6336c;
    }
    .challenge {
        background-color: #ffe0e0;
        padding: 10px;
        border-radius: 8px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# الگوریتم تبدیل به کسر مصری
def egyptian_fraction(fraction: Fraction):
    result = []
    steps = []
    while fraction.numerator != 1:
        x = (fraction.denominator + fraction.numerator - 1) // fraction.numerator
        unit = Fraction(1, x)
        result.append(unit)
        steps.append(f"انتخاب: 1/{x} → باقی‌مانده: {fraction - unit}")
        fraction -= unit
    result.append(fraction)
    steps.append(f"پایان: 1/{fraction.denominator}")
    return result, steps

# عنوان و شعار
st.title("تبدیل کسر به فرم مصری")
st.markdown("### «هر کسری یه داستان داره—بذار هانی برات مصری‌ش کنه!» 😎")

# لوگو اختیاری (اگه داشتی)
# st.image("hani-logo.png", width=120)

# ورودی کاربر
user_input = st.text_input("کسر رو وارد کن (مثلاً 4/13):")

# دکمه تبدیل
if st.button("تبدیل"):
    try:
        frac = Fraction(user_input)
        if frac.numerator >= frac.denominator:
            st.error("فقط کسرهای صحیح‌نشده مجازن (صورت < مخرج).")
        elif frac.numerator <= 0 or frac.denominator <= 0:
            st.error("صورت و مخرج باید مثبت باشن.")
        else:
            egyptian, steps = egyptian_fraction(frac)
            st.success(f"{frac} = " + " + ".join([f"1/{f.denominator}" for f in egyptian]))
            st.markdown("### 🔍 مراحل تبدیل:")
            for s in steps:
                st.write(f"• {s}")
    except:
        st.error("ورودی نامعتبره. مثال: 4/13")

# چالش روز
st.markdown('<div class="challenge">🎯 چالش امروز: 7/43 → مصری‌ش کن و اسکرین بگیر!</div>', unsafe_allow_html=True)

# تولید کسر تصادفی
if st.button("یه کسر تصادفی بده"):
    a = random.randint(1, 9)
    b = random.randint(a + 1, 30)
    st.info(f"کسر پیشنهادی: {a}/{b}")
