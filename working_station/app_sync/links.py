from app_sync.offline_app import serv as link, request, to, db
from app_sync.models import DocImages

@link.route("/")
def landing():
    return to("index.html")

@link.route("/new", methods=["POST", "GET"])
def new_image():
    if request.method == "GET":
        print(request.args.get("name"))
        return to("new_image.html")
    
    elif request.method == "POST":
        req = request.json
        if req["data"] in ['', ' ', None, "  ", True, False]:
            return {"error": "Please supply data below to continue", "status": "ative"}
        
        if req["name"] in ['', ' ', None, "  ", True, False]:
            return {"error": "Please supply data below to continue", "status": "ative"}
        
        if req["description"] in ['', ' ', None, "  ", True, False]:
            return {"error": "Please supply data below to continue", "status": "ative"}
        
        image = DocImages(name=req["name"], data=req["data"], description=req["description"])
        db.session.add(image)
        try:
            db.session.commit()
            return {"message": "Saved succesfully", "status": "ative"}
        except:
            return {"error": "Already exists", "status": "ative"}
    else: 
        return {"message": "Save failed, check your data integrity, try again", "status": "ative"}