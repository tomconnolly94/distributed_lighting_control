#!/venv/bin/python

# external dependencies
import logging
import time
from rpi_ws281x import *


# LED strip configuration:
LED_COUNT      = 300     # Number of LED pixels.
LED_PIN        = 18      # GPIO pin connected to the pixels (18 uses PWM!).
#LED_PIN        = 10      # GPIO pin connected to the pixels (10 uses SPI /dev/spidev0.0).
LED_FREQ_HZ    = 800000  # LED signal frequency in hertz (usually 800khz)
LED_DMA        = 10      # DMA channel to use for generating a signal (try 10)
LED_BRIGHTNESS = 65      # Set to 0 for darkest and 255 for brightest
LED_INVERT     = False   # True to invert the signal (when using NPN transistor level shift)
LED_CHANNEL    = 0       # set to '1' for GPIOs 13, 19, 41, 45 or 53


class HardwareInterface():

    def __init__(self):
        self.currentHexValue = "00FF00"
        self.hexOffValue = "000000"
        self.strip = Adafruit_NeoPixel(LED_COUNT, LED_PIN, LED_FREQ_HZ, LED_DMA, LED_INVERT, LED_BRIGHTNESS, LED_CHANNEL)
        self.strip.begin()
        pass


    def colorWipe(self, newColourTuple=None, wait_ms=10):

        if newColourTuple is None:
            newColourTuple = self._hexToRGB(self.currentHexValue)

        logging.info(f"HardwareInterface.colorWipe() called with {newColourTuple}")
        logging.info(f"self.strip {self.strip}")
        logging.info(f"self.strip.numPixels() {self.strip.numPixels()}")
        newCouple = Color(newColourTuple[0], newColourTuple[1], newColourTuple[2])
        """Wipe color across display a pixel at a time."""
        for i in range(self.strip.numPixels()):
            self.strip.setPixelColor(i, newCouple)
            self.strip.show()
            time.sleep(wait_ms/1000.0)


    def updateColour(self, newColour):
        self.currentHexValue = newColour
        self.colorWipe()


    def toggleActivation(self, active: bool):
        logging.info(f"HardwareInterface.toggleActivation() called with {active}")
        if active:
            logging.info(f"new colour: {self._hexToRGB(self.currentHexValue)}")
            self.colorWipe()
        else:
            self.colorWipe(self._hexToRGB(self.hexOffValue))
            logging.info(f"new colour: {self._hexToRGB(self.hexOffValue)}")


    def getCurrentStateOfHardware(self) -> dict:
        
        state = {
            "active": False,
            "rgbValue": self.hexOffValue
        }

        for pixelId in range(1, LED_COUNT):
            colour = self.strip.getPixelColorRGB(pixelId)
            colourTuple = (colour.r, colour.g, colour.b)
            pixel = self._rgbToHex(colourTuple)

            if pixel != self.hexOffValue:
                state["active"] = True
                state["rgbValue"] = self.currentHexValue
                break
            
        return state
            

    def _hexToRGB(self, hex: str):
        return tuple(int(hex[i:i+2], 16) for i in (0, 2, 4))


    def _rgbToHex(self, rgbTuple: tuple):
        return '%02x%02x%02x' % rgbTuple
