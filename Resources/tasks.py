from flask_restful import Resource, reqparse
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Task


class TaskResource(Resource):
    parser = reqparse.RequestParser()
    parser.add_argument("task", type=str, required=True, help="Task is required")
    parser.add_argument("completed", type=bool, required=False, default=False)

    patch_parser = reqparse.RequestParser()
    patch_parser.add_argument("task", type=str, required=False)
    patch_parser.add_argument("completed", type=bool, required=False)

    @jwt_required()
    def get(self):
        """ "Getting all tasks for a logged in user"""
        user_id = get_jwt_identity()
        tasks = Task.query.filter_by(user_id=user_id).all()
        return [task.to_dict() for task in tasks], 200

    @jwt_required()
    def post(self):
        """creating a task"""
        data = self.parser.parse_args()
        user_id = get_jwt_identity()
        new_task = Task(
            task=data["task"], completed=data.get("completed", False), user_id=user_id
        )

        db.session.add(new_task)
        db.session.commit()

        return {"message": "Task added successfully", "task": new_task.to_dict()}, 201

    @jwt_required()
    def patch(self, task_id):
        """Upadting task(rule must be logged in)"""
        data = self.patch_parser.parse_args()
        user_id = get_jwt_identity()

        task = Task.query.filter_by(id=task_id, user_id=user_id).first()
        if not task:
            return {"message": "Task not found"}, 404

        """making partial updates"""
        if data.get("task") is not None:
            task.task = data["task"]
        if data.get("completed") is not None:
            task.completed = data["completed"]

        db.session.commit()

        return {"message": "Task updated successfuly", "task": task.to_dict()}, 200

    @jwt_required()
    def delete(self, task_id):
        """Deleting a task"""
        user_id = get_jwt_identity()
        task = Task.query.filter_by(id=task_id, user_id=user_id).first()

        if not task:
            return {"message": "Task not found or you are not authorised"}

        db.session.delete(task)
        db.session.commit()

        return {"message": "Task deleted successfully"}, 200
