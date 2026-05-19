import streamlit as st
import pandas as pd
import os
import random

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Smart Task Manager",
    page_icon="🚀",
    layout="wide"
)

# -----------------------------
# FILE STORAGE
# -----------------------------
CSV_FILE = "tasks.csv"

if os.path.exists(CSV_FILE):
    tasks = pd.read_csv(CSV_FILE)
else:
    tasks = pd.DataFrame(columns=["description", "priority", "status"])

# -----------------------------
# SAVE FUNCTION
# -----------------------------
def save_tasks():
    tasks.to_csv(CSV_FILE, index=False)

# -----------------------------
# TITLE
# -----------------------------
st.title("🚀 Smart Task Management App")
st.markdown("Manage your tasks intelligently with ML features.")

# -----------------------------
# SIDEBAR
# -----------------------------
menu = st.sidebar.selectbox(
    "Choose Action",
    ["Add Task", "View Tasks", "Remove Task", "Recommend Task"]
)

# ==================================================
# ADD TASK
# ==================================================
if menu == "Add Task":

    st.subheader("➕ Add New Task")

    desc = st.text_input("Task Description")

    priority = st.selectbox(
        "Priority",
        ["Low", "Medium", "High"]
    )

    if st.button("Add Task"):

        new_task = pd.DataFrame({
            "description": [desc],
            "priority": [priority],
            "status": ["Pending"]
        })

        tasks = pd.concat([tasks, new_task], ignore_index=True)

        save_tasks()

        st.success("✅ Task Added Successfully!")

# ==================================================
# VIEW TASKS
# ==================================================
elif menu == "View Tasks":

    st.subheader("📋 Your Tasks")

    if tasks.empty:
        st.warning("No tasks available.")
    else:

        for i, row in tasks.iterrows():

            if row["priority"] == "High":
                st.error(f"🔴 {row['description']}")

            elif row["priority"] == "Medium":
                st.warning(f"🟡 {row['description']}")

            else:
                st.success(f"🟢 {row['description']}")

# ==================================================
# REMOVE TASK
# ==================================================
elif menu == "Remove Task":

    st.subheader("🗑️ Remove Task")

    if tasks.empty:
        st.warning("No tasks to remove.")

    else:

        task_to_remove = st.selectbox(
            "Select Task",
            tasks["description"]
        )

        if st.button("Delete"):

            tasks = tasks[tasks["description"] != task_to_remove]

            save_tasks()

            st.success("Task Removed!")

# ==================================================
# RECOMMEND TASK
# ==================================================
elif menu == "Recommend Task":

    st.subheader("🤖 Recommended Task")

    if tasks.empty:
        st.warning("No tasks available.")

    else:

        high_tasks = tasks[tasks["priority"] == "High"]

        if not high_tasks.empty:
            choice = random.choice(
                list(high_tasks["description"])
            )

            st.info(f"🔥 Focus on: {choice}")

        else:
            choice = random.choice(
                list(tasks["description"])
            )

            st.info(f"📌 Suggested Task: {choice}")