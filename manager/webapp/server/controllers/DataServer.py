#!/venv/bin/python

# external dependencies
import json
import os
import subprocess

# internal dependencies
from server.interfaces.WorkerInterface import sendNewColourToWorkers, toggleWorkerActivation

def updateColour(newColour: str):
    sendNewColourToWorkers(newColour)


def toggleActivation(active: bool):
    toggleWorkerActivation(active)