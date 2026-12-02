import streamlit as st

st.title('This is my first application')
name=st.text_input("enter your name:: ")
address=st.text_input("enter your address::")
mobile=st.text_input("enter your mobile number::")

if(st.button('submit')):
    st.success("Registred")
    st.write(name,address,mobile)