from ultralytics import YOLO
import cv2

# Load YOLOv8 Segmentation Model
model = YOLO("yolov8n-seg.pt")


def segment_frame(frame):
    """
    Performs segmentation on a single frame.

    Args:
        frame: OpenCV image (BGR)

    Returns:
        YOLO Results object
    """
    results = model.predict(
        source=frame,
        conf=0.35,
        verbose=False
    )

    return results[0]