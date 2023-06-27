#!/venv/bin/python

# external dependencies
import requests

def sendNewColourToWorkers(newColour):
    worker_uris = ["0.0.0.0"]
    port = 8081
    print("sendNewColourToWorkers")

    for worker_uri in worker_uris:
        try:
            url = f"http://{worker_uri}:{port}/updateColour?colour={newColour}"
            print(url)
            x = requests.get(url)

        except requests.exceptions.HTTPError as error:
            print(error)

