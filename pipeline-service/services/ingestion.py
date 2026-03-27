import os
import requests
from sqlalchemy.orm import Session
from models.customer import Customer

FLASK_URL = os.getenv("FLASK_URL", "http://mock-server:5000/api/customers")

def ingest_data(db: Session):
    page = 1
    total_processed = 0

    while True:
        response = requests.get(f"{FLASK_URL}?page={page}&limit=10")
        data = response.json()

        customers = data["data"]

        if not customers:
            break

        for c in customers:
            existing = db.get(Customer, c["customer_id"])

            if existing:
                for key, value in c.items():
                    setattr(existing, key, value)
            else:
                new_customer = Customer(**c)
                db.add(new_customer)

        db.commit()
        total_processed += len(customers)
        page += 1

    return total_processed