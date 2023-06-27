#!..//venv/bin/python

# external dependencies
from flask import Flask, request, Response

# internal dependencies
from server.interfaces.HardwareInterface import updateColour

#create app
app = Flask(__name__, template_folder="client")



@app.route("/updateColour", methods=["GET"])
def UpdateColour():
    newColour = request.args.get('colour', default = "#FF0000", type = str)
    print(f"Colour update received, new colour: '{newColour}'")
    updateColour(newColour)
    return Response(response="Received",
                    status=200,
                    mimetype="text/javascript")





if __name__ == "__main__":
    app.run(host="0.0.0.0")
