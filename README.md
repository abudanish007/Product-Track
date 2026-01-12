# 📦 Item Vault

Item Vault is a **full‑stack product inventory management application** built with a **FastAPI backend** and a **React frontend**. The goal of this project is to provide a clean, simple interface to track products/items while demonstrating practical full‑stack development skills.

This project is structured as a single repository containing both backend and frontend code.

---

## 🚀 Tech Stack

### Backend

* **FastAPI** – high‑performance Python web framework
* **SQLAlchemy** – ORM for database interactions
* **SQLite** (default) – lightweight relational database
* **Pydantic** – data validation and serialization

### Frontend

* **React** – UI library
* **JavaScript (ES6+)**
* **CSS** – custom styling
* **Google Fonts (Inter)**

---

## 📁 Project Structure

```
FastApI/
├── main.py                 # FastAPI entry point
├── database.py             # Database connection setup
├── database_models.py      # SQLAlchemy models
├── models.py               # Pydantic schemas
├── .gitignore
├── frontend/
│   ├── package.json
│   ├── package-lock.json
│   ├── public/
│   │   ├── index.html
│   │   └── manifest.json
│   └── src/
│       ├── App.js
│       ├── App.css
│       ├── TaglineSection.js
│       ├── TaglineSection.css
│       ├── index.js
│       └── index.css
```

---

## ⚙️ Backend Setup (FastAPI)

### 1️⃣ Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
```

### 2️⃣ Install dependencies

```bash
pip install fastapi uvicorn sqlalchemy
```

### 3️⃣ Run the backend server

```bash
uvicorn main:app --reload
```

Backend will be available at:

* **API**: [http://127.0.0.1:8000](http://127.0.0.1:8000)
* **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🎨 Frontend Setup (React)

### 1️⃣ Navigate to frontend directory

```bash
cd frontend
```

### 2️⃣ Install dependencies

```bash
npm install
```

### 3️⃣ Start the React app

```bash
npm start
```

Frontend will run at:

```
http://localhost:3000
```

---

## ✨ Features

* Product / item inventory tracking
* Clean REST API using FastAPI
* Structured database layer with SQLAlchemy
* Modern React UI
* Clear separation of backend and frontend

---

## 🧠 Learning Objectives

This project demonstrates:

* Building REST APIs with FastAPI
* Database modeling with SQLAlchemy
* Frontend‑backend integration
* Full‑stack project structuring

---

## 🛠️ Future Improvements

* CRUD UI for items
* Pagination & search
* Deployment (Docker / Cloud)
* Environment‑based configs

---

## 📌 Author

**Abu Danish**
GitHub: [https://github.com/abudanish007](https://github.com/abudanish007)

---
## Screen Shots 
<img width="1455" height="689" alt="image" src="https://github.com/user-attachments/assets/30ff4383-3f3f-47d5-b8d2-6c5d5fa692e7" />
<img width="1401" height="892" alt="image" src="https://github.com/user-attachments/assets/0bff6c7c-e6f2-48c7-b552-ec358f003944" />


## 📜 License

This project is for learning and personal portfolio purposes.
