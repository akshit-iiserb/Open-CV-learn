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
        #A grayscale color space Has only one channel?So it is a 2D numpy array.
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
    #Image segmentation is a computer vision technique that divides a digital image into distinct, meaningful groups of pixels (called segments or masks) so a computer can locate and understand exact object boundaries.
    #Used in autonomous vehicles, medical imaging, photo and video editing, satellite and agriculture analysis.
    #threshold is a dividing line or cutoff point—a boundary where something changes from one state to another.
    #In OpenCV and image processing, a threshold value is a specific brightness level (typically between 0 and 255) that acts as a cutoff to sort pixels into two groups. Any pixel value above the threshold is assigned to the brighter group (maximum value), while any value at or below it is assigned to the darker group (0).
    #Did image 10 for this particular thing.
    #Will fail for image 11.

    os.makedirs("simple_threshold", exist_ok=True)
    for filename,img in readimg():
        img_color=cv.cvtColor(img,cv.COLOR_BGR2GRAY) 
    
        retval,img_threshold=cv.threshold(img_color,150,255,cv.THRESH_BINARY) 
        
        # 100 is the threshold value , 255 is the maximum value provided to the pixle that passes threshold value , cv.THRESH_BINARY is the thresholding type . There are multiple types of thresholding. This particular one (Binary) is the most commonly used.
        #Yes, retval , (short for return value) returns the exact threshold value that was used.
        #cv.thresholder() does not have a parameter for minimum value, but we can use numpy for that.

        #Simple (global) thresholding fails whenever lighting or background brightness is uneven across the image, because one fixed cutoff number cannot separate objects from the background everywhere at once.Hence we use Adaptive thresholding.

        filename,ext=os.path.splitext(filename)
        filename=filename+"threshold"+ext
    
        out_path=os.path.join(os.path.join(os.getcwd()),"simple_threshold",filename)
        cv.imwrite(out_path,img_threshold)
    
    
    

def adaptive_threshold():
    #Adaptive thresholding calculates a different cutoff value for every small neighborhood of pixels (block), rather than applying one single cutoff across the entire image.
    #This makes it ideal for images with uneven lighting, shadows, or gradients (like a photo of a receipt or book page taken under a desk lamp).

    #Instead of comparing every pixel to one fixed number (like 100), OpenCV slides a small window (for example, 11 × 11 pixels) across the image:
    #1. It looks at the average or weighted average brightness of the surrounding pixels inside that small window.
    #2. It subtracts a fine-tuning constant (C) to set a local threshold just for the center pixel.
    #3. Because each region gets its own cutoff, dark text in a shadowed corner and dark text in a bright corner are both separated cleanly from the background.

    #In adaptive thresholding, OpenCV calculates a separate threshold value automatically for every single pixel based on its surrounding neighborhood.

    os.makedirs("adaptive_threshold", exist_ok=True)
    for filename,img in readimg():
        img=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
        img_adaptive = cv.adaptiveThreshold(
            img, 
            255,                            # Max value assigned to passing pixels
            cv.ADAPTIVE_THRESH_GAUSSIAN_C,  # Method to calculate local threshold , The other method to calculate the local threshold is cv.ADAPTIVE_THRESH_MEAN_C.
            cv.THRESH_BINARY,               # Thresholding type
            21,                             # Block size (must be an odd number > 1)
            10                               # Constant C subtracted from the local mean
            )


        filename,ext=os.path.splitext(filename)
        filename=filename+"adaptive_threshold"+ext
    
        out_path=os.path.join(os.path.join(os.getcwd()),"adaptive_threshold",filename)
        cv.imwrite(out_path,img_adaptive)
    

def edge_dectation():

    #Edge detection in OpenCV is the process of finding sharp jumps in brightness within an image to locate the boundaries and outlines of objects.
    #Instead of keeping colors or shading, an edge detector turns an image into a line-drawing map showing where objects begin and end.
    #Canny Edge Detection (cv.Canny) is by far the most widely used edge detector in OpenCV because it produces clean, thin (1-pixel-wide) outlines while filtering out most image noise automatically.
    #Other kinds of image detection also exist.

    os.makedirs("edge_detector", exist_ok=True)
    for filename,img in readimg():

        
        img_edge=cv.Canny(img,50,100) #(image, lower_threshold, upper_threshold)
        #The lower threshold (threshold1) and upper threshold (threshold2) are two brightness-jump cutoffs that Canny uses to decide which edges are real and which ones are just noise.
        #Adjust the upper threshold (threshold2) to choose which objects show up (raise it to remove clutter, lower it to catch faint objects). Adjust the lower threshold (threshold1) to fix broken lines (lower it to connect dashed gaps in an outline, raise it to trim messy stray branches off an edge
        #use cv.erode and cv.dilate to fix the boders , erode to increase and dilate to decrease.
        filename,ext=os.path.splitext(filename)
        filename=filename+"_edge"+ext

        out_path=os.path.join(os.path.join(os.getcwd()),"edge_detector",filename)
        cv.imwrite(out_path,img_edge)


def draw_line():
    os.makedirs("shape", exist_ok=True)
    for filename,img in readimg():

        img_line=cv.line(img,(100,150),(200,100),(0,255,0),-1) #(img,(x-coordinate),(y-coordinate),(color),thickness of the border)
        #The thickness must be a positive number. Thickness is measured in pixels.Thickness of one means draw a line one pixel wide.
        
        filename,ext=os.path.splitext(filename)
        filename=filename+"_line"+ext

        out_path=os.path.join(os.path.join(os.getcwd()),"shape",filename)
        cv.imwrite(out_path,img_line)

def draw_rec():
    os.makedirs("shape", exist_ok=True)
    for filename,img in readimg():

        img_rectangle=cv.rectangle(img,(100,150),(200,100),(0,255,0),3) #(img,(coordinate of top left corner of the rectangle),(coordinate of the bottom right corner of the rectangle),color,thickness)
        #If we put thickness as a negative number , we get a solid shape.No matter what the negative number is, it will produce the exact same solid shape.
        
        filename,ext=os.path.splitext(filename)
        filename=filename+"_rectangle"+ext

        out_path=os.path.join(os.path.join(os.getcwd()),"shape",filename)
        cv.imwrite(out_path,img_rectangle)

def draw_circle():
    os.makedirs("shape", exist_ok=True)
    for filename,img in readimg():

        img_line=cv.circle(img,(100,150),15,(0,0,255),3) #(img,center point , radius , color , thickness)
        #Negative number gives a field shape.
        
        filename,ext=os.path.splitext(filename)
        filename=filename+"_circle"+ext

        out_path=os.path.join(os.path.join(os.getcwd()),"shape",filename)
        cv.imwrite(out_path,img_line)

def put_text():
    os.makedirs("shape", exist_ok=True)
    for filename,img in readimg():

        img_text=cv.putText(img,"hello",(250,300),cv.FONT_HERSHEY_SIMPLEX,2,(255,255,0),2)

        #(img, text, (Coordinate of the bottom left corner of the text.), Font type , fontScale, color, thickness=1)
        #OpenCV provides multiple font types.
        #Font scale is a float number that scales the base size of the chosen font.

        
        filename,ext=os.path.splitext(filename)
        filename=filename+"_text"+ext

        out_path=os.path.join(os.path.join(os.getcwd()),"shape",filename)
        cv.imwrite(out_path,img_text)


def contours():
    os.makedirs("contours", exist_ok=True)
    for filename,img in readimg():

        img_gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
        ret, thresh=cv.threshold(img_gray,127,255,cv.THRESH_BINARY_INV)
        contours,hierarchy=cv.findContours(thresh,cv.RETR_TREE,cv.CHAIN_APPROX_SIMPLE)

        for cnt in contours:
            #if cv.contourArea(cnt)>200
            x1,y1,w,h=cv.boundingRect(cnt)
            cv.rectangle(img,(x1,y1),(x1+w,y1+h),(0,0,255),2)


        
        filename,ext=os.path.splitext(filename)
        filename=filename+"_con"+ext

        out_path=os.path.join(os.path.join(os.getcwd()),"contours",filename)
        cv.imwrite(out_path,img)
    