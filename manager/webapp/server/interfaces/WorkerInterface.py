#!/venv/bin/python

# external dependencies
import requests
from requests import Response
import logging
import os


def sendNewColourToWorkers(newColour):
    sendRequestToWorkers("updateColour", {"colour": newColour})


def toggleWorkerActivation(active: bool):
    sendRequestToWorkers("toggleActivation", {"activate": active})


def getWorkerStates():
    return sendRequestToWorkers("currentState")


def sendRequestToWorkers(endpoint: str, queryParams: dict = {}):
    # worker_uris = ["0.0.0.0"]
    worker_uris = os.getenv("WORK_IP_ADDRESSES").split(",")
    logging.info(worker_uris)
    port = os.getenv("WORKER_PORT")
    queryString = "&".join([ f"{key}={value}" for key, value in queryParams.items() ])
    endpointWithQueryParams = f"{endpoint}?{queryString}"
    logging.info(f"Request being sent to workers: /{endpointWithQueryParams}")
    responses = {}

    for worker_uri in worker_uris:
        try:
            url = f"http://{worker_uri}:{port}/{endpointWithQueryParams}"
            logging.info(f"Sending request to: {url}")
            response: Response = requests.get(url)
            logging.info(response.text)
            if response.headers.get("Content-Type") == "application/json":
                responseJSON = response.json()
                logging.info(f"Response received for {worker_uri}: {responseJSON}")
                responses[worker_uri] = responseJSON

        except (requests.exceptions.HTTPError, requests.exceptions.ConnectionError) as error:
            logging.info(f"ERROR: Worker at {worker_uri} is unreachable")


    responses["1.1.1.1"] = {
        "active": False,
        "rgbValue": "#000000"
    }    

    return responses
