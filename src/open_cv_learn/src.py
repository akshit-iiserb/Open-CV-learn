import cv2 as cv
import os
from open_cv_learn import loader

base_path=os.path.join(os.getcwd())

def processing():
    os.makedirs("processed_images", exist_ok=True)
    for filename,img in loader.readimg():

        #print(img.shape)

        img_color=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
        print(img_color.shape)

        filename,ext=os.path.splitext(filename)
        filename=filename+"processed"+ext

        out_path=os.path.join(base_path,"processed_images",filename)
        cv.imwrite(out_path,img_color)



if __name__=="__main__":

    #readvid(os.path.join(".","videos","test.mp4"))
    #processing()
    #loader.resize()
    loader.crop()