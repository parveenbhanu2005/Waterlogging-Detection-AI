import cv2
import os
from datetime import datetime


def save_evidence(frame, vehicle_id):
    """
    Save a screenshot when a HIGH risk event occurs.
    """

    os.makedirs("evidence", exist_ok=True)

    filename = f"vehicle_{vehicle_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
    filepath = os.path.join("evidence", filename)

    cv2.imwrite(filepath, frame)

    print(f"📸 Evidence saved: {filepath}")

    return filepath