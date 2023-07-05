#!/venv/bin/python

# external dependencies
import unittest
import mock

# internal dependencies
from server.interfaces.WorkerInterface import sendNewColourToWorkers, toggleWorkerActivation, getWorkerStates, sendRequestToWorkers
from server.test.testUtilities import FakeFile


class Test_MediaIndexFileInterface(unittest.TestCase):


    @mock.patch("server.interfaces.WorkerInterface.sendRequestToWorkers")
    def test_updateColour(self, sendRequestToWorkers):

        #config fake data
        fakeNewColour = "#FF0000"

        # config mocks
        sendRequestToWorkers.return_value = None

        sendNewColourToWorkers(fakeNewColour)

        # asserts
        sendRequestToWorkers.assert_called_with("updateColour", {"colour": fakeNewColour})


    @mock.patch("server.interfaces.WorkerInterface.sendRequestToWorkers")
    def test_toggleWorkerActivation(self, sendRequestToWorkers):

        #config fake data
        fakeActive = True

        # config mocks
        sendRequestToWorkers.return_value = None

        toggleWorkerActivation(fakeActive)

        # asserts
        sendRequestToWorkers.assert_called_with("toggleActivation", {"activate": fakeActive})


    @mock.patch("server.interfaces.WorkerInterface.sendRequestToWorkers")
    def test_getWorkerStates(self, sendRequestToWorkers):

        #config fake data
        fakeState = { "currentState": True }

        # config mocks
        sendRequestToWorkers.return_value = fakeState

        workerStates = getWorkerStates()

        # asserts
        self.assertEqual(fakeState, workerStates)
        sendRequestToWorkers.assert_called_with("currentState")


