# for more please reach out the author => dev.eliezer.media@gmail.com
# Documentation that will help whoever uses this code

"""
# `API ENDPOINTS USAGE`    

`/api/`  => the main/base url for api requests main purpose => testing    
`/api/get/<id>/`   => used for getting the image data    
`/api/use/<id>/`  => gets the image info including the data    
`/api/docs/`   =>  to get to know how the api endpoints are used    
`/api/sync/`  => for uploading to global db from local db    
`/api/downlinker/`  => downloading direct from global db to local    

# `ALL THE ROUTES DESCRIBED SUPPORT [POST, GET]`    ************
# Sample script    ------
`import requests    ------
request = requests.post("--url--/api/")    -----
response = request.json()    ------
print(response)`    ***************
"""
__author__ = "<dev.eliezer.media@gmail.com>"
__methods__ = ["POST", "GET"] 