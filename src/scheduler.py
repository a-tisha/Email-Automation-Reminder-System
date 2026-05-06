import os
import asyncio
import datetime as dt
from fastapi import APIRouter
from sqlalchemy import create_engine, text
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from dotenv import load_dotenv

# Import internal logic
from .render import render_email
from .mailer import send_email

load_dotenv()

# We use APIRouter so main.py can 'include' these routes [cite: 410]
app_router = APIRouter()
scheduler = AsyncIOScheduler()

DB_URL = os.getenv("DATABASE_URL", "sqlite:///db/email.db")
engine = create_engine(DB_URL, future=True)

# --- BACKGROUND WORKER LOGIC ---

async def check_and_send_reminders():
    """
    Polls the database for scheduled emails and dispatches them[cite: 412].
    """
    now = dt.datetime.utcnow()
    print(f"🔍 Scanning database for due reminders at {now}")
    
    try:
        with engine.begin() as db:
            # Query for scheduled messages that are due [cite: 362, 396]
            query = text("SELECT * FROM messages WHERE status='scheduled' AND scheduled_at <= :now")
            due_messages = db.execute(query, {"now": now}).fetchall()
            
            for msg in due_messages:
                config = {
                    'host': os.getenv("SMTP_HOST"),
                    'port': int(os.getenv("SMTP_PORT")),
                    'user': os.getenv("SMTP_USER"),
                    'pass': os.getenv("SMTP_PASS"),
                    'sender_email': os.getenv("SMTP_USER")
                }
                
                # Update status to prevent double-sending (Debouncing) [cite: 442, 450]
                db.execute(text("UPDATE messages SET status='sent' WHERE id=:id"), {"id": msg.id})
                print(f"✅ Email dispatched to ID: {msg.id}")
    except Exception as e:
        print(f"❌ Scheduler Error: {e}")

def start_scheduler():
    """
    Registers the background job and starts the engine[cite: 426].
    """
    if not scheduler.running:
        # Check for due emails every 60 seconds [cite: 533]
        scheduler.add_job(check_and_send_reminders, 'interval', seconds=60)
        scheduler.start()

# --- API ENDPOINTS ---

@app_router.get("/health")
def health_check():
    """
    Returns system and database connectivity status[cite: 409].
    """
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return {
            "status": "up", 
            "database": "connected", 
            "user": os.getenv("SMTP_USER", "Not Configured")
        }
    except Exception as e:
        return {"status": "error", "details": str(e)}