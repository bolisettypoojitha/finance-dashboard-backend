import unittest
import json
from app import app
from models import db, User, Record

class FinanceApiTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
        self.client = app.test_client()
        with app.app_context():
            db.create_all()
            # Add a test admin
            admin = User(name="Admin", email="admin@test.com", role="admin")
            db.session.add(admin)
            db.session.commit()

    def tearDown(self):
        with app.app_context():
            db.session.remove()
            db.drop_all()

    def test_create_record_admin(self):
        payload = {
            "amount": 150.0,
            "type": "income",
            "category": "Bonus",
            "date": "2026-04-01",
            "notes": "Test bonus"
        }
        response = self.client.post('/records', 
                                    data=json.dumps(payload),
                                    content_type='application/json',
                                    headers={"role": "admin"})
        self.assertEqual(response.status_code, 201)
        self.assertIn(b"Record created", response.data)

    def test_create_record_unauthorized(self):
        payload = {"amount": 50.0, "type": "expense", "category": "Food", "date": "2026-04-01"}
        response = self.client.post('/records', 
                                    data=json.dumps(payload),
                                    content_type='application/json',
                                    headers={"role": "viewer"})
        self.assertEqual(response.status_code, 403)

    def test_get_dashboard_summary(self):
        with app.app_context():
            r1 = Record(amount=100, type="income", category="Gift", date="2026-04-01")
            r2 = Record(amount=40, type="expense", category="Food", date="2026-04-01")
            db.session.add_all([r1, r2])
            db.session.commit()

        response = self.client.get('/dashboard/summary', headers={"role": "analyst"})
        data = json.loads(response.data)
        self.assertEqual(data['summary']['total_income'], 100)
        self.assertEqual(data['summary']['total_expense'], 40)
        self.assertEqual(data['summary']['net_balance'], 60)

if __name__ == '__main__':
    unittest.main()
