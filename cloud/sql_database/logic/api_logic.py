from sql_database.driver import api, db, Resource, fields, reqparse, marshal_with, request, jsonify
from sql_database.tables import DocImages
from sql_database.logic import web_logic as gets
from sql_database.docs import __doc__, __methods__, __author__
import json

img_fields = {"id": fields.Integer, "name": fields.String, "description": fields.String, "data": fields.String}
img_fields_down = {"context": fields.Integer, "data": fields.String, "description": fields.String}
use_img_fields = {"id": fields.Integer, "name": fields.String, "description": fields.String, "data": fields.String}
use_api_fields = {"author": fields.String, "endpoints_usage_guide": fields.String, "supported_methods": fields.String}
remote_fields = {"data": fields.String, "endpoints_usage_guide": fields.String, "supported_methods": fields.String}

class TestingLogic(Resource):
    @marshal_with(img_fields)
    def get(self):
        return DocImages().query.all()
    
    def post(self):
        img_arg = reqparse.RequestParser()
        img_args = img_arg.add_argument("name", required=True, type=str, help="name can't be blank")
        img_args = img_arg.add_argument("data", type=str, required=True, help="image data can't be blank")
        img_args = img_arg.add_argument("description", type=str, help="description can be empty")
        img_arg = img_args.parse_args()
        
        image = DocImages(name=img_arg["name"], data=img_arg["data"], description=img_arg["description"])
        try:
            db.session.add(image)
            db.session.commit()
            return {"message": "request processed successfully image saved, thank you"}
        except:
            return {"message": "request could not be processed please try changing the image name"}
        
           
class ImageGetter(Resource):
    @marshal_with(img_fields)
    def get(self, id):
        image = DocImages().query.filter_by(id=id).first()
        return image, 200
    
    @marshal_with(img_fields)
    def post(self, id):
        image = DocImages().query.filter_by(id=id).first()
        return image, 200
    
    
class UsageImageGetter(Resource):
    @marshal_with(use_img_fields)
    def get(self, id):
        image = DocImages().query.filter_by(id=id).first()
        return image, 200
    
    @marshal_with(use_img_fields)
    def post(self, id):
        image = DocImages().query.filter_by(id=id).first()
        return image, 200
    
class APIUsageGetter(Resource):
    @marshal_with(use_api_fields)
    def get(self):
        retr = {"endpoints_usage_guide": __doc__, "supported_methods": __methods__, "author": __author__}
        return retr, 200
    
    @marshal_with(use_api_fields)
    def post(self):
        retr = {"endpoints_usage_guide": __doc__, "supported_methods": __methods__, "author": __author__}
        return retr, 200

class RemoteSync(Resource):
    def get(self):
        return {"message": "up and running"}
    
    def post(self):
        req = request.json
        if req["context"] == "sync":
            for image in range(len(req["data"])):
                try:
                    one = DocImages(name=req["data"][image]["name"], description=req["data"][image]["description"], data=req["data"][image]["data"])
                    db.session.add(one)
                    try:
                        db.session.commit()
                        return {"message": f"uploaded {one} successfully => syncing..."}
                        
                    except:
                        db.session.rollback()
                except:
                    two = DocImages.query.filter_by(name=req["data"][image]["name"]).first()
                    
                    two.name = req["data"][image]["name"]
                    two.data = req["data"][image]["data"]
                    two.description = req["data"][image]["description"]
                    
                    try:
                        db.session.commit()
                        return {"message": "updated successfully => syncing..."}

                    except:
                        db.session.rollback()
                        return {"message": "failed updating => retrying..."}

                        
        else:
            return "request failed => communication problem"
        
class Downlinker(Resource):
    def get(self):
        docs = DocImages().query.all()
        return {"context": "sync", "data": TestingLogic().get()}