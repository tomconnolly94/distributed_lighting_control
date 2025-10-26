#!/usr/bin/env python3
# NeoPixel library strandtest example
# Author: Tony DiCola (tony@tonydicola.com)
#
# Direct port of the Arduino NeoPixel library strandtest example.  Showcases
# various animations on a strip of NeoPixels.

import time
from rpi_ws281x import *
import argparse
import random
import math
from PIL import Image 

# LED strip configuration:
LED_COUNT      = 60     # Number of LED pixels.
LED_PIN        = 18      # GPIO pin connected to the pixels (18 uses PWM!).
#LED_PIN        = 10      # GPIO pin connected to the pixels (10 uses SPI /dev/spidev0.0).
LED_FREQ_HZ    = 800000  # LED signal frequency in hertz (usually 800khz)
LED_DMA        = 10      # DMA channel to use for generating a signal (try 10)
LED_BRIGHTNESS = 65      # Set to 0 for darkest and 255 for brightest
LED_INVERT     = False   # True to invert the signal (when using NPN transistor level shift)
LED_CHANNEL    = 0       # set to '1' for GPIOs 13, 19, 41, 45 or 53




def loadImage() -> list[list[Color]]:
    # Import an image from directory: 
    inputImage = Image.open("images/input-image-2.jpg") 
    
    # Extracting the width and height  
    # of the image: 
    width, height = inputImage.size

    topList = []
    rightList = []
    bottomList = []
    leftList = []

    # get top side of pixels
    for i in range(width):
        r, g, b = inputImage.getpixel((i, 0))
        topList.append(Color(r,g,b))


    # 1,   2, 3,    4, 5
    # 2.5, 5, 7.5, 10, 12.5

    adjustmentTBJump = len(topList) / 100
    adjustedTopList = []
    adjustedRightList = []
    adjustedBottomList = []
    adjustedLeftList = []
    adjustmentIndex = 0
    index = 1

    while adjustmentIndex < len(topList):
        roundedAdjustmentIndex = math.ceil(adjustmentIndex)
        adjustedTopList.append(topList[roundedAdjustmentIndex])
        adjustmentIndex = adjustmentTBJump * index
        index += 1


    adjustmentIndex = 0
    index = 1
        
    # get right side of pixels
    for j in range(height):
        r, g, b = inputImage.getpixel((width - 1, j))
        rightList.append(Color(r,g,b))


    adjustmentRLJump = len(rightList) / 100

    while adjustmentIndex < len(rightList):
        roundedAdjustmentIndex = math.ceil(adjustmentIndex)
        adjustedRightList.append(rightList[roundedAdjustmentIndex])
        adjustmentIndex = adjustmentRLJump * index
        index += 1


    adjustmentIndex = 0
    index = 1
        
    # get bottom side of pixels
    for i in range(width):
        r, g, b = inputImage.getpixel((i, height - 1))
        bottomList.append(Color(r,g,b))

    while adjustmentIndex < len(bottomList):
        roundedAdjustmentIndex = math.ceil(adjustmentIndex)
        adjustedBottomList.insert(0, bottomList[roundedAdjustmentIndex])
        adjustmentIndex = adjustmentTBJump * index
        index += 1


    adjustmentIndex = 0
    index = 1

    # get left side of pixels
    for j in range(height):
        r, g, b = inputImage.getpixel((0, j))
        leftList.append(Color(r,g,b))

    while adjustmentIndex < len(leftList):
        roundedAdjustmentIndex = math.ceil(adjustmentIndex)

        adjustedLeftList.insert(0, leftList[roundedAdjustmentIndex])

        adjustmentIndex = adjustmentRLJump * index
        index += 1

    return [adjustedTopList, adjustedRightList, adjustedBottomList, adjustedLeftList]



# Define functions which animate LEDs in various ways.
def colorWipe(strip, color, wait_ms=50):
    """Wipe color across display a pixel at a time."""
    for i in range(strip.numPixels()):
        strip.setPixelColor(i, color)
        strip.show()
        time.sleep(wait_ms/1000.0)

def setTopPixels(colourList):
    start = 0
    endInclusive = 24

    pixelRange = endInclusive - start
    colourRange = len(colourList)
    jump = math.floor(colourRange / pixelRange)

    for i in range(start, endInclusive):
        colourIndex = i * jump
        strip.setPixelColor(i, colourList[colourIndex])


def setRightPixels(colourList):
    start = 24
    endInclusive = 31

    pixelRange = endInclusive - start
    colourRange = len(colourList)
    jump = math.floor(colourRange / pixelRange)

    for i in range(start, endInclusive):
        colourIndex = ( i % start) * jump
        strip.setPixelColor(i, colourList[colourIndex])


def setBottomPixels(colourList):
    start = 31
    endInclusive = 53

    pixelRange = endInclusive - start
    colourRange = len(colourList)
    jump = math.floor(colourRange / pixelRange)

    for i in range(start, endInclusive):
        colourIndex = ( i % start) * jump
        strip.setPixelColor(i, colourList[colourIndex])


def setLeftPixels(colourList):
    start = 53
    endInclusive = 60

    pixelRange = endInclusive - start
    colourRange = len(colourList)
    jump = math.floor(colourRange / pixelRange)

    for i in range(start, endInclusive):
        colourIndex = ( i % start)  * jump
        strip.setPixelColor(i, colourList[colourIndex])


def setAllPixels(colourLists):
    setTopPixels(colourLists[0])
    setRightPixels(colourLists[1])
    setBottomPixels(colourLists[2])
    setLeftPixels(colourLists[3])
    strip.show()
    time.sleep(1000)



# Main program logic follows:
if __name__ == '__main__':
    # Process arguments
    parser = argparse.ArgumentParser()
    parser.add_argument('-c', '--clear', action='store_true', help='clear the display on exit')
    args = parser.parse_args()

    # Create NeoPixel object with appropriate configuration.
    strip = Adafruit_NeoPixel(LED_COUNT, LED_PIN, LED_FREQ_HZ, LED_DMA, LED_INVERT, LED_BRIGHTNESS, LED_CHANNEL)
    # Intialize the library (must be called once before other functions).
    strip.begin()

    print ('Press Ctrl-C to quit.')
    if not args.clear:
        print('Use "-c" argument to clear LEDs on exit')

    try:
        sideColourLists = loadImage()

        setAllPixels(sideColourLists)

        colorWipe(strip, Color(0,0,0), 10)
    
    except KeyboardInterrupt:
        if args.clear:
            colorWipe(strip, Color(0,0,0), 10)




# def sidesDifferentColours():
#     sideLength = 7
#     topLength = 24
#     bottomLength = 22
#     colours = [ 
#         Color(255, 0, 0),
#         Color(0, 255, 0),
#         Color(0, 0, 255),
#         Color(255, 255, 0)
#     ]

#     for i in range(strip.numPixels()):

#         # top
#         if i < topLength:
#             strip.setPixelColor(i, colours[0])
#             continue
#         # right
#         if i < (topLength + sideLength):
#             strip.setPixelColor(i, colours[1])
#             continue
#         # left
#         if i < (topLength + bottomLength + sideLength):
#             strip.setPixelColor(i, colours[2])
#             continue
#         # bottom
#         if i < (topLength + bottomLength + sideLength + sideLength):
#             strip.setPixelColor(i, colours[3])
#             continue
#     strip.show()
#     time.sleep(20)

# def fullRandom():

#     iterations = 1000

#     for iterationIndex in range(iterations):
#         for i in range(strip.numPixels()):
#             rgbVals = [
#                 random.randrange(200),
#                 random.randrange(200),
#                 random.randrange(200)
#             ]
#             zeroValIndex = random.randrange(3)
#             rgbVals[zeroValIndex] = 0

#             colour = Color(rgbVals[0], rgbVals[1], rgbVals[2])

#             strip.setPixelColor(i, colour)
#         strip.show()
#         time.sleep(.1)