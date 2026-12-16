import cv2 as cv
import os

#reading image 
def readimg(path):
    img=cv.imread(path) #img is a 3d numpy array with 0:B , 1:G , 2:R
    if img is None:
        print(f"no image found at {path}")
    return img

#showing image 
def showimg(img):
    if img is not None:
        cv.imshow("image",img)
        cv.waitKey(0)
        cv.destroyAllWindows()

#write path
def writeimg(img):
    if img is not None:
        cv.imwrite(os.path.join(os.getcwd(),"images","img.png"),img)

def readVideo(path):
    video=cv.VideoCapture(path)
    while True:
        success , frame=video.read()
        if success is True:
            cv.imshow("frame",frame)
        if cv.waitKey(1) == ord('q'):
            break
    video.release()
    cv.destroyAllWindows




def main():

    img_path=os.path.join(os.path.dirname(__file__),"..","..","images","image.png")
    vid_path=os.path.join(os.path.dirname(__file__),"..","..","videos","test.mp4")

    img=readimg(img_path)

    writeimg(img)

    readVideo(vid_path)
    

    



if __name__ == "__main__":
    main()

