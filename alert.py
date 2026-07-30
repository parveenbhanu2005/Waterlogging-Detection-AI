from datetime import datetime


def show_alert(vehicle_id, risk_level):
    """
    Display a flood alert.
    """

    if risk_level == "HIGH":
        print("=" * 50)
        print("🚨 HIGH RISK FLOOD ALERT 🚨")
        print(f"Vehicle ID : {vehicle_id}")
        print(f"Risk Level : {risk_level}")
        print(f"Time       : {datetime.now().strftime('%H:%M:%S')}")
        print("=" * 50)

    elif risk_level == "MEDIUM":
        print(f"⚠ Medium Risk - Vehicle {vehicle_id}")

    else:
        print(f"✅ Vehicle {vehicle_id} is Safe")