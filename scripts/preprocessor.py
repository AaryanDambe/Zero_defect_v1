#print("Hello BOY!!")
import cv2
from rotate_correct import correct_rotation
from roi_crop import crop_center_roi
from blur_detect import check_blur

img = cv2.imread("data/raw/good/input.jpg")

img = correct_rotation(img)
img = crop_center_roi(img)

status, blur = check_blur(img)
print(f"Camera Status: {status}, Blur Score: {blur}")

cv2.imwrite("data/processed/output2.jpg", img)
