import streamlit as st
st.title("conversor de temperatura")
celsius = st.number_input("grados Celsius")
fahrenheit = celsius * 9 / 5 + 32
st.write(f"{celsius} c° con {fahrenheit} °F")