
from flask import Blueprint, jsonify, request
from models import db, Record
from utils import role_required
from sqlalchemy import func

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard/summary')
@role_required(['admin', 'analyst'])
def summary():
    # Basic totals (ignoring deleted records)
    income = db.session.query(func.sum(Record.amount)).filter_by(type='income', is_deleted=False).scalar() or 0
    expense = db.session.query(func.sum(Record.amount)).filter_by(type='expense', is_deleted=False).scalar() or 0
    
    # Category wise totals (ignoring deleted records)
    category_totals = db.session.query(
        Record.category, 
        Record.type,
        func.sum(Record.amount)
    ).filter_by(is_deleted=False).group_by(Record.category, Record.type).all()
    
    categories = {}
    for cat, type, total in category_totals:
        if cat not in categories:
            categories[cat] = {"income": 0, "expense": 0}
        categories[cat][type] = total

    # Recent activity (last 5 entries, ignoring deleted)
    recent_records = Record.query.filter_by(is_deleted=False).order_by(Record.id.desc()).limit(5).all()
    recent = [{
        "id": r.id,
        "amount": r.amount,
        "type": r.type,
        "category": r.category,
        "date": r.date
    } for r in recent_records]

    # Simple monthly trends (grouping by substring of date 'YYYY-MM', ignoring deleted)
    monthly_trends = db.session.query(
        func.substr(Record.date, 1, 7).label('month'),
        Record.type,
        func.sum(Record.amount)
    ).filter_by(is_deleted=False).group_by('month', Record.type).order_by('month').all()
    
    trends = {}
    for month, type, total in monthly_trends:
        if month not in trends:
            trends[month] = {"income": 0, "expense": 0}
        trends[month][type] = total

    return jsonify({
        "summary": {
            "total_income": income,
            "total_expense": expense,
            "net_balance": income - expense
        },
        "category_wise": categories,
        "recent_activity": recent,
        "monthly_trends": trends
    })
