from backend.database import create_tables
import backend.models  # ensure all models are imported

if __name__ == "__main__":
    create_tables()
    print("All tables created (if they didn't already exist).")