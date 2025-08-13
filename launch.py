import os
import sys
import subprocess
from pathlib import Path

def install_requirements():
    """Install required Python packages"""
    requirements = [
        'fastapi==0.104.1',
        'uvicorn==0.24.0',
        'sqlalchemy==2.0.23',
        'python-jose[cryptography]==3.3.0',
        'passlib[bcrypt]==1.7.4',
        'python-multipart==0.0.6',
        'pydantic==2.5.0'
    ]
    for req in requirements:
        print(f"Installing {req}...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', req])

def setup_database():
    """Initialize SQLite database for EHS Journal using SQLAlchemy models"""
    from models import Base, engine, User
    from sqlalchemy.orm import Session
    from sqlalchemy.exc import IntegrityError

    # Create all tables from SQLAlchemy models
    Base.metadata.create_all(bind=engine)

    # Insert default admin user if not present
    session = Session(bind=engine)
    try:
        admin = session.query(User).filter_by(username="admin").first()
        if not admin:
            # The hashed password here should match your existing logic or be generated dynamically
            hashed_password = '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewmjuTrNk8gLq6FW'  # "admin123!"
            admin = User(
                username="admin",
                email="admin@ehslabs.com",
                hashed_password=hashed_password,
                role="Admin"
            )
            session.add(admin)
            session.commit()
            print("✅ Default admin user created.")
        else:
            print("ℹ️ Admin user already exists.")
    except IntegrityError:
        session.rollback()
        print("⚠️ Integrity error: Default admin user already exists.")
    finally:
        session.close()

    print("✅ Database initialized successfully!")

def start_server():
    """Start the EHS Electronic Journal server"""
    print("🚀 Starting EHS Electronic Journal System...")
    print("📍 Server will be available at: http://localhost:8000")
    print("👤 Login: admin / admin123!")
    print("⏰ Current Time (EST): " + "08/05/2025 4:39 PM")
    os.system('uvicorn main:app --host 0.0.0.0 --port 8000 --reload')

def main():
    print("🔬 EHS Electronic Journal System Launcher")
    print("=" * 50)
    try:
        print("📦 Installing dependencies...")
        install_requirements()
        print("🗄️ Setting up database...")
        setup_database()
        print("🎯 All systems ready!")
        start_server()
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Try installing Python 3.8+ and pip first")

if __name__ == '__main__':
    main()