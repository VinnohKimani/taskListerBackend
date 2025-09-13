from sqlalchemy import MetaData
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy_serializer import SerializerMixin
from datetime import datetime

naming_convention = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}

metadata = MetaData(naming_convention=naming_convention)

db = SQLAlchemy(metadata=metadata)


class User(db.Model, SerializerMixin):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(30), nullable=False)
    last_name = db.Column(db.String(30), nullable=False)
    email = db.Column(db.VARCHAR, nullable=False, unique=True)
    role = db.Column(
        db.Enum("admin", "user", name="user_roles"),
        nullable=False,
        server_default="user",
    )
    password = db.Column(db.VARCHAR, nullable=False)
    created_at = db.Column(db.DateTime(), default = datetime.utcnow())
    upadated_at = db.Column(
        db.DateTime(), default=datetime.utcnow, onupdate=datetime.utcnow
    )
    tasks = db.relationship("Task", back_populates="user", cascade="all, delete-orphan")
    # prevent recursion
    serialize_rules = ("-password", "-tasks.user")

class Task(db.Model, SerializerMixin):
    __tablename__ = "tasks"
    id = db.Column(db.Integer, primary_key=True)
    task = db.Column(db.Text, nullable=False)
    completed = db.Column(db.Boolean, default=False)
    # Each task belongs to a specific user
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    # relationship
    user = db.relationship("User", back_populates="tasks")

    serialize_rules = ("-user.tasks",)