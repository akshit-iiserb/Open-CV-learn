import numpy as np
import cv2

def get_limits(color):
    c = np.uint8([[color]])
    hsvC = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)

    hue = int(hsvC[0][0][0])

    # Clamp values so uint8 doesn't wrap around
    lower_hue = max(0, hue - 7)
    upper_hue = min(179, hue + 7)

    # Higher minimum saturation (150) filters out skin tones and warm walls
    lowerLimit = np.array([lower_hue, 150, 100], dtype=np.uint8)
    upperLimit = np.array([upper_hue, 255, 255], dtype=np.uint8)

    return lowerLimit, upperLimit
