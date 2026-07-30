import cv2
import numpy as np

def detect_water(frame):
    """
    Detect possible waterlogged regions using HSV color segmentation.
    Returns:
        mask  -> Binary mask of water regions
        boxes -> Bounding boxes around detected water areas
    """

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Adjust these values later based on your videos
    lower = np.array([80, 20, 20])
    upper = np.array([140, 255, 255])

    mask = cv2.inRange(hsv, lower, upper)

    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.dilate(mask, kernel, iterations=2)

    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    boxes = []

    for cnt in contours:
        area = cv2.contourArea(cnt)

        if area > 3000:
            x, y, w, h = cv2.boundingRect(cnt)
            boxes.append((x, y, w, h))

    return mask, boxes