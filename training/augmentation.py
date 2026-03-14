import cv2
import numpy as np

def random_brightness(image):
    """ Apply brightness variation. """
    hsv = cv2.cvtColor(image, cv2.COLOR_RGB2HSV)
    ratio = 1.0 + 0.4 * (np.random.rand() - 0.5)
    hsv[:, :, 2] = np.clip(hsv[:, :, 2] * ratio, 0, 255).astype(np.uint8)
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)

def random_flip(image, steering_angle):
    """ Horizontal flipping with inverted steering angle. """
    if np.random.rand() < 0.5:
        image = cv2.flip(image, 1)
        steering_angle = -steering_angle
    return image, steering_angle

def apply_augmentations(image, steering_angle):
    """ Apply a pipeline of augmentations to improve model robustness. """
    image = random_brightness(image)
    image, steering_angle = random_flip(image, steering_angle)
    # Could also add slight rotation
    if np.random.rand() < 0.5:
        h, w = image.shape[:2]
        center = (w/2, h/2)
        angle = (np.random.rand() - 0.5) * 10 # +/- 5 degrees
        M = cv2.getRotationMatrix2D(center, angle, 1.0)
        image = cv2.warpAffine(image, M, (w, h))
        
    return image, steering_angle
