from sql_database.driver import db

# A model to the table => containing my images
class DocImages(db.Model):
    __tablename__ = "images"
    id = db.Column("id", db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    data = db.Column(db.String, unique=True)
    description = db.Column(db.String(200))
    
    def to_json(self):
        return {"image": self.name, "data": self.data, "descrition": self.description}