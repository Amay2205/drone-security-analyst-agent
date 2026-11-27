
import json
from pathlib import Path


def load_frame_data():
    """Load simulated video frame descriptions."""

    project_root = Path(__file__).resolve().parents[2]

    file_path = project_root / "data" / "sample_frames.json"

    with open(file_path, "r", encoding="utf-8") as file:
        frame_data = json.load(file)

    return frame_data


def process_frames():
    """Combine frame descriptions with drone telemetry."""

    project_root = Path(__file__).resolve().parents[2]

    telemetry_path = project_root / "data" / "sample_telemetry.json"

    with open(telemetry_path, "r", encoding="utf-8") as file:
        telemetry_data = json.load(file)

    frame_data = load_frame_data()

    telemetry_lookup = {
        item["frame_id"]: item for item in telemetry_data
    }

    processed_events = []

    for frame in frame_data:

        frame_id = frame["frame_id"]
        telemetry = telemetry_lookup.get(frame_id)

        if telemetry is None:
            continue

        event = {
            "frame_id": frame_id,
            "timestamp": telemetry["timestamp"],
            "location": telemetry["location"],
            "altitude": telemetry["altitude"],
            "description": frame["description"],
            "objects": frame["objects"],
            "activity": frame["activity"]
        }

        processed_events.append(event)

    return processed_events


if __name__ == "__main__":

    events = process_frames()

    for event in events:
        print("\n-----------------------------")
        print("Frame ID:", event["frame_id"])
        print("Time:", event["timestamp"])
        print("Location:", event["location"])
        print("Description:", event["description"])
        print("Objects:", event["objects"])
        print("Activity:", event["activity"])
