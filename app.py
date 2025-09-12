import os
from flask import Flask
from flask_restful import Api
from flask_migrate import Migrate
from models import db
from extensions import bcrypt
from flask_jwt_extended import JWTManager
from datetime import timedelta
from dotenv import load_dotenv
from flask_cors import CORS
from Resources.users import SignUpResource, LoginResource, UsersResource
from Resources.tasks import TaskResource

load_dotenv()
app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=1)
app.config["SQLALCHEMY_ECHO"] = True
app.config["BUNDLE_ERRORS"] = True

api = Api(app)
jwt = JWTManager(app)
CORS(
    app,
    resources={r"/*": {"origins": "https://effortless-truffle-89736d.netlify.app/"}},
    supports_credentials=True,
)

migrate = Migrate(app, db)
db.init_app(app)
bcrypt.init_app(app)

api.add_resource(SignUpResource, "/signup")
api.add_resource(LoginResource, "/login")
api.add_resource(UsersResource, "/users", "/users/<int:user_id>")
api.add_resource(TaskResource, "/tasks", "/tasks/<int:task_id>")
