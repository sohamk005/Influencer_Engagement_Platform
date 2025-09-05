from flask import Flask
from backend.models import *
from backend.api_controllers import api

app=None

def init_app():
    app=Flask(__name__)
    app.debug=True
    app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///appdb.sqlite3"
    app.app_context().push() 
    db.init_app(app) 
    api.init_app(app)
    print("Application started....")
    return app

app=init_app()
from backend.controllers import *

if __name__=="__main__":
    app.run()
    