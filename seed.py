import random
from datetime import date, timedelta
from sqlalchemy.orm import Session
from database.db import engine, init_db
from database.models import Lead, Deal, Usage

random.seed(42)

SIZES = ["small", "small", "small", "medium", "large", "large"]
INDUSTRIES = ["SaaS", "Tech", "Finance", "Retail", "Healthcare"]
REGIONS = ["US", "US", "EU", "APAC"]
SOURCES = ["paid", "organic", "referral"]
FEATURES = ["dashboard", "reports", "api", "integrations", "analytics"]
REPS = ["Alice", "Bob", "Charlie", "Diana"]

def random_date(start_days_ago=90):
    return date.today() - timedelta(days=random.randint(0, start_days_ago))

def seed_leads(session, count=100):
    for i in range(count):
        session.add(Lead(
            lead_id=f"L{i+1:04d}",
            company_size=random.choice(SIZES),
            industry=random.choice(INDUSTRIES),
            region=random.choice(REGIONS),
            source=random.choice(SOURCES),
            date=random_date()
        ))
    print(f"✅ {count} leads inserted.")

def seed_deals(session, count=80):
    for i in range(count):
        size = random.choice(SIZES)
        session.add(Deal(
            deal_id=f"D{i+1:04d}",
            company_size=size,
            industry=random.choice(INDUSTRIES),
            deal_value=random.randint(5000, 100000),
            segment=size,
            close_date=random_date(),
            rep=random.choice(REPS)
        ))
    print(f"✅ {count} deals inserted.")

def seed_usage(session, count=120):
    for i in range(count):
        session.add(Usage(
            user_id=f"U{i+1:04d}",
            company_size=random.choice(SIZES),
            industry=random.choice(INDUSTRIES),
            feature_used=random.choice(FEATURES),
            session_count=random.randint(1, 50),
            date=random_date()
        ))
    print(f"✅ {count} usage records inserted.")

if __name__ == "__main__":
    init_db()
    with Session(engine) as session:
        seed_leads(session)
        seed_deals(session)
        seed_usage(session)
        session.commit()
    print("🎉 Mock data seeded successfully!")