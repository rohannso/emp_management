# 🧑‍💼 Employee Management System

A full-featured Employee Management System built with **Django** supporting complete CRUD operations with User Authentication.

---

## 🚀 Features

- 🔐 User Signup / Login / Logout
- 👥 Add, View, Edit, Delete Employees
- 🏢 Department Dropdown (Python, Java, DBMS, etc.)
- ✅ Form Validations
- 💬 Flash Messages
- 🎨 Bootstrap 5 UI
- 🔒 Login Required Protection

---

## 🛠️ Tech Stack

| Technology  | Usage              |
|-------------|--------------------|
| Python      | Backend Language   |
| Django      | Web Framework      |
| SQLite      | Database           |
| Bootstrap 5 | Frontend Styling   |
| HTML/CSS    | Templates          |

---

## 📁 Project Structure
emp_management/
│
├── emp_management/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── employees/
│   ├── migrations/
│   ├── templates/
│   │   └── employees/
│   │       ├── base.html
│   │       ├── login.html
│   │       ├── signup.html
│   │       ├── employee_list.html
│   │       ├── employee_form.html
│   │       └── employee_confirm_delete.html
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── forms.py
│
├── requirements.txt
├── .gitignore
└── manage.py

---

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/emp_management.git
cd emp_management
```

### 2. Create Virtual Environment
```bash
python -m venv emp_env

# Windows
emp_env\Scripts\activate

# Mac/Linux
source emp_env/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 6. Run the Server
```bash
python manage.py runserver
```

### 7. Open in Browser
http://127.0.0.1:8000/

---

## 📌 URL Routes

| URL                  | Name              | Description          |
|----------------------|-------------------|----------------------|
| `/`                  | employee_list     | List all employees   |
| `/add/`              | employee_add      | Add new employee     |
| `/edit/<id>/`        | employee_edit     | Edit employee        |
| `/delete/<id>/`      | employee_delete   | Delete employee      |
| `/signup/`           | signup            | Register new user    |
| `/login/`            | login             | Login                |
| `/logout/`           | logout            | Logout               |

---

## 👨‍💻 Employee Fields

| Field            | Type       | Description              |
|------------------|------------|--------------------------|
| emp_id           | AutoField  | Auto Primary Key         |
| emp_name         | CharField  | Employee Full Name       |
| emp_email        | EmailField | Unique Email             |
| emp_mob          | CharField  | Mobile Number            |
| emp_loc          | CharField  | Location                 |
| emp_department   | CharField  | Department (Dropdown)    |

---

## 🏢 Departments Available

- Python
- Java
- DBMS
- Web Development
- Data Science
- DevOps

---
