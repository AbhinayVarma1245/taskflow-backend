from flask import Blueprint, request, jsonify
from app.schemas.task_schema import TaskSchema
from app.repositories.task_repository import TaskRepository
from app.services.task_service import TaskService, InvalidTransition

task_bp = Blueprint("tasks", __name__)
schema = TaskSchema()

@task_bp.route("/", methods=["POST"])
def create_task():
    data = schema.load(request.json)
    task = TaskRepository.create(data)
    return schema.dump(task), 201

@task_bp.route("/", methods=["GET"])
def list_tasks():
    tasks = TaskRepository.get_all()
    return schema.dump(tasks, many=True)

@task_bp.route("/<int:task_id>/status", methods=["PATCH"])
def update_status(task_id):
    task = TaskRepository.get(task_id)
    if not task:
        return {"error":"Not found"},404

    new_status = request.json.get("status")
    try:
        TaskService.validate_transition(task.status, new_status)
    except InvalidTransition as e:
        return {"error":str(e)},400

    task.status = new_status
    TaskRepository.update(task)
    return schema.dump(task)
