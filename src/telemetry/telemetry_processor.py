
import json
from pathlib import Path


def load_telemetry():
    """Load simulated drone telemetry from the JSON file."""

    project_root = Path(__file__).resolve().parents[2]

    file_path = project_root / "data" / "sample_telemetry.json"

    with open(file_path, "r", encoding="utf-8") as file:
        telemetry_data = json.load(file)

    return telemetry_data


if __name__ == "__main__":
    telemetry = load_telemetry()

    for record in telemetry:
        print(
            f"Frame: {record['frame_id']} | "
            f"Time: {record['timestamp']} | "
            f"Location: {record['location']} | "
            f"Altitude: {record['altitude']}m | "
            f"Battery: {record['battery']}%"
        )
