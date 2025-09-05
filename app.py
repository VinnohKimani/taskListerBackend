import os
from flask import Flask
from flask_restful import Api
from flask_migrate import Migrate
from models import db
from extensions import bcrypt
from flask_jwt_extended import JWTManager
from datetime import timedelta
from dotenv import load_dotenv

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///taskLister.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=1)
app.config["SQLALCHEMY_ECHO"] = True
app.config["BUDDLE_ERRORS"] = True

api = Api(app)
jwt = JWTManager(app)
load_dotenv()

Migrate = Migrate(app, db)

db.init_app(app)
bcrypt.init_app(app)
