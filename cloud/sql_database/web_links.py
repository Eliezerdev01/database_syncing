from sql_database.driver import app, db, to, request
from sql_database.logic import web_logic as gets
from sql_database import docs

@app.route("/")
def landing():
    resource = gets.Resources().all()
    return to("index.html", data=resource, results=f"all <{len(resource)}>", query="none")

@app.route("/<int:id>")
def get_by_id(id):
    resource = gets.Resources().by_id(id)
    return to("index.html", data=resource, results=f"filtered", query=f"by_id <{id}>" )

@app.route("/<string:name>")
def get_by_name(name):
    resource = gets.Resources().by_name(name)
    return to("index.html", data=resource, results=f"filtered", query=f"by_name '{name}'")

@app.route("/docs")
def usage():
    return to("index.html", doc=docs)