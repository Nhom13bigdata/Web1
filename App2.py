# Xây dựng ứng dụng tích giai thừa
import math
import streamlit as st

# tạo tiêu đề
st.title("WEB CƠ BẢN TÍNH GIAI THỪA")

# function tích giai thừa
def factorial(x):
    if x == 0 or x == 1:
        return 1
    else:
        return factorial(x - 1) * x

# Nhập 1 so nguyen dùng number_input
x = st.number_input("Nhập giá trị tính giai thừa:", min_value = 0, step = 1)
if st.button("Tính giai thừa"): # tạo button (nút)
    st.write(f"## Kết quả giai thừa của {x} là {factorial(x)}")

