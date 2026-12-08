import streamlit as st

import taskhub

st.title("✏️ Редагувати завдання")

tasks = taskhub.load_tasks()

if not tasks:
    st.info("Немає завдань для редагування.")
    st.stop()

options = [f"{number}. {task}" for number, task in enumerate(tasks, start=1)]
choice = st.selectbox("Завдання", options, index=None, placeholder="Виберіть завдання")

if choice is None:
    st.info("Виберіть завдання, щоб змінити його текст.")
    st.stop()

number = options.index(choice) + 1
new_text = st.text_input("Новий текст", value=tasks[number - 1])

if st.button("Зберегти"):
    try:
        taskhub.edit_task(tasks, number, new_text)
        st.session_state["message"] = "Завдання змінено"
        st.rerun()
    except ValueError as error:
        st.error(error)
