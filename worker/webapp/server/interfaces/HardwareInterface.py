#!/venv/bin/python

# external dependencies
import board
import neopixel

def updateColour(newColour):

    newColourRGB = tuple(int(newColour[i:i+2], 16) for i in (0, 2, 4))

    print(f"newColourRGB: {newColourRGB}")
    return

    #Initialise a strips variable, provide the GPIO Data Pin
    #utilised and the amount of LED Nodes on strip and brightness (0 to 1 value)
    pixels1 = neopixel.NeoPixel(board.D18, 55, brightness=1)

    #Focusing on a particular strip, use the command Fill to make it all a single colour
    #based on decimal code R, G, B. Number can be anything from 255 - 0. Use an RGB Colour
    #Code Chart Website to quickly identify the desired fill colour.
    pixels1.fill(newColourRGB)
