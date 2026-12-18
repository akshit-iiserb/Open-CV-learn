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
    cv.destroyAllWindows()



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


def colorspace():
    os.makedirs("colorspace", exist_ok=True)
    for filename,img in readimg():

        #print(img.shape)

        img_color=cv.cvtColor(img,cv.COLOR_BGR2GRAY) #There are multiple colorspaces . main are RGB,BGR,HSV,GRAYSCALE
        #print(img_color.shape)

        #Originally the Images are in BGR color format.If we swap the position of R and B, it becomes RGB colorspace.
        #Both BGR and RGB color spaces are three channel.That means they are represented by a 3D numpy array.
        #A grayscale color space Has only one channel?So it is a 1D numpy array.
        #HSV color space stands for Hue Saturation Value. It is used in object detection, color detection in OpenCV.

        filename,ext=os.path.splitext(filename)
        filename=filename+"processed"+ext

        out_path=os.path.join(os.path.join(os.getcwd()),"colorspace",filename)
        cv.imwrite(out_path,img_color)


def blur_images():
    # Blur is used to reduce noise from a picture. The drawback being that we lose some details of the picture.
    os.makedirs("blured_images", exist_ok=True)
    for filename, img in readimg():

        k_size = 11 # k_size (kernel size) defines the width and height of the sliding grid of neighboring pixels evaluated around each pixel.More k_size , more is the blur.
        img_color = cv.medianBlur(img,k_size)

        # cv.blur(img, (k1, k2)) -> Averaging blur: replaces each pixel with the simple average of its neighbors. k1 and k2 may or may not be equal.
        # cv.GaussianBlur(img, (k1, k2), sigmaX) -> Gaussian blur: uses a weighted average giving closer neighbors more importance for a smoother blur. k1 and k2 must be odd; sigmaX is standard deviation the Gaussian bell curve (the mathematical weight formula) (0 = auto).
        # cv.medianBlur(img, k) -> Median blur: picks the middle pixel value in the k x k grid, removing salt-and-pepper noise while keeping edges sharp. k must be a single odd integer.

        #Salt-and-pepper noise (often typed as "salt paper noise") is a type of image distortion that shows up as random, isolated pure white (255) and pure black (0) pixels scattered across an image—making it look as if someone sprinkled salt and black pepper over the photo.
        
        filename, ext = os.path.splitext(filename)
        filename = filename + "_blurred" + ext

        #Start with cv.GaussianBlur() as your default for general smoothing and edge detection, switch to cv.medianBlur() when you see sharp black/white specks, and use cv.blur() only when you need maximum speed.

        out_path = os.path.join(os.path.join(os.getcwd()), "blured_images", filename)
        cv.imwrite(out_path, img_color)

def simple_threshold():
    #thresholding is an image segmentation technique that converts a grayscale image into a binary (black-and-white) image by comparing each pixel's intensity against a set threshold value.
    os.makedirs("simple_threshold", exist_ok=True)
    for filename,img in readimg():
        img_color=cv.cvtColor(img,cv.COLOR_BGR2GRAY) 
    
        success,img_threshold=cv.threshold(img_color,100,255,cv.THRESH_BINARY) #global threshold (simple threshold)

        filename,ext=os.path.splitext(filename)
        filename=filename+"threshold"+ext
    
        out_path=os.path.join(os.path.join(os.getcwd()),"simple_threshold",filename)
        cv.imwrite(out_path,img_threshold)
    
    
    

def adaptive_threshold():
    pass

def edge_dectation():
    pass