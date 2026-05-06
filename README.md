# 📬 Email Automation & Reminder System

An industry-oriented background automation service built with **FastAPI** and **APScheduler**. This system handles scheduled email delivery using asynchronous workers and the **Jinja2** rendering engine.

## 🚀 Features
* [cite_start]**Asynchronous Mailing**: Non-blocking email dispatch using `aiosmtplib`[cite: 255].
* [cite_start]**Dynamic Rendering**: Personalized templates via `Jinja2`[cite: 561].
* [cite_start]**Database Persistence**: SQLite storage for tracking email status and history[cite: 265, 293].
* [cite_start]**Background Worker**: Automated polling for scheduled tasks using `APScheduler`[cite: 255, 426].
* [cite_start]**Health Monitoring**: REST API endpoint to monitor system and DB status[cite: 387, 409].

## 🛠️ Tech Stack
* [cite_start]**Language**: Python 3.11+ [cite: 255]
* [cite_start]**Framework**: FastAPI (Asynchronous API) [cite: 387]
* [cite_start]**Database**: SQLAlchemy / SQLite [cite: 265]
* **Utilities**: python-dotenv, Jinja2, aiosmtplib

## 📂 Project Structure
```text
├── db/               # SQLite database files [cite: 102]
├── src/              # Core logic modules [cite: 103]
│   ├── mailer.py     # SMTP/Email logic
│   ├── render.py     # Template rendering engine
│   └── scheduler.py  # Background worker & API Router
├── main.py           # Entry point and lifespan management [cite: 112]
├── .env              # Configuration & Secrets (Local only) [cite: 110]
└── requirements.txt  # Dependencies [cite: 109]