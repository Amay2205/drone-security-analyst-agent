
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.alerts.alert_engine import check_loitering_alert


# Simulated test observations (not actual BLIP detections)
test_events = [
    {
        "frame_id": 101,
        "timestamp": "2026-11-27T00:00:00",
        "location": "Main Gate",
        "objects": ["person"],
        "activity": "standing"
    },
    {
        "frame_id": 102,
        "timestamp": "2026-11-27T00:02:00",
        "location": "Main Gate",
        "objects": ["person"],
        "activity": "standing"
    }
]


# Run alert detection
alerts = check_loitering_alert(test_events)

print("\n--- Loitering Alert Test ---")

if alerts:
    for alert in alerts:
        print(alert)

    print("\nTEST PASSED: Alert generated successfully.")

else:
    print("TEST FAILED: No alert generated.")

print("\nTest completed.")
