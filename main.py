import uvicorn
import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from dotenv import load_dotenv

# Load variables before importing internal modules
load_dotenv()

# Import the router and start function from your src/ folder
from src.scheduler import app_router, start_scheduler

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan handler: Manages tasks that must run while the app is alive.
    """
    print("🚀 System Starting...")
    
    # Ensure the db folder exists for local persistence [cite: 265]
    if not os.path.exists("db"):
        os.makedirs("db")
        print("📁 Created 'db' directory.")

    # Start the background worker [cite: 412]
    start_scheduler()
    print("⏰ Background processes initialized.")
    
    yield
    print("🛑 System shutting down safely.")

# Initialize the main app
app = FastAPI(
    title="Email Automation & Reminder System",
    lifespan=lifespan
)

# Connect the endpoints from scheduler.py [cite: 410]
app.include_router(app_router)

def start():
    """
    Runs the Uvicorn server.
    """
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host=host, port=port)

if __name__ == "__main__":
    start()