#!/venv/bin/python

# external dependencies
import json
import os
import subprocess

# internal dependencies
from server.interfaces.WorkerInterface import sendNewColourToWorkers, toggleWorkerActivation, getWorkerStates

def updateColour(newColour: str):
    sendNewColourToWorkers(newColour)


def toggleActivation(active: bool):
    toggleWorkerActivation(active)


def getCurrentStatesOfSystem():
    workersCurrentStates = getWorkerStates()

    # detect inconsistent state and repair it by activating all leds
    stateIsConsistent = all(state["active"] == workersCurrentStates.values()[0]["active"] for state in workersCurrentStates.values())

    if not stateIsConsistent:
        toggleActivation(True)
        workersCurrentStates = getWorkerStates()

    print(workersCurrentStates.values())

    # all workers should be synchronised now so returning the first result represents every worker
    return None
    return workersCurrentStates.values()[0]
