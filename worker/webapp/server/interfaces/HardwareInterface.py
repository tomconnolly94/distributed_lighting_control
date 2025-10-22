#!/venv/bin/python

# external dependencies
import logging
import time
import os
from rpi_ws281x import *

# LED strip configuration:
LED_COUNT = int(os.getenv("LED_COUNT", 300))  # Number of LED pixels.
LED_PIN = 18  # GPIO pin connected to the pixels (18 uses PWM!).
# LED_PIN        = 10      # GPIO pin connected to the pixels (10 uses SPI /dev/spidev0.0).
LED_FREQ_HZ = 800000  # LED signal frequency in hertz (usually 800khz)
LED_DMA = 10  # DMA channel to use for generating a signal (try 10)
LED_BRIGHTNESS = 65  # Set to 0 for darkest and 255 for brightest
LED_INVERT = False  # True to invert the signal (when using NPN transistor level shift)
LED_CHANNEL = 0  # set to '1' for GPIOs 13, 19, 41, 45 or 53
debug = False


class MockColor:
    def __init__(self):
        self.r = 255
        self.g = 0
        self.b = 0


class MockStrip:
    def begin(self):
        pass

    def setPixelColor(self, index, newCouple):
        pass

    def show(self):
        pass

    def numPixels(self):
        return 30

    def getPixelColorRGB(self, pixelId):
        return MockColor()


class HardwareInterface:

    def __init__(self):
        self.currentHexValue = "00FF00"
        self.hexOffValue = "000000"
        if debug:
            self.strip = MockStrip()
        else:
            self.strip = Adafruit_NeoPixel(
                LED_COUNT,
                LED_PIN,
                LED_FREQ_HZ,
                LED_DMA,
                LED_INVERT,
                LED_BRIGHTNESS,
                LED_CHANNEL,
            )
            logging.info(
                f"Adafruit_NeoPixel initialised with LED_COUNT={LED_COUNT} "
                f"LED_PIN={LED_PIN} LED_FREQ_HZ={LED_FREQ_HZ} LED_DMA={LED_DMA} "
                f"LED_INVERT={LED_INVERT} LED_BRIGHTNESS={LED_BRIGHTNESS} LED_CHANNEL={LED_CHANNEL}"
            )

        self.strip.begin()

    def colorWipe(self, newColourTuple=None, wait_ms=5):

        if newColourTuple is None:
            newColourTuple = self._hexToRGB(self.currentHexValue)

        logging.info(f"HardwareInterface.colorWipe() called with {newColourTuple}")
        newCouple = Color(newColourTuple[0], newColourTuple[1], newColourTuple[2])
        for i in range(self.strip.numPixels()):
            self.strip.setPixelColor(i, newCouple)
            self.strip.show()
            time.sleep(wait_ms / 1000.0)
        logging.info(f"HardwareInterface.colorWipe() finished")

    def updateColour(self, newColour):
        self.currentHexValue = newColour
        self.colorWipe()

    def toggleActivation(self, active: bool):
        newColour = (
            self._hexToRGB(self.currentHexValue)
            if active
            else self._hexToRGB(self.hexOffValue)
        )
        logging.info(
            f"HardwareInterface.toggleActivation({active}) called, new colour={newColour}"
        )
        self.colorWipe(newColour)

    def getCurrentStateOfHardware(self) -> dict:

        firstPixelValue = self._getPixelValues()[0]
        state = {
            "active": firstPixelValue != self.hexOffValue,
            "rgbValue": firstPixelValue,
        }
        logging.info(
            f"HardwareInterface.getCurrentStateOfHardware returning with state={state}"
        )

        return state

    def _hexToRGB(self, hex: str):
        return tuple(int(hex[i : i + 2], 16) for i in (0, 2, 4))

    def _rgbToHex(self, rgbTuple: tuple):
        return "%02x%02x%02x" % rgbTuple

    def _getPixelValues(self) -> list:
        pixelValues = []

        for pixelId in range(self.strip.numPixels()):
            colour = self.strip.getPixelColorRGB(pixelId)
            colourTuple = (colour.r, colour.g, colour.b)
            pixelValues.append(self._rgbToHex(colourTuple))

        return pixelValues
