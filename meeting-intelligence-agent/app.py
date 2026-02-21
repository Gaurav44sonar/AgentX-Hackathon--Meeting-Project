import streamlit as st
from datetime import datetime
from agent.extractor import analyze_meeting
from agent.followup import generate_followup
from utils.file_parser import extract_text_from_file
from utils.email_sender import send_email

st.set_page_config(page_title="Autonomous Meeting Agent", layout="wide")

st.title("🤖 Autonomous Meeting Intelligence Agent")

# Email directory
email_directory = {
    "Sneha": "phasesneha2@gmail.com",
    "Vaibhav": "vdbodade140705@gmail.com",
    "Gaurav": "ssonar44477@gmail.com"
}

st.subheader("📥 Input Meeting Data")

input_mode = st.radio("Choose Input Method:", ["Paste Transcript", "Upload File"], horizontal=True)

transcript = ""

if input_mode == "Paste Transcript":
    transcript = st.text_area("Enter meeting transcript:", height=200)
else:
    uploaded_file = st.file_uploader("Upload meeting file", type=["txt", "pdf", "docx", "csv", "md"])
    if uploaded_file:
        transcript = extract_text_from_file(uploaded_file)
        st.success("File uploaded successfully.")
        st.text_area("Preview", transcript, height=150)

def evaluate_risk(task):
    priority = task["priority"]
    deadline = task["deadline"]

    try:
        deadline_date = datetime.strptime(deadline, "%Y-%m-%d")
        today = datetime.today()
        days_left = (deadline_date - today).days
    except:
        return "Low", None, False, "Invalid deadline format."

    if priority == "High":
        return "High", days_left, True, "High priority task."

    if days_left < 0:
        return "Critical", days_left, True, "Task is overdue."

    if days_left <= 2:
        return "Medium", days_left, True, "Deadline approaching (≤2 days)."

    return "Low", days_left, False, "No immediate risk."

if st.button("🚀 Analyze & Autonomous Execute"):

    if transcript.strip():

        result = analyze_meeting(transcript)

        if "error" in result:
            st.error("Analysis failed.")
        else:

            st.subheader("📌 Executive Summary")
            st.success(result.get("summary"))

            st.subheader("🧾 Decisions")
            for decision in result.get("decisions", []):
                st.markdown(f"✔️ {decision}")

            st.subheader("📋 Task Dashboard")

            tasks = result.get("action_items", [])

            for task in tasks:

                owner = task["owner"]
                task_name = task["task"]
                deadline = task["deadline"]
                priority = task["priority"]

                risk_level, days_left, send_flag, reason = evaluate_risk(task)

                risk_icon = {
                    "Critical": "🔴",
                    "High": "🔴",
                    "Medium": "🟡",
                    "Low": "🟢"
                }.get(risk_level, "⚪")

                st.markdown(f"""
                ---
                ### {risk_icon} {task_name}

                👤 **Owner:** {owner}  
                📅 **Deadline:** {deadline}  
                ⏳ **Days Left:** {days_left if days_left is not None else "Unknown"}  
                ⚡ **Priority:** {priority}  
                🚦 **Risk Level:** {risk_level}
                """)

                recipient_email = email_directory.get(owner)

                if recipient_email and send_flag:

                    message = generate_followup(owner, task_name, deadline)
                    subject = f"⚠ Reminder: {task_name}"

                    status = send_email(recipient_email, subject, message)

                    if status == True:
                        st.success(f"📩 Email sent to {owner}")
                        st.info(f"🧠 Reason: {reason}")
                    else:
                        st.error(f"Email failed: {status}")

                else:
                    st.info("🟢 Email not required at this time.")

    else:
        st.warning("Please provide meeting content.")