# python support modules
from flask_sqlalchemy import SQLAlchemy
from flask_restful import Resource, Api, marshal_with, fields, reqparse
from datetime import datetime
from flask import Flask, request, render_template as to, jsonify

# user-defined modules
from sql_database import config

# instanciationg objects``
app = Flask(__name__)
app.config.from_object(config.Config)

api = Api(app)

db = SQLAlchemy(app)