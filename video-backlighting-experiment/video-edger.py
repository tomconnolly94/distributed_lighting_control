#!/usr/bin/env python3

# external dependencies
import time
import math
from rpi_ws281x import *
import argparse
from PIL import Image
import cv2

# internal dependencies


# LED strip configuration:
LED_COUNT          = 217     # Number of LED pixels.
LED_PIN            = 18      # GPIO pin connected to the pixels (18 uses PWM!).
#LED_PIN           = 10      # GPIO pin connected to the pixels (10 uses SPI /dev/spidev0.0).
LED_FREQ_HZ        = 800000  # LED signal frequency in hertz (usually 800khz)
LED_DMA            = 10      # DMA channel to use for generating a signal (try 10)
LED_BRIGHTNESS     = 200 # 65      # Set to 0 for darkest and 255 for brightest
LED_INVERT         = False   # True to invert the signal (when using NPN transistor level shift)
LED_CHANNEL        = 0       # set to '1' for GPIOs 13, 19, 41, 45 or 53
TOP_SIDE_LENGTH    = 68 # 24
RIGHT_SIDE_LENGTH  = 39 # 7
BOTTOM_SIDE_LENGTH = 71 # 22
LEFT_SIDE_LENGTH   = 39 # 7
debug = False


def writeColoursToLedStripEdges(strip, colourEdgeList):


    combinedColourEdgeList = [
        x
        for xs in colourEdgeList
        for x in xs
    ]

    for index, item in enumerate(combinedColourEdgeList):
        strip.setPixelColor(index, Color(item[0], item[1], item[2]))

    strip.show()


def mapColourListsToLedStripEdgeLengths(colourEdgeList):

    colourEdgeListsLengthTopBottom = len(colourEdgeList[0])
    colourEdgeListsLengthLeftRight = len(colourEdgeList[1])

    topSelectorNumber = colourEdgeListsLengthTopBottom/TOP_SIDE_LENGTH
    colourEdgeList[0] = [item for index, item in enumerate(colourEdgeList[0]) if index % topSelectorNumber < 1]

    rightSelectorNumber = colourEdgeListsLengthLeftRight/RIGHT_SIDE_LENGTH
    colourEdgeList[1] = [item for index, item in enumerate(colourEdgeList[1]) if index % rightSelectorNumber < 1]

    bottomSelectorNumber = colourEdgeListsLengthTopBottom/BOTTOM_SIDE_LENGTH
    colourEdgeList[2] = [item for index, item in enumerate(colourEdgeList[2]) if index % bottomSelectorNumber < 1]

    leftSelectorNumber = colourEdgeListsLengthLeftRight/LEFT_SIDE_LENGTH
    colourEdgeList[3] = [item for index, item in enumerate(colourEdgeList[3]) if index % leftSelectorNumber < 1]

    print(f"colourEdgeListsLengthTopBottom: {colourEdgeListsLengthTopBottom}")
    print(f"colourEdgeListsLengthLeftRight: {colourEdgeListsLengthLeftRight}")

    print(f"math.ceil(colourEdgeListsLengthTopBottom/TOP_SIDE_LENGTH): math.ceil({colourEdgeListsLengthTopBottom}/{TOP_SIDE_LENGTH})")
    print(f"math.ceil(colourEdgeListsLengthTopBottom/BOTTOM_SIDE_LENGTH): math.ceil({colourEdgeListsLengthTopBottom}/{BOTTOM_SIDE_LENGTH})")

    print(f"topSelectorNumber: {topSelectorNumber}")
    print(f"bottomSelectorNumber: {topSelectorNumber}")

    print(f"topPixelNum: {len(colourEdgeList[0])}")
    print(f"bottomPixelNum: {len(colourEdgeList[2])}")

    return colourEdgeList



def extractColoursFromSide(frame, xStart, xEnd, yStart, yEnd):

    colourList = []
    # xJump = math.floor(xEnd / 100)
    xJump = 1
    xIndexesToTraverse = [xStart] if xEnd - xStart == 1 else range(xStart, xEnd, xJump) # TODO: can this range be precomputed since the inputs are predictable

    yJump = math.floor(yEnd / 100)
    # yJump = 1
    yIndexesToTraverse = [yStart] if yEnd - yStart == 1 else range(yStart, yEnd, yJump)
    if debug:
        print(f"new side")
    # get side of pixels
    for x in xIndexesToTraverse:
        for y in yIndexesToTraverse:

            if debug:
                print(f"frame[rowNum, colNum]: {y, x}")
            r, g, b = frame[y, x]
            colourList.append([int(b),int(g),int(r)])

    return colourList


def findFirstRowOfColour(frame):

    for pixelRowIndex, pixelRow in enumerate(frame):
	if pixelRow[0] == [0, 0, 0]:
            return pixelRowIndex


def extractColoursFromFrame(frame):
    edgeColours = []

    # Extracting the width and height  
    # of the image: 
    height = len(frame)
    width = len(frame[0])

    if debug:
        print(f"width: {width}")
        print(f"height: {height}")
        print(f"extractColoursFromSide")
    edgeColours = [
        extractColoursFromSide(frame, 0, width, 0, 1), # top edge
        extractColoursFromSide(frame, width - 1, width, 0, height), # right edge
        extractColoursFromSide(frame, 0, width, height - 1, height)[::-1], # bottom edge
        extractColoursFromSide(frame, 0, 1, 0, height)[::-1] # left edge
    ]

    return edgeColours


def runFullVideoExtraction(strip):

    # cap = cv2.VideoCapture("./videos/test-3.mp4")
    cap = cv2.VideoCapture(0)
    print(cap.isOpened())
    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

    while(True): 
        
        # reading from frame 
        ret, frame = cap.read()
        # print(f"Frame read")

        if ret:
            edgeColours = extractColoursFromFrame(frame)
            edgeColours = mapColourListsToLedStripEdgeLengths(edgeColours)
            writeColoursToLedStripEdges(strip, edgeColours)
            # time.sleep(5)
        else: 
            break

        # break # do one frame for now

    cap.release() 
    cv2.destroyAllWindows() 
    pass


# Define functions which animate LEDs in various ways.
def colorWipe(strip, color, wait_ms=50):
    """Wipe color across display a pixel at a time."""
    for i in range(strip.numPixels()):
        strip.setPixelColor(i, color)
        strip.show()
        time.sleep(wait_ms/1000.0)


def main():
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
        runFullVideoExtraction(strip)

        colorWipe(strip, Color(0,0,0), 10)
    
    except KeyboardInterrupt:
        if args.clear:
            colorWipe(strip, Color(0,0,0), 10)



# Main program logic follows:
if __name__ == '__main__':
    main()
