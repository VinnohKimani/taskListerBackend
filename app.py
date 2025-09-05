from flask import Flask
from flask_restful import Api
from flask_migrate import Migrate
from models import db

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///taskLister.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SQLALCHEMY_ECHO"] = True
app.config["BUDDLE_ERRORS"] = True

api = Api(app)

Migrate = Migrate(app, db)

db.init_app(app)
