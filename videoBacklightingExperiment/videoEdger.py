#!/usr/bin/env python3

# external dependencies
import os, sys
import time
import math
from rpi_ws281x import *
from dotenv import load_dotenv
import cv2
import turtle  # led light mocking with drawing
import threading

# internal dependencies


# LED strip configuration:
TOP_SIDE_LENGTH = 0
RIGHT_SIDE_LENGTH = 0
BOTTOM_SIDE_LENGTH = 0
LEFT_SIDE_LENGTH = 0
# LED_COUNT          = 217     # Number of LED pixels.
LED_COUNT = (
    TOP_SIDE_LENGTH + RIGHT_SIDE_LENGTH + BOTTOM_SIDE_LENGTH + LEFT_SIDE_LENGTH
)  # Number of LED pixels.
LED_PIN = 18  # GPIO pin connected to the pixels (18 uses PWM!).
# LED_PIN           = 10      # GPIO pin connected to the pixels (10 uses SPI /dev/spidev0.0).
LED_FREQ_HZ = 800000  # LED signal frequency in hertz (usually 800khz)
LED_DMA = 10  # DMA channel to use for generating a signal (try 10)
LED_BRIGHTNESS = 200  # 65      # Set to 0 for darkest and 255 for brightest
LED_INVERT = False  # True to invert the signal (when using NPN transistor level shift)
LED_CHANNEL = 0  # set to '1' for GPIOs 13, 19, 41, 45 or 53

debug = True
useTestLeds = True


window = turtle.Screen()
window.colormode(255)


window.setup(800, 300)
# this is the background where the turtle will move
window.bgcolor("white")  # the color of the window


def drawLedSquare(edgeColours):

    flattenedEdgeColours = [i for s in edgeColours for i in s]

    ledSquareTurtle = turtle.Turtle()
    ledSquareTurtle.shape("turtle")
    ledSquareTurtle.color("white")  # default
    ledSquareTurtle.speed(10)  # default
    ledSquareTurtle.hideturtle()  # default
    turtle.tracer(0, 0)
    edgeColourIndex = 0
    turtleJumpSize = 25

    # set start position so drawing is centred

    ledSquareTurtle.penup()
    ledSquareTurtle.setx(-TOP_SIDE_LENGTH * turtleJumpSize / 2)
    ledSquareTurtle.sety(LEFT_SIDE_LENGTH * turtleJumpSize / 2)
    ledSquareTurtle.pendown()
    turtle.update()

    for ledIndex in range(TOP_SIDE_LENGTH):
        ledSquareTurtle.color(flattenedEdgeColours[edgeColourIndex])
        edgeColourIndex += 1
        ledSquareTurtle.forward(turtleJumpSize)
    ledSquareTurtle.right(90)  # turn right

    for ledIndex in range(RIGHT_SIDE_LENGTH):
        ledSquareTurtle.color(flattenedEdgeColours[edgeColourIndex])
        edgeColourIndex += 1
        ledSquareTurtle.forward(turtleJumpSize)
    ledSquareTurtle.right(90)  # turn right

    for ledIndex in range(BOTTOM_SIDE_LENGTH):
        ledSquareTurtle.color(flattenedEdgeColours[edgeColourIndex])
        edgeColourIndex += 1
        ledSquareTurtle.forward(turtleJumpSize)
    ledSquareTurtle.right(90)  # turn right

    for ledIndex in range(LEFT_SIDE_LENGTH):
        ledSquareTurtle.color(flattenedEdgeColours[edgeColourIndex])
        edgeColourIndex += 1
        ledSquareTurtle.forward(turtleJumpSize)

    turtle.update()
    time.sleep(0.1)

    ledSquareTurtle.clear()


def writeColoursToLedStripEdges(strip, colourEdgeList):

    combinedColourEdgeList = [x for xs in colourEdgeList for x in xs]

    for index, item in enumerate(combinedColourEdgeList):
        strip.setPixelColor(index, Color(item[0], item[1], item[2]))

    strip.show()


def mapColourListsToLedStripEdgeLengths(colourEdgeList):

    colourEdgeListsLengthTopBottom = len(colourEdgeList[0])
    colourEdgeListsLengthLeftRight = len(colourEdgeList[1])

    topSelectorNumber = colourEdgeListsLengthTopBottom / TOP_SIDE_LENGTH
    colourEdgeList[0] = [
        item
        for index, item in enumerate(colourEdgeList[0])
        if index % topSelectorNumber < 1
    ]

    rightSelectorNumber = colourEdgeListsLengthLeftRight / RIGHT_SIDE_LENGTH
    colourEdgeList[1] = [
        item
        for index, item in enumerate(colourEdgeList[1])
        if index % rightSelectorNumber < 1
    ]

    bottomSelectorNumber = colourEdgeListsLengthTopBottom / BOTTOM_SIDE_LENGTH
    colourEdgeList[2] = [
        item
        for index, item in enumerate(colourEdgeList[2])
        if index % bottomSelectorNumber < 1
    ]

    leftSelectorNumber = colourEdgeListsLengthLeftRight / LEFT_SIDE_LENGTH
    colourEdgeList[3] = [
        item
        for index, item in enumerate(colourEdgeList[3])
        if index % leftSelectorNumber < 1
    ]

    return colourEdgeList


def extractColoursFromSide(frame, xStart, xEnd, yStart, yEnd):

    colourList = []
    # xJump = math.floor(xEnd / 100)
    xJump = 1
    xIndexesToTraverse = (
        [xStart] if xEnd - xStart == 1 else range(xStart, xEnd, xJump)
    )  # TODO: can this range be precomputed since the inputs are predictable

    yJump = math.ceil(yEnd / 100)
    # yJump = 1
    yIndexesToTraverse = [yStart] if yEnd - yStart == 1 else range(yStart, yEnd, yJump)
    # get side of pixels
    for x in xIndexesToTraverse:
        for y in yIndexesToTraverse:
            r, g, b = frame[y, x]
            colourList.append([int(b), int(g), int(r)])

    return colourList


def findFirstRowOfColour(frame):

    columnIndex = int(len(frame[0]) / 2)

    for pixelRowIndex, pixelRow in enumerate(frame):
        # print(f"pixelRow={pixelRow}")
        if pixelRowIndex > (
            len(frame) / 2
        ):  # exit if we dont find a colourful row of pixels by 25% down the screen
            print(f"findFirstRowOfColour past 50% pixelRowIndex: {pixelRowIndex}")

            return 0

        # for pixel in list(pixelRow[columnIndex]):
        #     print(f"pixel: {pixel}")

        if all(pixel > 1 for pixel in list(pixelRow[columnIndex])):
            return pixelRowIndex + 1


def findLastRowOfColour(frame):

    columnIndex = int(len(frame[0]) / 2)

    list(frame).reverse()

    for pixelRowIndex, pixelRow in enumerate(frame):
        # print(pixelRow[:10])
        if pixelRowIndex > (
            len(frame) / 2
        ):  # exit if we dont find a colourful row of pixels by 25% down the screen
            print(f"findFirstRowOfColour past 50% pixelRowIndex: {pixelRowIndex}")

            return 0

        # for pixel in list(pixelRow[columnIndex]):
        #     print(f"pixel: {pixel}")

        if all(pixel > 1 for pixel in list(pixelRow[columnIndex])):
            return pixelRowIndex + 1


def extractColoursFromFrame(frame):
    edgeColours = []

    # Extracting the width and height
    # of the image:
    height = len(frame)
    width = len(frame[0])

    topFirstColourPixelRowIndex = findFirstRowOfColour(frame)
    bottomLastColourPixelRowIndex = findLastRowOfColour(frame)

    if debug:
        print(f"width: {width}")
        print(f"height: {height}")
        print(f"topFirstColourPixelRowIndex: {topFirstColourPixelRowIndex}")

    edgeColours = [
        extractColoursFromSide(
            frame,
            0,
            width,
            bottomLastColourPixelRowIndex - 1,
            bottomLastColourPixelRowIndex,
        ),  # top edge
        extractColoursFromSide(frame, width - 1, width, 0, height),  # right edge
        extractColoursFromSide(
            frame,
            0,
            width,
            topFirstColourPixelRowIndex,
            topFirstColourPixelRowIndex + 1,
        )[
            ::-1
        ],  # bottom edge
        extractColoursFromSide(frame, 0, 1, 0, height)[::-1],  # left edge
    ]

    return edgeColours


def loadGlobalEnvVars():
    global TOP_SIDE_LENGTH
    global RIGHT_SIDE_LENGTH
    global BOTTOM_SIDE_LENGTH
    global LEFT_SIDE_LENGTH

    TOP_SIDE_LENGTH = int(os.getenv("TOP_SIDE_LENGTH"))
    RIGHT_SIDE_LENGTH = int(os.getenv("RIGHT_SIDE_LENGTH"))
    BOTTOM_SIDE_LENGTH = int(os.getenv("BOTTOM_SIDE_LENGTH"))
    LEFT_SIDE_LENGTH = int(os.getenv("LEFT_SIDE_LENGTH"))


def runFullVideoExtraction(exit_event):

    load_dotenv()
    loadGlobalEnvVars()
    captureSource = os.getenv("CAPTURE_SOURCE")
    environment = os.getenv("ENVIRONMENT")

    print(f"Program started. captureSource={captureSource}")

    cap = cv2.VideoCapture(captureSource)
    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

    if not cap.isOpened():
        print(f"captureSource={captureSource} failed to open.")
        sys.exit()

    while True:

        if exit_event.is_set():
            print(f"End {threading.current_thread().name} ")
            return

        # reading from frame
        ret, frame = cap.read()

        if ret:
            edgeColours = extractColoursFromFrame(frame)
            edgeColours = mapColourListsToLedStripEdgeLengths(edgeColours)

            if environment == "development":
                drawLedSquare(edgeColours=edgeColours)
            elif environment == "production":
                # Create NeoPixel object with appropriate configuration.
                strip = Adafruit_NeoPixel(
                    LED_COUNT,
                    LED_PIN,
                    LED_FREQ_HZ,
                    LED_DMA,
                    LED_INVERT,
                    LED_BRIGHTNESS,
                    LED_CHANNEL,
                )
                # Intialize the library (must be called once before other functions).
                strip.begin()

                try:
                    writeColoursToLedStripEdges(strip, edgeColours)

                    colorWipe(strip, Color(0, 0, 0), 10)

                except KeyboardInterrupt:
                    colorWipe(strip, Color(0, 0, 0), 10)
            else:
                print(
                    f"ENVIRONMENT env variable={environment} not recognised, please "
                    "set to 'development' or 'production' in .env file"
                )
        else:
            break

    cap.release()
    cv2.destroyAllWindows()


# Define functions which animate LEDs in various ways.
def colorWipe(strip, color, wait_ms=50):
    """Wipe color across display a pixel at a time."""
    for i in range(strip.numPixels()):
        strip.setPixelColor(i, color)
        strip.show()
        time.sleep(wait_ms / 1000.0)


class MockExitEvent:
    def is_set(self):
        return False


def main():
    print("Press Ctrl-C to quit.")

    runFullVideoExtraction(MockExitEvent())


if __name__ == "__main__":
    main()
