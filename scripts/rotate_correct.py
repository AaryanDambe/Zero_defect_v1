from email.mime import image
import cv2
import numpy as np
#image = cv2.imread('scripts/input.jpg')
def correct_rotation(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)

    lines = cv2.HoughLines(edges, 1, np.pi / 180, 200)
    if lines is None:
        return image

    angles = []
    for rho, theta in lines[:10]:
        angle = (theta - np.pi / 2) * 180 / np.pi
        angles.append(angle)

    median_angle = np.median(angles)
    h, w = image.shape[:2]
    M = cv2.getRotationMatrix2D((w//2, h//2), median_angle, 1)
    return cv2.warpAffine(image, M, (w, h))
