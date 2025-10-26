import cv2
import time

vidcap = cv2.VideoCapture(0)
vidcap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
success, image = vidcap.read()
count = 0

while success:
  cv2.imwrite("image-dump/frame%d.jpg" % count, image)     # save frame as JPEG file      
  success, image = vidcap.read()
  print('Read a new frame: ', success)
  count += 1
  time.sleep(3)
  if count > 10:
    break
