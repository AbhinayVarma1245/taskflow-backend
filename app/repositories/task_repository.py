from app.models.task import Task
from app import db

class TaskRepository:

    @staticmethod
    def create(data):
        task = Task(**data)
        db.session.add(task)
        db.session.commit()
        return task

    @staticmethod
    def get(task_id):
        return Task.query.get(task_id)

    @staticmethod
    def get_all():
        return Task.query.all()

    @staticmethod
    def update(task):
        db.session.commit()
        return task
