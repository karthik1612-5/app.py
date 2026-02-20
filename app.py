import streamlit as st

# Page configuration
st.set_page_config(page_title="Student Marks Calculator", page_icon="📊")

# Title
st.title("📊 Student Marks Calculator")

st.write("Enter student details and calculate total, average and grade.")

# Input fields
name = st.text_input("Enter Student Name")

mark1 = st.number_input("Enter Marks for Subject 1", min_value=0, max_value=100)
mark2 = st.number_input("Enter Marks for Subject 2", min_value=0, max_value=100)
mark3 = st.number_input("Enter Marks for Subject 3", min_value=0, max_value=100)

# Button
if st.button("Calculate Result"):
    total = mark1 + mark2 + mark3
    average = total / 3

    # Grade calculation
    if average >= 90:
        grade = "A+"
    elif average >= 75:
        grade = "A"
    elif average >= 60:
        grade = "B"
    elif average >= 50:
        grade = "C"
    else:
        grade = "Fail"

    st.success(f"Student Name: {name}")
    st.info(f"Total Marks: {total}")
    st.info(f"Average: {average:.2f}")
    st.warning(f"Grade: {grade}")