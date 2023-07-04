#!/venv/bin/python

# external dependencies
import board
import neopixel


class HardwareInterface():

    def __init__(self):
        self.currentHexValue = "#000000"
        self.hexOffValue = "#000000"
        pass


    def fakeGetPixels(self):

        class FakePixels(list):
            
            def __init__(self):
                self.pixels = []
                self.fill((0,0,0))

            def fill(self, newRGBTuple):
                for i in range(0, 100):
                    self.pixels.append(newRGBTuple)

        return FakePixels()


    def getPixels(self):
        return self.fakeGetPixels()
        #Initialise a strips variable, provide the GPIO Data Pin
        #utilised and the amount of LED Nodes on strip and brightness (0 to 1 value)
        return neopixel.NeoPixel(board.D18, 55, brightness=1)


    def updateColour(self, newColour):

        self.currentHexValue = newColour
        newColourRGB = tuple(int(self._hexToRGB(newColour)[i:i+2], 16) for i in (0, 2, 4))

        print(f"newColourRGB: {newColourRGB}")
        return

        pixels = self.getPixels()

        #Focusing on a particular strip, use the command Fill to make it all a single colour
        #based on decimal code R, G, B. Number can be anything from 255 - 0. Use an RGB Colour
        #Code Chart Website to quickly identify the desired fill colour.
        pixels.fill(self.currentHexValue)


    def toggleActivation(self, active: bool):

        pixels = self.getPixels()

        if active:
            pixels.fill(self._hexToRGB(self.currentHexValue))
        else:
            pixels.fill(self._hexToRGB(self.hexOffValue))


    def getCurrentStateOfHardware(self) -> dict:
        
        pixels = self.getPixels()
        state = {
            "active": False,
            "rgbValue": self.currentHexValue
        }

        for pixel in pixels:
            # cast to hex
            pixel = self._rgbToHex(pixel)
            if pixel != self.hexOffValue:
                state["active"] = True
                break
            
        return state
            

    def _hexToRGB(self, hex: str):
        hex = hex[1:] # strip # char
        return tuple(int(hex[i:i+2], 16) for i in (0, 2, 4))


    def _rgbToHex(self, rgbTuple: tuple):
        return '#%02x%02x%02x' % rgbTuple
