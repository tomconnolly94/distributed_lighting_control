#!/venv/bin/python

# external dependencies
import requests


def sendNewColourToWorkers(newColour):
    sendRequestToWorkers("updateColour", {"colour": newColour})


def toggleWorkerActivation(active: bool):
    sendRequestToWorkers("toggleActivation", {"active": active})


def sendRequestToWorkers(endpoint: str, queryParams: 'dict'):
    worker_uris = ["0.0.0.0"]
    port = 8081
    queryString = "&".join([ f"{key}={value}" for key, value in queryParams.items() ])
    endpointWithQueryParams = f"{endpoint}?{queryString}"
    print(f"Sending request to workers: /{endpointWithQueryParams}")

    for worker_uri in worker_uris:
        try:
            url = f"http://{worker_uri}:{port}/{endpointWithQueryParams}"
            print(url)
            x = requests.get(url)

        except requests.exceptions.HTTPError as error:
            print(error)

