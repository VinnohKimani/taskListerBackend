import re
from flask import request

from flask_restful import Resource, reqparse, abort
from flask_jwt_extended import (
    create_access_token,
    jwt_required,
    get_jwt_identity,
)
from models import User, db
from app import bcrypt
from email_validator import validate_email, EmailNotValidError


def validate_password(password: str):
    # Minimum 8 characters
    if len(password) < 8:
        abort(400, message="Password must be at least 8 characters long")

    # At least one uppercase
    if not re.search(r"[A-Z]", password):
        abort(400, message="Password must contain at least one uppercase letter")

    # At least one lowercase
    if not re.search(r"[a-z]", password):
        abort(400, message="Password must contain at least one lowercase letter")

    # At least one digit
    if not re.search(r"\d", password):
        abort(400, message="Password must contain at least one digit")

    # At least one special character
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        abort(400, message="Password must contain at least one special character")

    return True


class SignUpResource(Resource):
    def __init__(self):
        self.parser = reqparse.RequestParser()
        self.parser.add_argument(
            "first_name", type=str, required=True, help="First name is required"
        )
        self.parser.add_argument(
            "last_name", type=str, required=True, help="Last name is required"
        )
        self.parser.add_argument(
            "email", type=str, required=True, help="Email is required"
        )
        self.parser.add_argument("role", type=str, required=False)

        self.parser.add_argument(
            "password", type=str, required=True, help="Password is required"
        )

    def post(self):
        data = self.parser.parse_args()
        # data = request.get_json()

        try:
            valid_email = validate_email(data["email"]).email
        except EmailNotValidError as e:
            abort(400, message=str(e))

        # Checking if email exits
        if User.query.filter_by(email=valid_email).first():
            abort(400, message="Email already registered")

        validate_password(data["password"])
        hashed_password = bcrypt.generate_password_hash(data["password"]).decode(
            "utf-8"
        )

        role = data.get("role")

        new_user = User(
            first_name=data["first_name"],
            last_name=data["last_name"],
            email=valid_email,
            role=role,
        )

        new_user.password = hashed_password

        db.session.add(new_user)
        db.session.commit()
        token = create_access_token(identity=new_user.id)

        return {
            "message": "SignUp successfull",
            "access_token": token,
        }, 201


class LoginResource(Resource):
    def __init__(self):
        self.parser = reqparse.RequestParser()
        self.parser.add_argument(
            "email", type=str, required=True, help="Email is required"
        )
        self.parser.add_argument(
            "password", type=str, required=True, help="Password is required"
        )

    def post(self):
        data = self.parser.parse_args()
        user = User.query.filter_by(email=data["email"]).first()

        if user is None or not bcrypt.check_password_hash(
            user.password, data["password"]
        ):
            abort(401, message="Invalid email or password")

        token = create_access_token(identity=user.id)

        return {
            "message": "Login successful",
            "user": user.to_dict(),
            "access_token": token,
        }, 200


# Admins resource for users
class UsersResource(Resource):
    @jwt_required()
    def get(self, user_id=None):
        """
        If user_id is provided -> return that user.
        If not -> return all users.
        """
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)

        if user_id:
            user = User.query.get(user_id)
            if not user:
                abort(404, message="User not found")
            return {
                "id": user.id,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "email": user.email,
                "role": user.role,
            }, 200

        if current_user.role != "admin":
            abort(403, message="Admins only")

        users = User.query.all()
        return [
            {
                "id": user.id,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "email": user.email,
                "role": user.role,
            }
            for user in users
        ], 200

    @jwt_required()
    def delete(self, user_id):
        """Delete a user (only admin )."""
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)

        user = User.query.get(user_id)
        if not user:
            abort(404, message="User not found")

        if current_user.role != "admin":
            abort(403, message="Unauthorized to delete this user")

        db.session.delete(user)
        db.session.commit()
        return {"message": "User deleted successfully"}, 200
