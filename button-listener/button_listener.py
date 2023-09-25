#!/usr/bin/env python

import RPi.GPIO as GPIO
import urllib.request

#########################
# Global Constants
HOME = "."
# Don't use run pins or GPIO 4
GPIO_IN = 23  # normally open
GPIO_LED = 24
GPIO_OUT = 25 # normally closed

#########################
# Global Variables
fileLog = open(HOME + '/onOff.log', 'w+')
LEDon = True
Debug = True
ButtonOut = True # assume the button i sin the out position
StartTime = 0.0
activate = False

def buttonPush(channel):
    print("buttonPush")
    global activate
    activate = not activate
    # /toggleActivation?activate=${activate}
    url = f"http://localhost:8081/toggleActivation?activate={activate}"
    print(f"Making req to {url}")
    contents = urllib.request.urlopen(url).read()
    print(f"Response received: {contents}")


#########################
# start of main
print("onOff started")

# Disable warnings
GPIO.setwarnings(False)

# turn on gpio pins
GPIO.setmode(GPIO.BCM)

GPIO.setup(GPIO_IN, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.add_event_detect(GPIO_IN, GPIO.FALLING, callback=buttonPush, bouncetime=500)

GPIO.setup(GPIO_LED, GPIO.OUT)

# turn on LED
if LEDon:
    print("Push Button LED on")
    GPIO.output(GPIO_LED,True)
else:
    print("Push Button Ring LED off")
    GPIO.output(GPIO_LED,False)

try:
    while True:
        # there is no point in running all the time
        # because the GPIO will cause an interrupt
        # time.sleep(1)
        pass

except KeyboardInterrupt: # trap a CTRL+C keyboard interrupt
    print("keyboard exception occurred")

except Exception as ex:
    print("ERROR: an unhandled exception occurred: " + str(ex))

finally:
    GPIO.cleanup()
    print("onOff terminated")
    fileLog.close()
