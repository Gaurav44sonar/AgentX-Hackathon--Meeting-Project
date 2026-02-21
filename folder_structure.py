import os

# Base project name
project_name = "meeting-intelligence-agent"

# Folder structure
folders = [
    project_name,
    f"{project_name}/agent",
    f"{project_name}/utils",
    f"{project_name}/data",
]

# Files to create
files = {
    f"{project_name}/app.py": "",
    f"{project_name}/.env": "OPENAI_API_KEY=your_api_key_here\n",
    f"{project_name}/requirements.txt": "streamlit\nopenai\npython-dotenv\n",
    f"{project_name}/README.md": "# Meeting Intelligence & Action Tracker Agent\n",
    f"{project_name}/agent/__init__.py": "",
    f"{project_name}/agent/extractor.py": "# Extract meeting insights here\n",
    f"{project_name}/agent/followup.py": "# Generate follow-up messages here\n",
    f"{project_name}/agent/prompts.py": "# Store AI prompts here\n",
    f"{project_name}/utils/__init__.py": "",
    f"{project_name}/utils/parser.py": "# JSON validation logic here\n",
    f"{project_name}/utils/helpers.py": "# Helper functions here\n",
    f"{project_name}/data/sample_meeting.txt": "Rahul will redesign the UI by Friday.\nPriya will prepare the marketing deck before 20th Feb.\nWe decided to postpone beta launch to March 20.\n",
}

# Create folders
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# Create files
for file_path, content in files.items():
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)

print("✅ Project structure created successfully!")