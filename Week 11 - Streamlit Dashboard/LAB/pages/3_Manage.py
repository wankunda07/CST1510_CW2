import streamlit as st

from app_model.db import connect_database
from app_model.records import (
    add_record,
    update_record,
    delete_record,
    get_all_records
)
from app_model.session import require_login

st.set_page_config(page_title="Manage Records", layout="wide")

require_login()

st.title("Manage Records")

conn = connect_database()

# Add a new record
st.subheader("Add a new record")

with st.form("add_record_form"):
    title = st.text_input("Record title")
    data = st.text_area("Record data")

    submitted = st.form_submit_button("Add Record")

if submitted:
    if title and data:
        add_record(conn, {"title": title, "data": data})
        st.success("Record added successfully!")
        st.rerun()
    else:
        st.warning("Please fill in both fields.")

# Display existing records
st.subheader("Existing records")

df = get_all_records(conn)
st.dataframe(df, use_container_width=True)

if not df.empty:

# Edit a record
    st.subheader("Edit a record")

    record_id = st.selectbox("Select record ID", df["id"].tolist())

    selected = df[df["id"] == record_id].iloc[0]

    with st.form("edit_record_form"):
        new_title = st.text_input("New title", value=selected["title"])
        new_data = st.text_area("New data", value=selected["data"])

        update = st.form_submit_button("Update Record")

        if update:
            update_record(conn, record_id, new_title, new_data)
            st.success("Record updated!")
            st.rerun()

# Delete a record
    st.subheader("Delete a record")

    delete_id = st.selectbox(
        "Select record to delete",
        df["id"].tolist(),
        key="delete_id"
)

if st.button("Delete Record"):
        delete_record(conn, delete_id)
        st.success("Record deleted!")
        st.rerun()

conn.close()

