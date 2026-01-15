import cv2
import numpy as np


def get_image():
    image_path = r'src\PLL_patterns\H_perm\blue_front.png'
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Could not read {image_path}")
    target_width = 640
    scale = target_width / img.shape[1]
    new_height = int(img.shape[0] * scale)
    img_resized = cv2.resize(img, (target_width, new_height))
    return img_resized
