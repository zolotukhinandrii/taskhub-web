import streamlit as st

import taskhub

st.title("➕ Додати завдання")

tasks = taskhub.load_tasks()

with st.form("add_form", clear_on_submit=True):
    text = st.text_input("Текст завдання")
    submitted = st.form_submit_button("Додати")

if submitted:
    try:
        taskhub.add_task(tasks, text)
        st.success("Завдання додано")
    except ValueError as error:
        st.error(error)
