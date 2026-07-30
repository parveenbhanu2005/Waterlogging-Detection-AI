import cv2
from analysis.water_detector import detect_water

# Open video
video = cv2.VideoCapture("input/test.mp4.mp4")

if not video.isOpened():
    print("❌ Cannot open video!")
    exit()

while True:
    ret, frame = video.read()

    if not ret:
        break

    # Detect water
    mask, boxes = detect_water(frame)

    # Draw detected water regions
    for (x, y, w, h) in boxes:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 3)
        cv2.putText(
            frame,
            "Water",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 0, 0),
            2
        )

    cv2.imshow("Water Detection", frame)
    cv2.imshow("Water Mask", mask)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

video.release()
cv2.destroyAllWindows()