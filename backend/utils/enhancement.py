import cv2
import numpy as np

def adjust_gamma(image, gamma=1.5):
    """Applies gamma correction to improve visibility."""
    invGamma = 1.0 / gamma
    table = np.array([((i / 255.0) ** invGamma) * 255
      for i in np.arange(0, 256)]).astype("uint8")
    return cv2.LUT(image, table)

def apply_clahe(image):
    """Applies Contrast Limited Adaptive Histogram Equalization"""
    # Convert to LAB color space
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    
    # Apply CLAHE to L-channel
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    cl = clahe.apply(l)
    
    # Merge and convert back to BGR
    limg = cv2.merge((cl,a,b))
    final = cv2.cvtColor(limg, cv2.COLOR_LAB2BGR)
    return final

def enhance_low_light(image):
    """
    Pipeline for enhancing low-light/low-visibility images.
    Uses classical approaches as a fast approximation.
    """
    # 1. Apply CLAHE for local contrast
    clahe_img = apply_clahe(image)
    
    # 2. Apply general gamma correction to brighten
    enhanced_img = adjust_gamma(clahe_img, gamma=1.2)
    
    return enhanced_img
