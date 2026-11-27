
from datetime import datetime


# Alert configuration
LOITERING_THRESHOLD_MINUTES = 1
MONITORING_LOCATION = "Main Gate"


def check_loitering_alert(events):
    """
    Detect prolonged standing near the Main Gate.

    Requirements:
    - Explicit person metadata.
    - Explicit standing activity.
    - Main Gate location.
    - Observation during midnight to 5 AM.
    - At least one minute between qualifying observations.

    BLIP captions alone cannot confirm loitering.
    """

    alerts = []
    qualifying_events = []

    # Step 1: Identify qualifying observations
    for event in events:

        timestamp = event.get("timestamp")
        location = event.get("location")
        objects = event.get("objects", [])
        activity = event.get("activity")

        # Required information must be available
        if not timestamp or not location:
            continue

        # Only use explicit metadata
        if (
            location == MONITORING_LOCATION
            and "person" in objects
            and activity == "standing"
        ):

            event_time = datetime.fromisoformat(timestamp)

            # Monitor between midnight and 5 AM
            if 0 <= event_time.hour < 5:
                qualifying_events.append({
                    **event,
                    "_event_time": event_time
                })

    # Step 2: Sort observations by timestamp
    qualifying_events.sort(
        key=lambda event: event["_event_time"]
    )

    # Step 3: Check duration between observations
    if len(qualifying_events) < 2:
        return alerts

    start_event = qualifying_events[0]

    for current_event in qualifying_events[1:]:

        start_time = start_event["_event_time"]
        current_time = current_event["_event_time"]

        duration_seconds = (
            current_time - start_time
        ).total_seconds()

        duration_minutes = duration_seconds / 60

        # Step 4: Generate alert when threshold is reached
        if duration_minutes >= LOITERING_THRESHOLD_MINUTES:

            alert = {
                "alert_type": "Loitering Detection",
                "severity": "High",
                "location": MONITORING_LOCATION,
                "start_timestamp": start_event["timestamp"],
                "timestamp": current_event["timestamp"],
                "duration_minutes": round(duration_minutes, 2),
                "message": (
                    "Person observed standing near the "
                    "Main Gate for at least one minute."
                )
            }

            alerts.append(alert)

            # Avoid repeatedly reporting the same observation period
            break

    return alerts
