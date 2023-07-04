#!..//venv/bin/python

# external dependencies
from flask import Flask, request, Response
import json
import sys
import logging

# internal dependencies
from server.interfaces.HardwareInterface import HardwareInterface
sys.path.insert(1, '../../')
from common.controllers import LoggingController


#create app
app = Flask(__name__, template_folder="client")
hardwareInterface = HardwareInterface() # create the stateful hardware interface

LoggingController.initLogging()


@app.route("/updateColour", methods=["GET"])
def UpdateColour():
    newColour = request.args.get('colour', default = "#FF0000", type = str)
    logging.info(f"Colour update received, new colour: '{newColour}'")
    hardwareInterface.updateColour(newColour)
    return Response(response=json.dumps({"message": "Received"}),
                    status=200,
                    mimetype="application/json")


@app.route("/toggleActivation", methods=["GET"])
def ToggleActivation():
    activation = request.args.get('activate', default = "False", type = str)
    activationBool = activation.lower() in ["True", "true"]
    logging.info(f"Toggle activation received, new state: '{activationBool}'")
    hardwareInterface.toggleActivation(activationBool)
    return Response(response=json.dumps({"message": "Received"}),
                    status=200,
                    mimetype="application/json")


@app.route("/currentState", methods=["GET"])
def GetCurrentState():
    logging.info(f"GetCurrentState request received")
    workersCurrentState: 'list[str]' = hardwareInterface.getCurrentStateOfHardware()

    return Response(response=json.dumps(workersCurrentState),
                    status=200,
                    mimetype="application/json")


if __name__ == "__main__":
    app.run(host="0.0.0.0")
