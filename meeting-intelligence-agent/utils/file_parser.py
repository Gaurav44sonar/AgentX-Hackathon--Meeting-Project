import fitz
import docx
import pandas as pd
import io

def extract_text_from_file(uploaded_file):
    file_type = uploaded_file.name.split(".")[-1].lower()

    if file_type == "txt":
        return uploaded_file.read().decode("utf-8")

    elif file_type == "pdf":
        pdf = fitz.open(stream=uploaded_file.read(), filetype="pdf")
        text = ""
        for page in pdf:
            text += page.get_text()
        return text

    elif file_type == "docx":
        doc = docx.Document(io.BytesIO(uploaded_file.read()))
        return "\n".join([para.text for para in doc.paragraphs])

    elif file_type == "csv":
        df = pd.read_csv(uploaded_file)
        return df.to_string()

    elif file_type == "md":
        return uploaded_file.read().decode("utf-8")

    return ""