import streamlit as st



st.markdown(
    '''
    
    <style>
    
    .stApp{
        background:linear-gradient(to right,#141E30,#243B55);
    }
    
    </style>
    ''',
    unsafe_allow_html=True
    



)

st.title("Simple Calculator")
st.write("~ : ")

a=st.number_input("Enter first number")
b=st.number_input("Enter second number")


c=st.selectbox("select operation",["Add","sub","Mul","Div"])

if st.button("calculate"):
    if c=="Add":
        st.success(a+b)
    elif c=="sub":
        st.success(a-b)
    elif c=="Mul":
        st.success(a*b)
    elif c=="Div":
        st.success(a/b)
else:
    st.write("division not possible")