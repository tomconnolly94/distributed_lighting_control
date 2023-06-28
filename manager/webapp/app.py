#!..//venv/bin/python

# external dependencies
from flask import Flask, request, Response, send_from_directory
from dotenv import load_dotenv
from os.path import join, dirname
import os
import json

# internal dependencies
from server.controllers.PageServer import serveIndex
from server.controllers.DataServer import updateColour, toggleActivation, getCurrentStatesOfSystem

#create app
app = Flask(__name__, template_folder="client")

# load env file
dotenv_path = join(dirname(__file__), '.env')
load_dotenv(dotenv_path)

def getResponse(errorCode, errorMessage):
    return Response(errorMessage, status=errorCode, mimetype="text/html") 


@app.route("/", methods=["GET"])
def index():
    return serveIndex()


@app.route("/favicon.ico", methods=["GET"])
def favicon():
    return send_from_directory(os.path.join(app.root_path, 'client/images'),
                          'favicon.ico', mimetype='image/vnd.microsoft.icon')


@app.route("/updateColour", methods=["GET"])
def UpdateColour():
    newColour = request.args.get('colour', default = "#FF0000", type = str)
    print(f"Colour update received, new colour: '{newColour}'")
    updateColour(newColour)
    return Response(response="Received",
                    status=200,
                    mimetype="text/plain")


@app.route("/toggleActivation", methods=["GET"])
def ToggleActivation():
    activation = request.args.get('activate', default = False, type = bool)
    print(f"Toggle activation received, new state: '{activation}'")
    toggleActivation(activation)
    return Response(response="Received",
                    status=200,
                    mimetype="text/plain")


@app.route("/currentState", methods=["GET"])
def GetCurrentState():
    print(f"GetCurrentState request received")
    workersCurrentStates: 'list[str]' = getCurrentStatesOfSystem()
    workersCurrentStates: 'list[str]' = {
        "active": False,
        "rgbValue": "#00ff00"
    }

    return Response(response=json.dumps(workersCurrentStates),
                    status=200,
                    mimetype="application/json")

if __name__ == "__main__":
    app.run(host="0.0.0.0")
