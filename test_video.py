import cv2
from detection.detect_track import detect_and_track

# Open input video
video = cv2.VideoCapture("input/test.mp4.mp4")

if not video.isOpened():
    print("❌ Cannot open video!")
    exit()

# Video properties
width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = video.get(cv2.CAP_PROP_FPS)

# Save output video
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(
    "output_video/result.mp4",
    fourcc,
    fps,
    (width, height)
)

while True:
    ret, frame = video.read()

    if not ret:
        break

    detections = detect_and_track(frame)

    for det in detections:

        x1, y1, x2, y2 = det["bbox"]

        label = f'{det["class"]} ID:{det["track_id"]}'

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)

        cv2.putText(
            frame,
            label,
            (x1, y1-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0,255,0),
            2
        )

    out.write(frame)

    cv2.imshow("Waterlogging Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
out.release()
cv2.destroyAllWindows()

print("✅ Video processing completed!")
print("Saved to: output_video/result.mp4")