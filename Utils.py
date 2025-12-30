import cv2
import numpy as np 
def check_image_quality(image):

    gray=cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    brightness=np.mean(gray)
    if brightness<40:
        return False, "Image is too dark"
    if brightness>220:
        return False, "Image is too bright"

    laplacian_var=cv2.Laplacian(gray,cv2.CV_64F).var()
    if laplacian_var<100:
        return False, "Image is too blurry"
    return True, "Image quality is acceptable"