import cv2
from analysis.evidence import save_evidence

frame = cv2.imread("input/test.jpg")

if frame is None:
    print("Image not found!")
else:
    save_evidence(frame, 3)