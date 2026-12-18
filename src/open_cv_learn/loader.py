import cv2 as cv
import os

base_path=os.path.join(os.getcwd(),"images")




def readimg():
    for filename in sorted(os.listdir(base_path)):
        img=cv.imread(os.path.join(base_path,filename))

        if img is None:
            continue
        yield filename , img 

def showimg(img):
    cv.imshow("img",img)
    cv.waitKey(0)


def readvid(path):
    vid=cv.VideoCapture(path)
    while True:
        success,frame=vid.read()
        if not success:
            break
        cv.imshow("frame",frame)
        if cv.waitKey(25)== ord("q"):
            break
    vid.release()
    cv.distroyAllWindows()



def resize():
   os.makedirs("resized_images",exist_ok=True)
   for filename , img in readimg():
       img_resized=cv.resize(img,(300,300)) #(w,h) but when .shape is use it prints (h,w)
       file,ext=os.path.splitext(filename)
       resized_filename="resized_"+file+ext
       out_path=os.path.join(".","resized_images",resized_filename)
       cv.imwrite(out_path,img_resized)

def crop():
    os.makedirs("cropped_images",exist_ok=True)
    for filename in sorted(os.listdir(os.path.join(".","resized_images"))):
        img=cv.imread(os.path.join(os.getcwd(),"resized_images",filename))
        cropped_img=img[50:250,50:250]
        file,ext=os.path.splitext(filename)
        cropped_filename=file+"_cropped"+ext
        out_path=os.path.join(".","cropped_images",cropped_filename)
        cv.imwrite(out_path,cropped_img)        
