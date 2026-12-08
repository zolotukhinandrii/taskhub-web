import streamlit as st

if "message" in st.session_state:
    st.toast(st.session_state.pop("message"))

pages = [
    st.Page("pages/show.py", title="Список завдань", icon="📋", default=True),
    st.Page("pages/add.py", title="Додати", icon="➕"),
    st.Page("pages/edit.py", title="Редагувати", icon="✏️"),
    st.Page("pages/complete.py", title="Виконати", icon="✅"),
]
st.navigation(pages).run()
