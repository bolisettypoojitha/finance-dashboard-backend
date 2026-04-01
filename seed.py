from app import app
from models import db, User, Record
from datetime import datetime, timedelta

def seed_data():
    with app.app_context():
        # Clear existing data
        db.drop_all()
        db.create_all()

        # Create Users
        users = [
            User(name="Admin User", email="admin@example.com", role="admin", is_active=True),
            User(name="Analyst User", email="analyst@example.com", role="analyst", is_active=True),
            User(name="Viewer User", email="viewer@example.com", role="viewer", is_active=True),
            User(name="Inactive Admin", email="inactive@example.com", role="admin", is_active=False)
        ]
        
        for u in users:
            db.session.add(u)

        # Create Financial Records
        categories = ["Salary", "Rent", "Groceries", "Entertainment", "Freelance", "Utilities"]
        today = datetime.now()
        
        records = [
            Record(amount=5000, type="income", category="Salary", date=today.strftime("%Y-%m-%d"), notes="Monthly salary"),
            Record(amount=1200, type="expense", category="Rent", date=today.strftime("%Y-%m-%d"), notes="Monthly rent"),
            Record(amount=300, type="expense", category="Groceries", date=(today - timedelta(days=1)).strftime("%Y-%m-%d")),
            Record(amount=150, type="expense", category="Entertainment", date=(today - timedelta(days=2)).strftime("%Y-%m-%d")),
            Record(amount=800, type="income", category="Freelance", date=(today - timedelta(days=5)).strftime("%Y-%m-%d")),
            Record(amount=100, type="expense", category="Utilities", date=(today - timedelta(days=30)).strftime("%Y-%m-%d")),
            Record(amount=4500, type="income", category="Salary", date=(today - timedelta(days=30)).strftime("%Y-%m-%d"))
        ]
        
        for r in records:
            db.session.add(r)

        db.session.commit()
        print("Database seeded successfully!")

if __name__ == "__main__":
    seed_data()
