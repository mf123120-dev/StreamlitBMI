import streamlit as st
st.title("Hello GeeksForGeeks !!!")

st.header("This is a header") 
st.subheader("This is a subheader")

st.text("Hello GeeksForGeeks!!!")

st.markdown("### This is a markdown")

st.success("Success")

st.info("Information")

st.warning("Warning")

st.error("Error")

exp = ZeroDivisionError("Trying to divide by Zero")
st.exception(exp)

st.write("Text with write")

# Writing python inbuilt function range()
st.write(range(10))
