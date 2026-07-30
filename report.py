import csv
import os
from datetime import datetime


def save_report(vehicle_id, overlap, risk):
    """
    Save vehicle risk information to a CSV report.
    """

    os.makedirs("reports", exist_ok=True)

    file_path = "reports/flood_report.csv"

    file_exists = os.path.isfile(file_path)

    with open(file_path, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Time",
                "Vehicle ID",
                "Overlap",
                "Risk"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            vehicle_id,
            f"{overlap:.2f}",
            risk
        ])

    print(f"📄 Report updated: {file_path}")