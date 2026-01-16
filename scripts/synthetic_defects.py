import cv2
import numpy as np
import random
import os

def add_scratch(image):
    img = image.copy()
    h, w = img.shape[:2]
    x1, y1 = random.randint(0, w), random.randint(0, h)
    x2, y2 = random.randint(0, w), random.randint(0, h)
    cv2.line(img, (x1, y1), (x2, y2), (50, 50, 50), thickness=2)
    return img

def add_rust(image):
    img = image.copy()
    rust = np.zeros_like(img)
    cv2.circle(
        rust,
        (random.randint(0, img.shape[1]), random.randint(0, img.shape[0])),
        random.randint(10, 40),
        (0, 80, 150),
        -1
    )
    return cv2.addWeighted(img, 1, rust, 0.4, 0)

def generate_defect(image):
    if random.choice(["scratch", "rust"]) == "scratch":
        return add_scratch(image)
    return add_rust(image)
INPUT_IMAGE = "data/good/washer.jpg"
OUTPUT_DIR = "outputs/defective_images"

os.makedirs(OUTPUT_DIR, exist_ok=True)

img = cv2.imread(INPUT_IMAGE)
assert img is not None, "❌ Image not found"

# Generate multiple defective images
for i in range(10):
    defective = generate_defect(img)
    out_path = os.path.join(OUTPUT_DIR, f"defect_{i}.jpg")
    cv2.imwrite(out_path, defective)

print("✅ Defective images generated")