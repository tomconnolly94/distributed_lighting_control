#!/venv/bin/python

# external dependencies
import json
import os
import subprocess

# internal dependencies
from server.interfaces.WorkerInterface import sendNewColourToWorkers

def updateColour(newColour):
    sendNewColourToWorkers(newColour)