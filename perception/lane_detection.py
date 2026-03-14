import cv2
import numpy as np

def detect_lanes_overlay(image):
    """
    Applies simple lane detection using Canny & Hough Transform 
    and overlays the found lines onto the original image.
    Provides visual lane context to demonstrate perception pipeline.
    """
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blur, 50, 150)
    
    # Region of Interest (Bottom half of the screen generally)
    h, w = image.shape[:2]
    polygons = np.array([[
        (0, h),
        (w, h),
        (int(w*0.55), int(h*0.6)),
        (int(w*0.45), int(h*0.6))
    ]])
    
    mask = np.zeros_like(edges)
    cv2.fillPoly(mask, polygons, 255)
    masked_edges = cv2.bitwise_and(edges, mask)
    
    # Hough Line Transform
    lines = cv2.HoughLinesP(masked_edges, rho=1, theta=np.pi/180, threshold=50, 
                            minLineLength=50, maxLineGap=150)
    
    line_image = np.zeros_like(image)
    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0]
            # Draw green lines
            cv2.line(line_image, (x1, y1), (x2, y2), (0, 255, 0), 5)
            
    # Combine original image with lines
    overlay_image = cv2.addWeighted(image, 0.8, line_image, 1, 1)
    return overlay_image
