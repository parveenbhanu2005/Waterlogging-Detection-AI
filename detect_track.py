from ultralytics import YOLO

# Load the model once
model = YOLO("models/yolov8n.pt")

def detect_and_track(frame):
    """
    Detect and track objects in a video frame.
    Returns:
        detections = [
            {
                "track_id": int,
                "class": str,
                "bbox": [x1, y1, x2, y2],
                "conf": float
            }
        ]
    """

    results = model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml",
        verbose=False
    )

    detections = []

    if results and results[0].boxes is not None:
        boxes = results[0].boxes

        for box in boxes:
            track_id = int(box.id.item()) if box.id is not None else -1
            cls = model.names[int(box.cls.item())]
            conf = float(box.conf.item())
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            detections.append({
                "track_id": track_id,
                "class": cls,
                "bbox": [x1, y1, x2, y2],
                "conf": conf
            })

    return detections