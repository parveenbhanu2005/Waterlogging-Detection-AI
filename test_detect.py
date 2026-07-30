import cv2
from detection.detect_track import detect_and_track

# Read a test image
image = cv2.imread("input/test.jpg")

if image is None:
    print("❌ Image not found! Place test.jpg inside the input folder.")
    exit()

detections = detect_and_track(image)

print("\nDetected Objects:")
for det in detections:
    print(det)