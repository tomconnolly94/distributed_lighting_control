#!/venv/bin/python

# external dependencies
import grequests
from requests import Response
import requests
import logging
import os
import re


def sendNewColourToWorkers(newColour):
    sendRequestToWorkers("updateColour", {"colour": newColour})


def toggleWorkerActivation(active: bool):
    sendRequestToWorkers("toggleActivation", {"activate": active})


def toggleWorkerVideoEdgerActivation(active: bool):
    # sendRequestToWorkers("toggleVideoEdgerActivation", {"activate": active})

    workerIPAddress = os.getenv("VIDEO_EDGER_HOST_IP_ADDRESS")
    logging.info(f"worker IP: {workerIPAddress}")
    port = os.getenv("WORKER_PORT")

    url = (
        f"http://{workerIPAddress}:{port}/toggleVideoEdgerActivation?activate={active}"
    )
    logging.info(f"Request sent to {url}")
    response = requests.get(f"{url}")
    logging.info(f"Response={response}")


def getWorkerStates():
    return sendRequestToWorkers("currentState")


def sendRequestToWorkers(endpoint: str, queryParams: dict = {}):
    workerIPAddresses = os.getenv("WORKER_IP_ADDRESSES").split(",")
    logging.info(f"workerUrls: {workerIPAddresses}")
    port = os.getenv("WORKER_PORT")
    queryString = "&".join([f"{key}={value}" for key, value in queryParams.items()])
    if queryParams:
        endpoint = f"{endpoint}?{queryString}"
    logging.info(f"Request being sent to workers: /{endpoint}")
    responses = {}
    requests = []

    for workerUrl in workerIPAddresses:
        url = f"http://{workerUrl}:{port}/{endpoint}"
        logging.info(f"Request sent to {url}")
        requests.append(grequests.get(f"{url}"))

    responses = grequests.map(requests)

    # todo: fix -18, this doesnt work because multiple different endpoints use this
    # need to use a slice with delim="/" and access by index
    successfulResponseHosts = [
        response.request.url[7:][:-18] for response in responses if response
    ]
    failedResponseHosts = list(set(workerIPAddresses) - set(successfulResponseHosts))

    logging.info(
        f"Received responses from {successfulResponseHosts}. Did not receive responses from {failedResponseHosts}"
    )
    labelledResponses = {}

    for response in responses:

        if not response:  # dont process None responses
            continue

        workerIpAddr = capturedGroups = re.findall(
            "http:\/\/(\d{0,3}\.\d{0,3}\.\d{0,3}\.\d{0,3}):.*", response.request.url
        )

        if response.headers.get("Content-Type") == "application/json":
            responseJSON = response.json()
            logging.info(f"Received data={responseJSON} from host={workerIpAddr}")
            capturedGroups = re.findall(
                "http:\/\/(\d{0,3}\.\d{0,3}\.\d{0,3}\.\d{0,3}):.*", response.request.url
            )
            labelledResponses[capturedGroups[0]] = responseJSON
        else:
            logging.error(
                f"Error with response from host={workerIpAddr} response={responseJSON}"
            )

    return labelledResponses
