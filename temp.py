# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""
# Resim aktarma

import cv2

img = cv2.imread("messi.jpg")

cv2.imshow("First pic", img)

k = cv2.waitKey(0) & 0xFF

if k == 27:
    cv2.destroyAllWindows()
elif k == ord('s'):
    cv2.imwrite("mess_gray.png", img)
    
# Videoyu içe aktarma
import cv2
import time

video_name = "test_video.mp4"

cap = cv2.VideoCapture(video_name)

print("Width : ", cap.get(3))
print("Height : ", cap.get(4))

if cap.isOpened() == False:
    print("Error")
    
while True:
    ret, frame = cap.read()
    
    if ret == True:
        time.sleep(0.01) # delay time
        
    else:
        break
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
cap.release()
cv2.destroyAllWindows()    

# Kameradan Video kaydı yapma

import cv2

cap = cv2.VideoCapture(0)

width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
print(width, height)

writer = cv2.VideoWriter("video_capture.mp4", cv2.VideoWriter_fourcc(*"DIVX"), 20, (width, height))

while True:
    ret, frame = cap.read()
    cv2.imshow("Video", frame)
    
    #save
    writer.write(frame)
    
    if cv2.waitKey(1) & 0xFF == ord("q") : break

cap.release()
writer.release()
cv2.destroyAllWindows()