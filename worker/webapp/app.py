#!..//venv/bin/python

# external dependencies
from flask import Flask, request, Response
import json
import sys
import logging
import os
import threading

# importing necessary functions from dotenv library
from dotenv import load_dotenv

# loading variables from .env file
load_dotenv()

# internal dependencies
from server.interfaces.HardwareInterface import HardwareInterface
from videoBacklightingExperiment.videoEdger import runFullVideoExtraction

sys.path.insert(1, "../../")
from common.controllers import LoggingController

LoggingController.initLogging()

# create app
app = Flask(__name__)
hardwareInterface = HardwareInterface()  # create the stateful hardware interface



# @app.after_request
# def add_header(r):
#     r.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
#     r.headers["Pragma"] = "no-cache"
#     r.headers["Expires"] = "0"
#     r.headers["Cache-Control"] = "public, max-age=0"
#     return r


@app.route("/updateColour", methods=["GET"])
def UpdateColour():
    newColour = request.args.get("colour", default="#FF0000", type=str)
    logging.info(f"Colour update received, new colour: '{newColour}'")
    hardwareInterface.updateColour(newColour)
    return Response(
        response=json.dumps({"message": "Received"}),
        status=200,
        mimetype="application/json",
    )


@app.route("/toggleActivation", methods=["GET"])
def ToggleActivation():
    activation = request.args.get("activate", default="False", type=str)
    activationBool = activation.lower() in ["True", "true"]
    logging.info(f"Toggle activation received, new state: '{activationBool}'")
    hardwareInterface.toggleActivation(activationBool)
    return Response(
        response=json.dumps({"message": "Received"}),
        status=200,
        mimetype="application/json",
    )


@app.route("/currentState", methods=["GET"])
def GetCurrentState():
    logging.info(f"GetCurrentState request received")
    workersCurrentState: "list[str]" = hardwareInterface.getCurrentStateOfHardware()

    return Response(
        response=json.dumps(workersCurrentState),
        status=200,
        mimetype="application/json",
    )


exit_event = threading.Event()
videoExtractingIsRunning = False


@app.route("/toggleVideoEdgerActivation", methods=["GET"])
def toggleVideoEdgerActivation():
    logging.info(f"toggleVideoEdgerActivation request received")

    exit_event.clear()
    t = threading.Thread(target=runFullVideoExtraction, args=(exit_event,), daemon=True)

    if videoExtractingIsRunning:
        try:
            logging.info(f"Video extraction stopping.")
            exit_event.set()
            videoExtractingIsRunning = False
            hardwareInterface.toggleActivation(True)
        except Exception as e:
            print(e)
    else:
        logging.info(f"Video extraction starting.")
        hardwareInterface.toggleActivation(False)
        t.start()
        videoExtractingIsRunning = True

    return Response(
        response=json.dumps({"videoExtractingIsRunning": videoExtractingIsRunning}),
        status=200,
        mimetype="application/json",
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0")
