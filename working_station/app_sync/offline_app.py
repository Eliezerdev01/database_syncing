from flask_sqlalchemy import SQLAlchemy
from app_sync import config 
from flask import Flask, request, render_template as to

serv = Flask(__name__)
serv.config.from_object(config.Config)

db = SQLAlchemy(serv)