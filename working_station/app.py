from app_sync.offline_app import serv, db
from app_sync.models import *
from app_sync.links import *
import threading
import requests
import time 

class OnlineChecker(object):
    """ Checks if the api sync/is Listening if not retries = 0: starts incrementing += 1 """
    def __init__(self): self.retries = 0
    
    """ tries to contact our api sync/to see the response if no => unreachable :else True """
    def response(self):
        try:
            self.req = requests.get("http://localhost:5000/api/sync/")
            time.sleep(1)
            if self.req.status_code == 200:
                self.retries = 0
                return True
            else: return False
        except:
            # retry connecting and counting total retrials attempted
            self.retries += 1
            print("offline::", f"Server not reachable, establishing new connection... <retries {self.retries}>")
            time.sleep(3)
            return False
class UplinkSyncing():
    """ Does the uploading, syncing and fetching of requested information to-from the api sync/"""
    def upload(self, OnLine, data):
        if OnLine:
            try:
                send = requests.post("http://localhost:5000/api/sync/", headers={"Content-Type": "application/json"}, json=data)
                time.sleep(1)
                print(send.json()["message"])
            except: print("syncing globally => to pull any changes...")
    def download(self):
        try:
            req = requests.get("http://localhost:5000/api/sync/downlinker/").json()
        except:
            req = {"context": "undefined"}
        if req["context"] == "sync":
            for image in range(len(req["data"])):
                try:
                    with serv.app_context():
                        one = DocImages(name=req["data"][image]["name"], description=req["data"][image]["description"], data=req["data"][image]["data"])
                        db.session.add(one)
                        try:
                            db.session.commit()
                            print("downloading ", one)
                            return {"message": "uploaded successfully => syncing..."}
                        
                        except:
                            db.session.rollback()                            
                except:
                    with serv.app_context():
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
            pass

class BackgroundMonitoringTasks(object):
    app = OnlineChecker()
    up = UplinkSyncing()
    def __init__(self, url="http://localhost:5000/api/sync/"):
        while self.app.response:
            with serv.app_context():
                docs = DocImages().query.all()
            self.up.upload(self.app.response(), {"context": "sync", "data": [doc.to_json() for doc  in docs]})
            self.up.download()
 
def thread_manager():
    thread = threading.Thread(target=BackgroundMonitoringTasks, daemon=True)    
    thread.start()
    serv.run(host="0.0.0.0", port=8000, debug=False)
    thread.join()
    
if __name__=="__main__":
    with serv.app_context(): 
        db.create_all()
        thread_manager()