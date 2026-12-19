import cv2 as cv
from PIL import Image
from utils import get_limits


color=[0,255,255] #yellow in BGR color space 
cap=cv.VideoCapture(0)
while True:
    success, frame=cap.read()
    if not success:
        break
    frame=cv.flip(frame,1) #cv.flip() Is used to flip an image , First parameter is the image Pass one to flip it horizontally. Pass 0 to flip it vertically, pass -1 to flip it both ways.
    img_hsv=cv.cvtColor(frame,cv.COLOR_BGR2HSV)
    l,u=get_limits(color)

    mask=cv.inRange(img_hsv,l,u)
    mask_=Image.fromarray(mask)

    bbox=mask_.getbbox()

    if bbox is not None:
        x1,y1,x2,y2=bbox
        cv.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),5)

    cv.imshow("frame",frame)
    if cv.waitKey(40) & 0xFF == ord("q"):
        break
cap.release()
cv.destroyAllWindows()