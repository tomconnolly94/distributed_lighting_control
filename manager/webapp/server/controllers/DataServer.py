#!/venv/bin/python

# external dependencies
import logging

# internal dependencies
from server.interfaces.WorkerInterface import (
    sendNewColourToWorkers,
    toggleWorkerActivation,
    getWorkerStates,
    toggleWorkerVideoEdgerActivation,
)


def updateColour(newColour: str):
    sendNewColourToWorkers(newColour)


def toggleActivation(active: bool):
    toggleWorkerActivation(active)


def toggleVideoEdgerActivation(active: bool):
    toggleWorkerVideoEdgerActivation(active)


def getCurrentStatesOfSystem():
    workersCurrentStates = getWorkerStates()
    statesValues = list(workersCurrentStates.values())

    # detect inconsistent state and repair it by activating all leds
    stateIsConsistent = all(
        state["active"] == statesValues[0]["active"] for state in statesValues
    )

    logging.info(f"StateIsConsistent: {stateIsConsistent}")
    logging.info(f"Worker states: {statesValues}")

    # if not stateIsConsistent:
    #     toggleActivation(True)
    #     workersCurrentStates = getWorkerStates()
    #     statesValues = list(workersCurrentStates.values())

    # all workers should be synchronised now so returning the first result represents every worker
    if len(statesValues) < 1:
        return None
    return statesValues[0]
