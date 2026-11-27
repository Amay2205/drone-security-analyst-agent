
import json
from pathlib import Path


def load_json(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def build_event_index(project_root):

    captions_path = project_root / "data" / "blip_captions.json"
    telemetry_path = project_root / "data" / "sample_telemetry.json"

    captions = load_json(captions_path)
    telemetry = load_json(telemetry_path)

    # Index telemetry records by frame ID for quick lookup
    telemetry_by_frame = {
        record["frame_id"]: record
        for record in telemetry
    }

    events = []

    for caption_record in captions:

        frame_name = caption_record["frame"]
        frame_id = int(
            frame_name.replace("frame_", "").replace(".jpg", "")
        )

        telemetry_record = telemetry_by_frame.get(frame_id)

        event = {
            "frame_id": frame_id,
            "frame": frame_name,
            "timestamp": (
                telemetry_record["timestamp"]
                if telemetry_record else None
            ),
            "location": (
                telemetry_record["location"]
                if telemetry_record else None
            ),
            "altitude": (
                telemetry_record["altitude"]
                if telemetry_record else None
            ),
            "description": caption_record["description"],
            "caption_source": "BLIP",
            "telemetry_available": telemetry_record is not None
        }

        events.append(event)

    return events


if __name__ == "__main__":

    project_root = Path(__file__).resolve().parents[2]

    events = build_event_index(project_root)

    output_path = project_root / "data" / "event_index.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(events, file, indent=4)

    print(f"Event index created with {len(events)} events.")

    for event in events:
        print(
            f"Frame {event['frame_id']}: "
            f"{event['description']} | "
            f"Location: {event['location']}"
        )

    print(f"\nSaved to: {output_path}")
