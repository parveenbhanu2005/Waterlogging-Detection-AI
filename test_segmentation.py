import cv2
from analysis.water_segment import segment_frame

# Load video
video = cv2.VideoCapture("input/test.mp4.mp4")  # Change to test.mp4 if you renamed it

if not video.isOpened():
    print("❌ Cannot open video!")
    exit()

while True:
    ret, frame = video.read()

    if not ret:
        break

    # Run segmentation
    results = segment_frame(frame)

    # Draw segmentation results
    annotated_frame = results.plot()

    cv2.imshow("YOLOv8 Segmentation", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

video.release()
cv2.destroyAllWindows()