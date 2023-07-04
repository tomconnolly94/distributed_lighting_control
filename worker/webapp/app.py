#!..//venv/bin/python

# external dependencies
from flask import Flask, request, Response
import json

# internal dependencies
from server.interfaces.HardwareInterface import HardwareInterface

#create app
app = Flask(__name__, template_folder="client")
hardwareInterface = HardwareInterface() # create the stateful hardware interface


@app.route("/updateColour", methods=["GET"])
def UpdateColour():
    newColour = request.args.get('colour', default = "#FF0000", type = str)
    print(f"Colour update received, new colour: '{newColour}'")
    hardwareInterface.updateColour(newColour)
    return Response(response=json.dumps({"message": "Received"}),
                    status=200,
                    mimetype="application/json")


@app.route("/toggleActivation", methods=["GET"])
def ToggleActivation():
    activation = request.args.get('activate', default = "False", type = str)
    activationBool = activation.lower() in ["True", "true"]
    print(f"Toggle activation received, new state: '{activationBool}'")
    hardwareInterface.toggleActivation(activationBool)
    return Response(response=json.dumps({"message": "Received"}),
                    status=200,
                    mimetype="application/json")


@app.route("/currentState", methods=["GET"])
def GetCurrentState():
    print(f"GetCurrentState request received")
    workersCurrentState: 'list[str]' = hardwareInterface.getCurrentStateOfHardware()

    return Response(response=json.dumps(workersCurrentState),
                    status=200,
                    mimetype="application/json")


if __name__ == "__main__":
    app.run(host="0.0.0.0")
