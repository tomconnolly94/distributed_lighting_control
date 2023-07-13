#!/venv/bin/python

# external dependencies
import requests
import grequests
from requests import Response
import logging
import os
import re


def sendNewColourToWorkers(newColour):
    sendRequestToWorkers("updateColour", {"colour": newColour})


def toggleWorkerActivation(active: bool):
    sendRequestToWorkers("toggleActivation", {"activate": active})


def getWorkerStates():
    return sendRequestToWorkers("currentState")


def sendRequestToWorkers(endpoint: str, queryParams: dict = {}):
    workerUrls = os.getenv("WORKER_IP_ADDRESSES").split(",")
    logging.info(f"workerUrls: {workerUrls}")
    port = os.getenv("WORKER_PORT")
    queryString = "&".join([ f"{key}={value}" for key, value in queryParams.items() ])
    endpointWithQueryParams = f"{endpoint}?{queryString}"
    logging.info(f"Request being sent to workers: /{endpointWithQueryParams}")
    responses = {}

    requests = (grequests.get(f"http://{workerUrl}:{port}/{endpointWithQueryParams}") for workerUrl in workerUrls)
    responses = grequests.map(requests)

    logging.info(f"Received {len(responses)} responses.")
    labelledResponses = {}

    for response in responses:

        workerIpAddr = capturedGroups = re.findall("http:\/\/(\d{0,3}\.\d{0,3}\.\d{0,3}\.\d{0,3}):.*", response.request.url)

        logging.info(f"Processing response from {workerIpAddr}")

        if response.headers.get("Content-Type") == "application/json":
            responseJSON = response.json()
            logging.info(f"Valid response received: {responseJSON}")
            capturedGroups = re.findall("http:\/\/(\d{0,3}\.\d{0,3}\.\d{0,3}\.\d{0,3}):.*", response.request.url)
            labelledResponses[capturedGroups[0]] = responseJSON
        else:
            logging.info(f"Invalid response received: {responseJSON}")

    logging.info(f"States: {labelledResponses}")
    return labelledResponses
