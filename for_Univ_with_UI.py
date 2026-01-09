import tkinter as tk
from tkinter import messagebox
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from email.message import EmailMessage
import smtplib

# -------------------------------------------------
# 1. EMAIL CONFIGURATION
# -------------------------------------------------
SENDER_EMAIL = "nihalvarma4687@gmail.com"
APP_PASSWORD = "tputoofvnxipcugy"   # app password (NO spaces)

# -------------------------------------------------
# 2. SEND EMAIL FUNCTION
# -------------------------------------------------
def send_email(to_email, subject, body):
    msg = EmailMessage()
    msg["From"] = SENDER_EMAIL
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.send_message(msg)

# -------------------------------------------------
# 3. TRAINING DATA
# -------------------------------------------------
requests_data = [
    "requesting leave due to health issues",
    "medical leave application",
    "requesting bonafide certificate",
    "need bonafide for educational purpose",
    "fee paid but not updated",
    "scholarship amount not credited",
    "hall ticket not generated",
    "exam fee issue",
    "update phone number in scholarship site",
    "update personal details",
    "hostel room problem",
    "water problem in hostel"
]

departments = [
    "Academic", "Academic",
    "Academic", "Academic",
    "Accounts", "Accounts",
    "Examination", "Examination",
    "Scholarship", "Scholarship",
    "Hostel", "Hostel"
]

# -------------------------------------------------
# 4. TRAIN MODEL
# -------------------------------------------------
vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
X = vectorizer.fit_transform(requests_data)

model = MultinomialNB()
model.fit(X, departments)

# -------------------------------------------------
# 5. DEPARTMENT EMAILS
# -------------------------------------------------
department_emails = {
    "Academic": "lnv4687@gmail.com",
    "Accounts": "accounts@university.edu",
    "Examination": "examcell@university.edu",
    "Scholarship": "scholarship@university.edu",
    "Hostel": "hosteloffice@university.edu"
}

# -------------------------------------------------
# 6. CLEAN TEXT
# -------------------------------------------------
def clean_text(text):
    ignore = ["respected sir", "respected madam", "thank you", "yours sincerely", "regards"]
    text = text.lower()
    for word in ignore:
        text = text.replace(word, "")
    return text

# -------------------------------------------------
# 7. BUTTON ACTION
# -------------------------------------------------
def submit_request():
    name = entry_name.get()
    sid = entry_id.get()
    dept = entry_dept.get()
    year = entry_year.get()
    request_text = text_request.get("1.0", tk.END).strip()

    if not all([name, sid, dept, year, request_text]):
        messagebox.showerror("Error", "All fields are required")
        return

    cleaned = clean_text(request_text)
    vector = vectorizer.transform([cleaned])
    predicted_dept = model.predict(vector)[0]
    receiver_email = department_emails[predicted_dept]

    email_body = f"""
From:
Name: {name}
Student ID: {sid}
Department: {dept}
Class / Year: {year}

----------------------------------
Request:
{request_text}
"""

    try:
        send_email(
            receiver_email,
            f"University Request - {predicted_dept} Department",
            email_body
        )
        messagebox.showinfo(
            "Success",
            f"Request sent to {predicted_dept} Department"
        )
    except Exception as e:
        messagebox.showerror("Email Error", str(e))

# -------------------------------------------------
# 8. TKINTER UI
# -------------------------------------------------
root = tk.Tk()
root.title("University AI Request System")
root.geometry("500x600")
tk.Label(root, text="University Request Form", font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(root, text="Name").pack()
entry_name = tk.Entry(root, width=50)
entry_name.pack()

tk.Label(root, text="Student ID").pack()
entry_id = tk.Entry(root, width=50)
entry_id.pack()

tk.Label(root, text="Department").pack()
entry_dept = tk.Entry(root, width=50)
entry_dept.pack()

tk.Label(root, text="Class / Year").pack()
entry_year = tk.Entry(root, width=50)
entry_year.pack()

tk.Label(root, text="Request Letter").pack()
text_request = tk.Text(root, width=60, height=10)
text_request.pack()

tk.Button(
    root,
    text="Submit Request",
    command=submit_request,
    bg="green",
    fg="white",
    font=("Arial", 12, "bold")
).pack(pady=20)

root.mainloop()
