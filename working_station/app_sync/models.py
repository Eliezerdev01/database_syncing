from app_sync.offline_app import db

class DocImages(db.Model):
    __tablename__ = "images"
    id = db.Column("id", db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    data = db.Column(db.String, unique=True)
    description = db.Column(db.String(200))
    
    def to_json(self):
        return {"name": self.name, "data": self.data, "description": self.description}