def calculate_overlap(vehicle_box, water_box):
    """
    Calculate the overlap ratio between a vehicle bounding box
    and a water bounding box.

    Args:
        vehicle_box: (x1, y1, x2, y2)
        water_box: (x1, y1, x2, y2)

    Returns:
        overlap_ratio (0.0 to 1.0)
    """

    vx1, vy1, vx2, vy2 = vehicle_box
    wx1, wy1, wx2, wy2 = water_box

    # Find intersection
    ix1 = max(vx1, wx1)
    iy1 = max(vy1, wy1)
    ix2 = min(vx2, wx2)
    iy2 = min(vy2, wy2)

    if ix2 <= ix1 or iy2 <= iy1:
        return 0.0

    intersection = (ix2 - ix1) * (iy2 - iy1)

    vehicle_area = (vx2 - vx1) * (vy2 - vy1)

    return intersection / vehicle_area
