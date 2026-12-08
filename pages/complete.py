import streamlit as st

import taskhub

st.title("✅ Виконати завдання")

tasks = taskhub.load_tasks()

if not tasks:
    st.info("Немає завдань — усе виконано!")
    st.stop()

options = [f"{number}. {task}" for number, task in enumerate(tasks, start=1)]
choice = st.selectbox("Завдання", options, index=None, placeholder="Виберіть завдання")

if st.button("Виконати"):
    if choice is None:
        st.error("Спочатку виберіть завдання")
    else:
        done = taskhub.complete_task(tasks, options.index(choice) + 1)
        st.session_state["message"] = f"Виконано: {done}"
        st.rerun()
