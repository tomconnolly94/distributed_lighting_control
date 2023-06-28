#!/venv/bin/python

# external dependencies
import board
import neopixel


class HardwareInterface():

    def __init__(self):
        self.currentRGBValue = (0,0,0)
        self.RGBOffValue = (0,0,0)
        pass


    def getPixels(self):
        #Initialise a strips variable, provide the GPIO Data Pin
        #utilised and the amount of LED Nodes on strip and brightness (0 to 1 value)
        return neopixel.NeoPixel(board.D18, 55, brightness=1)


    def updateColour(self, newColour):

        newColourRGB = tuple(int(newColour[i:i+2], 16) for i in (0, 2, 4))
        self.currentRGBValue = newColourRGB

        print(f"newColourRGB: {newColourRGB}")
        return

        pixels = self.getPixels()

        #Focusing on a particular strip, use the command Fill to make it all a single colour
        #based on decimal code R, G, B. Number can be anything from 255 - 0. Use an RGB Colour
        #Code Chart Website to quickly identify the desired fill colour.
        pixels.fill(self.currentRGBValue)


    def toggleActivation(self, active: bool):

        pixels = self.getPixels()

        if active:
            pixels.fill(self.currentRGBValue)
        else:
            pixels.fill(self.RGBOffValue)

            

            
            

