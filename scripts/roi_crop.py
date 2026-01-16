import cv2

def crop_center_roi(image, scale=0.6):
    h, w = image.shape[:2]
    new_w, new_h = int(w * scale), int(h * scale)

    x1 = (w - new_w) // 2
    y1 = (h - new_h) // 2

    return image[y1:y1+new_h, x1:x1+new_w]
