import streamlit as st

import taskhub

st.title("📋 Список завдань")

tasks = taskhub.load_tasks()

if not tasks:
    st.info("Список завдань порожній. Додайте перше завдання на сторінці «Додати».")
    st.stop()

for number, task in enumerate(tasks, start=1):
    st.write(f"**{number}.** {task}")
st.caption(f"Усього завдань: {len(tasks)}")

st.divider()
confirm = st.checkbox("Підтверджую видалення всіх завдань")
if st.button("Очистити список", disabled=not confirm):
    taskhub.clear_tasks(tasks)
    st.session_state["message"] = "Список очищено"
    st.rerun()
