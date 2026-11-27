
from src.vision.frame_processor import process_frames
from src.alerts.alert_engine import check_loitering_alert


def main():

    print("\n===== DRONE SECURITY ANALYST AGENT =====")

    events = process_frames()

    print(f"\nTotal processed events: {len(events)}")

    alerts = check_loitering_alert(events)

    print("\n===== SECURITY ALERTS =====")

    if alerts:
        for alert in alerts:
            print("\nAlert Type:", alert["alert_type"])
            print("Severity:", alert["severity"])
            print("Location:", alert["location"])
            print("Message:", alert["message"])
    else:
        print("No security alerts detected.")


if __name__ == "__main__":
    main()
