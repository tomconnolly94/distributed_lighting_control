#!/venv/bin/python

# external dependencies
import json
import unittest
from mock import call
import mock

# internal dependencies
from server.controllers.DataServer import updateColour, toggleActivation, getCurrentStatesOfSystem


class Test_DataServer(unittest.TestCase):

    @mock.patch("server.controllers.DataServer.sendNewColourToWorkers")
    def test_updateColour(self, sendNewColourToWorkersMock):

        #config fake data
        fakeNewColour = "#FF0000"

        # config mocks
        sendNewColourToWorkersMock.return_value = None

        updateColour(fakeNewColour)

        # asserts
        sendNewColourToWorkersMock.assert_called_with(fakeNewColour)


    @mock.patch("server.controllers.DataServer.toggleWorkerActivation")
    def test_toggleActivation(self, toggleWorkerActivationMock):

        #config fake data
        fakeActivation = True

        # config mocks
        toggleWorkerActivationMock.return_value = None

        toggleActivation(fakeActivation)

        # asserts
        toggleWorkerActivationMock.assert_called_with(fakeActivation)


    @mock.patch("server.controllers.DataServer.getWorkerStates")
    def test_getCurrentStatesOfSystemConsistent(self, workersCurrentStatesMock):

        #config fake data
        fakeWorkersCurrentStates = {
            "ip_address1": {
                "active": True,
                "rgbValue": "#FF0000"
            },
            "ip_address2": {
                "active": True,
                "rgbValue": "#FF0000"
            }
        }

        # config mocks
        workersCurrentStatesMock.return_value = fakeWorkersCurrentStates

        state = getCurrentStatesOfSystem()

        # asserts
        workersCurrentStatesMock.assert_called()
        self.assertEqual(fakeWorkersCurrentStates["ip_address1"], state)
        

    @mock.patch("server.controllers.DataServer.toggleActivation")
    @mock.patch("server.controllers.DataServer.getWorkerStates")
    def test_getCurrentStatesOfSystemInconsistent(self, workersCurrentStatesMock, toggleActivationMock):

        #config fake data
        fakeWorkersCurrentStatesConsistent = {
            "ip_address1": {
                "active": False,
                "rgbValue": "#FF0000"
            },
            "ip_address2": {
                "active": False,
                "rgbValue": "#FF0000"
            }
        }
        fakeWorkersCurrentStatesInconsistent = {
            "ip_address1": {
                "active": False,
                "rgbValue": "#FF0000"
            },
            "ip_address2": {
                "active": True,
                "rgbValue": "#FF0000"
            }
        }

        # config mocks
        workersCurrentStatesMock.side_effect = [fakeWorkersCurrentStatesInconsistent, fakeWorkersCurrentStatesConsistent]

        state = getCurrentStatesOfSystem()

        # asserts
        toggleActivationMock.assert_called_with(True)
        workersCurrentStatesMock.assert_has_calls([call(), call()])
        self.assertEqual(fakeWorkersCurrentStatesConsistent["ip_address1"], state)
        

