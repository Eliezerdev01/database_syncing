from sql_database.driver import api
from sql_database.logic import api_logic as res

#api endpoints accesed by [POST, GET]
api.add_resource(res.TestingLogic, "/api/")
api.add_resource(res.ImageGetter, "/api/get/<int:id>")
api.add_resource(res.UsageImageGetter, "/api/use/<int:id>")
api.add_resource(res.APIUsageGetter, "/api/docs/")
api.add_resource(res.RemoteSync, "/api/sync/")
api.add_resource(res.Downlinker, "/api/sync/downlinker/")