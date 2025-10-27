#!..//venv/bin/python

# external dependencies
from flask import Flask, request, Response, send_from_directory
from dotenv import load_dotenv
from os.path import join, dirname
import os
import json
import sys
import logging

# internal dependencies
from server.controllers.PageServer import serveIndex
from server.controllers.DataServer import (
    updateColour,
    toggleActivation,
    getCurrentStatesOfSystem,
    toggleVideoEdgerActivation,
)

sys.path.insert(1, "../../")
from common.controllers import LoggingController

# create app
app = Flask(__name__, template_folder="client")

# load env file
dotenv_path = join(dirname(__file__), ".env")
load_dotenv(dotenv_path)


LoggingController.initLogging()


def getResponse(errorCode, errorMessage):
    return Response(errorMessage, status=errorCode, mimetype="text/html")


@app.route("/", methods=["GET"])
def index():
    return serveIndex()


@app.route("/favicon.ico", methods=["GET"])
def favicon():
    return send_from_directory(
        os.path.join(app.root_path, "client/images"),
        "favicon.ico",
        mimetype="image/vnd.microsoft.icon",
    )


@app.route("/updateColour", methods=["GET"])
def UpdateColour():
    newColour = request.args.get("colour", default="FF0000", type=str)

    logging.info(f"Colour update received, new colour: '{newColour}'")
    updateColour(newColour)
    return Response(response="Received", status=200, mimetype="text/plain")


@app.route("/toggleActivation", methods=["GET"])
def ToggleActivation():
    activation = request.args.get("activate", default="False", type=str)
    activationBool = activation.lower() in ["True", "true"]
    logging.info(f"Toggle activation received, new state: '{activationBool}'")
    toggleActivation(activationBool)
    return Response(response="Received", status=200, mimetype="text/plain")


@app.route("/currentState", methods=["GET"])
def GetCurrentState():
    logging.info(f"GetCurrentState request received")
    workersCurrentStates: "list[str]" = getCurrentStatesOfSystem()

    return Response(
        response=json.dumps(workersCurrentStates),
        status=200,
        mimetype="application/json",
    )


@app.route("/toggleVideoEdgerActivation", methods=["GET"])
def ToggleVideoEdgerActivation():
    activation = request.args.get("activate", default="False", type=str)
    activationBool = activation.lower() in ["True", "true"]
    logging.info(f"Toggle activation received, new state: '{activationBool}'")
    toggleVideoEdgerActivation(activationBool)
    return Response(response="Received", status=200, mimetype="text/plain")


if __name__ == "__main__":
    app.run(host="0.0.0.0")
