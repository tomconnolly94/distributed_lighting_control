#!/venv/bin/python

# external dependencies
import unittest
import mock

# internal dependencies
from server.controllers.PageServer import serveIndex
from server.test.testUtilities import FakeFile


class Test_PageServer(unittest.TestCase):

    @mock.patch("builtins.open", create=True)
    def test_serveIndex(self, openMock):

        # config fake data
        fakeFileContent = "fakeFileContent"

        # config mocks
        openMock.return_value = FakeFile(fakeFileContent)

        content = serveIndex()

        self.assertEqual(fakeFileContent, content)
