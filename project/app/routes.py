from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models import Task
from app.schemas import TaskSchema
from sqlalchemy import select

api_bp = Blueprint('api', __name__)
task_schema = TaskSchema()
tasks_schema = TaskSchema(many=True)

@api_bp.route('/tasks', methods=['GET'])
def get_tasks():
    stmt = select(Task)
    tasks = db.session.execute(stmt).scalars().all()
    return jsonify(tasks_schema.dump(tasks)), 200

@api_bp.route('/tasks', methods=['POST'])
def create_task():
    json_data = request.get_json()
    
    try:
        data = task_schema.load(json_data)
    except Exception as e:
        return jsonify({'lỗi': 'Dữ liệu không hợp lệ'}), 400

    new_task = Task(title=data.title)
    
    db.session.add(new_task)
    db.session.commit()
    
    return jsonify(task_schema.dump(new_task)), 201


@api_bp.route('/tasks/<int:task_id>', methods=['PATCH'])
def update_task(task_id):
    task = db.session.get(Task, task_id)
    
    if not task:
        return jsonify({'message': 'Không tìm thấy công việc này!'}), 404
        
    json_data = request.get_json()
    
    try:
        task_schema.load(json_data, instance=task, partial=True)
    except Exception as e:
        return jsonify({'errors': 'Dữ liệu không hợp lệ'}), 422
        
    db.session.commit()
    
    return jsonify(task_schema.dump(task)), 200

@api_bp.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    task = db.session.get(Task, task_id)
    
    if not task:
        return jsonify({'message': 'Không tìm thấy công việc này!'}), 404
        
    db.session.delete(task)
    db.session.commit()
    
    return '', 204