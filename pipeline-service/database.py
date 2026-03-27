import os
import time
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:1234@localhost:5432/customer_db"  # ✅ fallback
)

# Retry logic
for i in range(10):
    try:
        engine = create_engine(DATABASE_URL)
        connection = engine.connect()
        print("✅ Connected to DB")
        break
    except Exception as e:
        print(f"⏳ DB not ready, retrying... ({i+1}/10)")
        print("Error:", e)  # 👈 ADD THIS (VERY IMPORTANT)
        time.sleep(3)
else:
    raise Exception("❌ Could not connect to DB")

SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()