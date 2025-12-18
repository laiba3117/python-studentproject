import streamlit as st
import database as db

db.create_tables()
st.set_page_config(page_title="Student System")

if "login" not in st.session_state:
    st.session_state.login = False

# ---------- LOGIN ----------
if not st.session_state.login:
    st.title(" Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if db.check_login(username, password):
            st.session_state.login = True
            st.success("Login Successful")
            # st.experimental_rerun()
        else:
            st.error("Invalid Credentials")

# ---------- MAIN APP ----------
else:
    st.sidebar.title("Menu")
    choice = st.sidebar.selectbox(
        "Select Option",
        ["Add Student", "View / Update / Delete", "Logout"]
    )

    if choice == "Add Student":
        st.header("+ Add Student")
        name = st.text_input("Name")
        age = st.number_input("Age", 1, 100)
        course = st.text_input("Course")

        if st.button("Save"):
            if name and course:
                db.insert_student(name, age, course)
                st.success("Student Added")
            else:
                st.warning("Fill all fields")

    elif choice == "View / Update / Delete":
        st.header(" Student Records")
        students = db.get_students()

        for s in students:
            with st.expander(f"ID {s[0]} - {s[1]}"):
                new_name = st.text_input("Name", s[1], key=f"name{s[0]}")
                new_age = st.number_input("Age", 1, 100, s[2], key=f"age{s[0]}")
                new_course = st.text_input("Course", s[3], key=f"course{s[0]}")

                col1, col2 = st.columns(2)

                if col1.button("Update", key=f"upd{s[0]}"):
                    db.update_student(s[0], new_name, new_age, new_course)
                    st.success("Updated")
                    # st.experimental_rerun()

                if col2.button("Delete", key=f"del{s[0]}"):
                    db.delete_student(s[0])
                    st.warning("Deleted")
                    # st.experimental_rerun()

    elif choice == "Logout":
        st.session_state.login = False
        # st.experimental_rerun()
