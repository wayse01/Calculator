import streamlit as st

st.set_page_config(
page_title="My Calculator",
page_icon="🧮",
layout="centered"
)

st.title("🧮 My Calculator")
st.write("Простой онлайн-калькулятор")

st.subheader("Введи числа")

a = st.number_input(
"Первое число",
value=0.0
)

b = st.number_input(
"Второе число",
value=0.0
)

operation = st.selectbox(
"Выбери операцию",
["Сложение +", "Вычитание -",
"Умножение ×", "Деление ÷"]
)

if st.button("Вычислить", type="primary"):

 if operation == "Сложение +":
    result = a + b

 elif operation == "Вычитание -":
    result = a - b

 elif operation == "Умножение ×":
    result = a * b

 elif operation == "Деление ÷":
     if b == 0:
        st.error("На ноль делить нельзя!")
        st.stop()
     result = a / b

 st.success(f"Результат: {result}")
