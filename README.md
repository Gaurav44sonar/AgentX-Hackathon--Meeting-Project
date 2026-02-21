# 🧠 Autonomous Meeting Intelligence & Action Tracker Agent

AI-Powered Meeting Understanding • Risk-Based Task Monitoring • Automated Follow-ups

---

## 🚀 Project Overview

**Autonomous Meeting Intelligence Agent** is an AI-driven system that converts unstructured meeting conversations into structured, actionable execution workflows.

The agent not only extracts summaries and action items — it also **evaluates task risk, monitors deadlines, and automatically sends follow‑up emails** to responsible team members when intervention is required.

This transforms meetings from passive discussions into **accountable execution pipelines**.

---

## 🎯 Problem Statement

Teams conduct many meetings, but often face:

* ❌ Unstructured meeting notes
* ❌ Missed action items
* ❌ Lack of ownership clarity
* ❌ No proactive follow‑ups
* ❌ Delayed task completion

Our AI agent solves this by introducing **intelligent meeting intelligence + autonomous task enforcement**.

---

## ✨ Key Features

### 🔹 AI Meeting Intelligence

* Extracts executive summary
* Identifies key decisions
* Detects action items automatically
* Assigns owners and deadlines
* Infers task priority

### 🔹 Autonomous Risk Engine

* Evaluates task urgency
* Detects approaching deadlines
* Detects overdue tasks
* Assigns risk level (Low / Medium / High / Critical)
* Provides explainable reasoning

### 🔹 Smart Email Automation

* Generates professional follow‑up messages
* Sends emails automatically (no manual trigger)
* Sends only when risk conditions match
* Avoids unnecessary email spam
* Provides delivery status in UI

### 🔹 Multi‑Format Input Support

Users can provide meeting data via:

* ✍️ Paste transcript
* 📄 TXT files
* 📑 PDF files
* 📝 DOCX files
* 📊 CSV files
* 📘 Markdown files

### 🔹 Professional Dashboard

* Executive summary panel
* Decision highlights
* Task dashboard
* Risk indicators
* Days‑left countdown
* Explainable AI reasoning

---

## 🧠 How the Agent Works

### Step 1: Input

User uploads or pastes meeting transcript.

### Step 2: AI Processing

Gemini LLM analyzes the transcript and extracts:

* Summary
* Decisions
* Action items

### Step 3: Risk Evaluation

Agent evaluates each task using:

* Priority level
* Deadline proximity
* Overdue detection

### Step 4: Autonomous Action

If risk conditions are met:

* Generate follow‑up message
* Send email automatically
* Log reasoning in dashboard

### Step 5: User Dashboard

User sees a structured execution view of the meeting.

---

## 🏗️ System Architecture

```
User Input (Text/File)
        ↓
File Parser
        ↓
Gemini AI Extractor
        ↓
Structured JSON
        ↓
Risk Evaluation Engine
        ↓
Email Automation Service
        ↓
Streamlit Dashboard
```

---

## 🧩 Technology Stack

| Layer           | Technology                       |
| --------------- | -------------------------------- |
| Frontend/UI     | Streamlit                        |
| AI Engine       | Google Gemini (gemini‑1.5‑flash) |
| Backend Logic   | Python                           |
| Email Service   | SMTP (Gmail App Password)        |
| File Processing | PyMuPDF, python-docx, pandas     |
| Environment     | python-dotenv                    |

---

## 📁 Project Structure

```
meeting-intelligence-agent/
│
├── app.py                      # Main Streamlit application
├── .env                        # API keys and email credentials
│
├── agent/
│   ├── prompts.py              # LLM prompt templates
│   ├── extractor.py            # Gemini extraction engine
│   └── followup.py             # Follow‑up message generator
│
├── utils/
│   ├── file_parser.py          # Multi-format file reader
│   └── email_sender.py         # SMTP email service
│
└── requirements.txt
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone <your-repo-url>
cd meeting-intelligence-agent
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Configure Environment Variables

Create a `.env` file:

```
GEMINI_API_KEY=your_gemini_api_key
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
```

⚠️ **Important:** Use Gmail App Password, not your normal password.

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Open browser at:

```
http://localhost:8501
```

---

## 🧪 Risk-Based Email Rules

The agent sends emails **only when necessary**:

| Condition          | Action     |
| ------------------ | ---------- |
| High priority task | Email sent |
| Deadline ≤ 2 days  | Email sent |
| Task overdue       | Email sent |
| Low risk           | No email   |

This ensures **intelligent escalation without spam**.

---

## 🔒 Security Notes

* Never commit `.env` file
* Use App Password for Gmail
* Do not expose API keys
* Validate uploaded files in production

---

## 🚀 Future Enhancements

* 📊 Risk visualization charts
* 📅 Calendar integration
* 💬 Slack / Teams integration
* 🧠 Multi‑meeting memory
* ☁️ Cloud deployment
* 👥 Manager escalation workflow
* 🔁 Scheduled reminder engine

---

## 🏆 Hackathon Value Proposition

> "This system transforms unstructured meetings into structured, accountable execution workflows and autonomously enforces follow‑through using AI-driven risk intelligence."

---

## 👨‍💻 Authors

**Team IAM – Autonomous Intelligence Builders**

* Gaurav Sonar
* Vaibhav Bodade 
* Sneha Phase

---

## 📜 License

This project is developed for educational and hackathon purposes. Extend and modify as needed.

---

## ⭐ If You Like This Project

Give it a star ⭐ and build the future of autonomous productivity systems!
