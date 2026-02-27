from sql_database.tables import DocImages

class Resources(object):
    def all(self):
        res = DocImages().query.all()
        return res
    
    def by_id(self, id):
        res = DocImages().query.filter_by(id=id)
        return res
    
    def by_name(self, name):
        res = DocImages().query.filter_by(name=name)
        return res