#!/venv/bin/python

# external dependencies
import requests
from flask import Response


def sendNewColourToWorkers(newColour):
    sendRequestToWorkers("updateColour", {"colour": newColour})


def toggleWorkerActivation(active: bool):
    sendRequestToWorkers("toggleActivation", {"active": active})


def getWorkerStates():
    return sendRequestToWorkers("currentState")


def sendRequestToWorkers(endpoint: str, queryParams: dict = {}):
    worker_uris = ["0.0.0.0"]
    port = 8081
    queryString = "&".join([ f"{key}={value}" for key, value in queryParams.items() ])
    endpointWithQueryParams = f"{endpoint}?{queryString}"
    print(f"Request being sent to workers: /{endpointWithQueryParams}")
    responses = {}

    for worker_uri in worker_uris:
        try:
            url = f"http://{worker_uri}:{port}/{endpointWithQueryParams}"
            print(f"Sending request to: {url}")
            response = requests.get(url)
            print(f"Response received for {worker_uri}: {response.json()}")
            responses[worker_uri] = response

        except (requests.exceptions.HTTPError, requests.exceptions.ConnectionError) as error:
            print(f"ERROR: Worker at {worker_uri} is unreachable")

    return responses
