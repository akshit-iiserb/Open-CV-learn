import cv2 as cv
import os

base_path=os.path.join(os.getcwd(),"images")




def readimg():
    for filename in sorted(os.listdir(base_path)):
        img=cv.imread(os.path.join(base_path,filename))

        if img is None:
            continue
        yield filename , img 

