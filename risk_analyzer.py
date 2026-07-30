def calculate_risk(overlap_ratio):
    """
    Classify flood risk based on overlap ratio.

    Args:
        overlap_ratio (float): Value between 0 and 1

    Returns:
        str: LOW, MEDIUM or HIGH
    """

    if overlap_ratio >= 0.50:
        return "HIGH"

    elif overlap_ratio >= 0.20:
        return "MEDIUM"

    else:
        return "LOW"