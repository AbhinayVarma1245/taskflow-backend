# TaskFlow Backend

TaskFlow Backend is a REST API built using Python and Flask.  
It provides APIs for managing tasks, users, and authentication.

---

## 🚀 Tech Stack

- Python
- Flask
- SQLite / PostgreSQL (if used)
- Flask-CORS
- REST API Architecture

---

## 📂 Project Structure

taskflow-backend/
│── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── models.py
│── tests/
│── run.py
│── requirements.txt
│── .gitignore

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

git clone https://github.com/AbhinayVarma1245/taskflow-backend.git
cd taskflow-backend

### 2️⃣ Create virtual environment

python -m venv venv

Activate environment:

Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate

### 3️⃣ Install dependencies

pip install -r requirements.txt

### 4️⃣ Run the server

python run.py

Server will start at:
http://127.0.0.1:5000/

---

## 📌 Features

- Create Task
- Update Task
- Delete Task
- Fetch All Tasks
- RESTful API structure
- Modular architecture

---

## 🧪 Running Tests

pytest

---

## 📌 Future Improvements

- JWT Authentication
- Role-based access
- Docker support
- Deployment to Render

---

## 👨‍💻 Author

Abhinay Varma
