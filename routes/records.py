
from flask import Blueprint, request, jsonify
from models import db, Record
from utils import role_required

record_bp = Blueprint('records', __name__)

@record_bp.route('/records', methods=['POST'])
@role_required(['admin'])
def create_record():
    data = request.json
    if not data or 'amount' not in data or 'type' not in data or 'category' not in data or 'date' not in data:
        return jsonify({"error": "Missing required fields"}), 400
    
    if data['type'] not in ['income', 'expense']:
        return jsonify({"error": "Invalid record type. Must be 'income' or 'expense'"}), 400
    
    if data['amount'] <= 0:
        return jsonify({"error": "Amount must be positive"}), 400

    record = Record(
        amount=data['amount'],
        type=data['type'],
        category=data['category'],
        date=data['date'],
        notes=data.get('notes', '')
    )
    db.session.add(record)
    db.session.commit()
    return jsonify({"message": "Record created", "id": record.id}), 201

@record_bp.route('/records', methods=['GET'])
@role_required(['admin', 'analyst', 'viewer'])
def get_records():
    # Filtering (always hide deleted records)
    query = Record.query.filter_by(is_deleted=False)
    
    type_filter = request.args.get('type')
    if type_filter:
        query = query.filter_by(type=type_filter)
        
    category_filter = request.args.get('category')
    if category_filter:
        query = query.filter_by(category=category_filter)
        
    date_filter = request.args.get('date')
    if date_filter:
        query = query.filter_by(date=date_filter)

    # Search (notes or category)
    search_query = request.args.get('q')
    if search_query:
        query = query.filter(
            (Record.notes.ilike(f'%{search_query}%')) | 
            (Record.category.ilike(f'%{search_query}%'))
        )

    # Sorting
    query = query.order_by(Record.date.desc(), Record.id.desc())

    # Pagination
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    
    records = pagination.items
    
    return jsonify({
        "records": [{
            "id": r.id,
            "amount": r.amount,
            "type": r.type,
            "category": r.category,
            "date": r.date,
            "notes": r.notes
        } for r in records],
        "total": pagination.total,
        "pages": pagination.pages,
        "current_page": pagination.page
    })

@record_bp.route('/records/<int:record_id>', methods=['GET'])
@role_required(['admin', 'analyst', 'viewer'])
def get_record(record_id):
    record = Record.query.filter_by(id=record_id, is_deleted=False).first_or_404()
    return jsonify({
        "id": record.id,
        "amount": record.amount,
        "type": record.type,
        "category": record.category,
        "date": record.date,
        "notes": record.notes
    })

@record_bp.route('/records/<int:record_id>', methods=['PUT'])
@role_required(['admin'])
def update_record(record_id):
    record = Record.query.filter_by(id=record_id, is_deleted=False).first_or_404()
    data = request.json
    
    if 'amount' in data:
        if data['amount'] <= 0:
            return jsonify({"error": "Amount must be positive"}), 400
        record.amount = data['amount']
    
    if 'type' in data:
        if data['type'] not in ['income', 'expense']:
            return jsonify({"error": "Invalid record type"}), 400
        record.type = data['type']
        
    if 'category' in data: record.category = data['category']
    if 'date' in data: record.date = data['date']
    if 'notes' in data: record.notes = data['notes']
    
    db.session.commit()
    return jsonify({"message": "Record updated"})

@record_bp.route('/records/<int:record_id>', methods=['DELETE'])
@role_required(['admin'])
def delete_record(record_id):
    record = Record.query.filter_by(id=record_id, is_deleted=False).first_or_404()
    # Soft delete
    record.is_deleted = True
    db.session.commit()
    return jsonify({"message": "Record deleted (soft delete)"})
