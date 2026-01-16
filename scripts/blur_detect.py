import cv2

def blur_score(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    score = cv2.Laplacian(gray, cv2.CV_64F).var()
    return score

def check_blur(image, warning=80, alarm=60):
    score = blur_score(image)
    if score < alarm:
        return "RED", score
    elif score < warning:
        return "YELLOW", score
    return "GREEN", score
