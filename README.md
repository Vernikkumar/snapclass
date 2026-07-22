# 🚀 SnapClass – AI Powered Smart Attendance System

An AI-powered attendance management system that uses **Face Recognition** and **Voice Recognition** to automate classroom attendance. Built with **Python**, **Streamlit**, **Supabase**, and **Machine Learning** to provide a secure, fast, and user-friendly attendance solution.

---

## 📌 Overview

Traditional attendance systems are time-consuming and prone to errors. SnapClass solves this problem by allowing teachers to manage attendance digitally while students are verified using AI-based face and voice recognition.

---

## ✨ Features

- 👨‍🏫 Teacher Registration & Login
- 👨‍🎓 Student Registration & Login
- 😊 Face Enrollment & Recognition
- 🎤 Voice Enrollment & Recognition
- 📚 Subject Creation & Management
- 🔗 Student Subject Enrollment
- 📝 Automatic Attendance Logging
- ☁️ Cloud Database using Supabase
- 📊 Interactive Streamlit Dashboard

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Programming Language | Python |
| Frontend | Streamlit |
| Database | Supabase (PostgreSQL) |
| Face Recognition | Dlib, face_recognition |
| Voice Recognition | Librosa |
| Machine Learning | Scikit-learn (SVM) |
| Numerical Computing | NumPy |

---

## 📂 Project Structure

```
snapclass/
│
├── src/
│   ├── components/
│   ├── database/
│   ├── pipelines/
│   ├── screens/
│   └── ui/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/Vernikkumar/snapclass.git
```

### Move to Project Directory

```bash
cd snapclass
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Supabase

Create the following file:

```
.streamlit/secrets.toml
```

Add:

```toml
SUPABASE_URL="YOUR_SUPABASE_URL"
SUPABASE_KEY="YOUR_SUPABASE_ANON_KEY"
```

### Run the Project

```bash
streamlit run app.py
```

---

## 🗄️ Database

This project uses **Supabase** as the backend database.

Tables used:

- Teachers
- Students
- Subjects
- Subject_Students
- Attendance_Logs

---

## 🔄 System Workflow

```
Teacher Login
      │
      ▼
Create Subject
      │
      ▼
Student Registration
      │
      ▼
Face & Voice Enrollment
      │
      ▼
AI Verification
      │
      ▼
Attendance Stored in Supabase
```

---

## 📸 Screenshots

> Screenshots will be added soon.

---

## 🚀 Future Enhancements

- 📊 Attendance Analytics Dashboard
- 📧 Email Attendance Reports
- 📱 Mobile Responsive UI
- 🌙 Dark Mode
- 🔔 Push Notifications
- 📅 Timetable Management
- 📈 Attendance Statistics
- 🤖 AI Chatbot Integration

---

## 👨‍💻 Author

**Vernik Kumar**

B.Tech Computer Science & Engineering

GitHub: https://github.com/Vernikkumar

---

## 📄 License

This project is licensed under the MIT License.

---

## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.
