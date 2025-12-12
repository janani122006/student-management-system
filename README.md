

# 📘 **Student Management System – Flask + MySQL + HTML/CSS/JS**

A simple **Student Management System** built using **Flask (Python)** backend, **MySQL (XAMPP)** database, and **HTML/CSS/JS** for the frontend.

This project allows you to:

* Add new students
* Update student information
* Delete a student
* View all students
* Search students by name or ID

---

## 🚀 **Project Structure**

```
student_management/
│ app.py
│ db.py
│ requirements.txt
│ README.md
│
├── templates/
│      index.html
│      add.html
│      update.html
│      view.html
│
└── static/
       style.css
       script.js
```

---

## 🛠 **Installation Steps**

### **1️⃣ Create Virtual Environment**

Open VS Code Terminal inside the project folder:

```
python -m venv venv
```

Activate it (PowerShell):

```
.\venv\Scripts\activate
```

---

### **2️⃣ Install Requirements**

```
pip install -r requirements.txt
```

If MySQL connector is missing, install manually:

```
pip install mysql-connector-python
```

---

## 🗄 **3️⃣ Create Database in XAMPP**

1. Open **XAMPP Control Panel**
2. Start **Apache** and **MySQL**
3. Open **phpMyAdmin**
4. Create a new database:

```
student_db
```

5. Create table:

```
CREATE TABLE students (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100),
  age INT,
  class VARCHAR(50),
  marks INT
);
```

---

## ▶️ **4️⃣ Run the Application**

Inside your virtual environment:

```
python app.py
```

If successful:

```
Running on http://127.0.0.1:5000
```

Open the link in your browser.

---

## 🌐 **5️⃣ Tech Stack**

* **Frontend:** HTML, CSS, JavaScript
* **Backend:** Python Flask
* **Database:** MySQL (XAMPP)
* **Tools:** VS Code

---

## ✨ Features

* CRUD operations (Create, Read, Update, Delete)
* Clean UI
* Lightweight Flask backend
* SQL database storage



If you want a **Screenshot section** or **Setup video steps**, I can add them too!
# student-management-system
