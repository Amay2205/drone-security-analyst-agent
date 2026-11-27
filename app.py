
import json
from pathlib import Path

import streamlit as st
from PIL import Image

# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent

DATA_DIR = PROJECT_ROOT / "data"
FRAMES_DIR = DATA_DIR / "sample_frames"
VIDEO_PATH = PROJECT_ROOT / "videos" / "security_test.mp4"

EVENT_INDEX_PATH = DATA_DIR / "event_index.json"

st.set_page_config(
    page_title="Drone Security Analyst",
    page_icon="🚁",
    layout="wide"
)

# --------------------------------------------------
# LOAD PROJECT DATA
# --------------------------------------------------

@st.cache_data
def load_events():
    if not EVENT_INDEX_PATH.exists():
        return []

    with open(EVENT_INDEX_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


events = load_events()

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "agent" not in st.session_state:
    st.session_state.agent = None

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("🚁 Drone Security")
st.sidebar.caption("AI-powered security monitoring")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Video Analysis",
        "Event Search",
        "AI Security Agent",
        "Security Alerts"
    ]
)

st.sidebar.divider()

st.sidebar.metric("Indexed Events", len(events))

# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.title("🚁 Drone Security Analyst")
    st.write(
        "An AI-powered prototype for analyzing drone footage, "
        "indexing events, and assisting security monitoring."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Frames", len(events))
    col2.metric(
        "Locations Recorded",
        len({
            event.get("location")
            for event in events
            if event.get("location")
        })
    )
    col3.metric("Video Status", "Available" if VIDEO_PATH.exists() else "Missing")

    st.divider()

    st.subheader("Project Overview")

    st.write(
        """
        This application combines computer vision, simulated drone
        telemetry, event indexing, rule-based alerts, and a
        LangChain-powered AI agent.
        """
    )

    st.subheader("Processing Pipeline")

    st.markdown(
        """
        1. **Video Input:** Load drone footage.
        2. **Frame Extraction:** OpenCV extracts video frames.
        3. **Image Captioning:** BLIP generates descriptions.
        4. **Event Indexing:** Captions are combined with telemetry.
        5. **Security Analysis:** Rules evaluate available event metadata.
        6. **AI Agent:** Groq-powered agent answers questions using event context.
        """
    )

    st.info(
        "Current demonstration uses one sample video and simulated telemetry."
    )

# --------------------------------------------------
# VIDEO ANALYSIS
# --------------------------------------------------

elif page == "Video Analysis":

    st.title("🎥 Video Analysis")

    if VIDEO_PATH.exists():

        st.subheader("Sample Drone Footage")
        st.video(str(VIDEO_PATH))

    else:
        st.warning("Sample video was not found.")

    st.divider()
    st.subheader("Extracted Frames and BLIP Captions")

    if not events:
        st.warning("No indexed events found.")

    else:
        columns = st.columns(3)

        for index, event in enumerate(events):

            frame_id = event.get("frame_id", index + 1)

            frame_path = FRAMES_DIR / f"frame_{frame_id:04d}.jpg"

            with columns[index % 3]:

                if frame_path.exists():
                    st.image(
                        Image.open(frame_path),
                        caption=f"Frame {frame_id}",
                        width="stretch"
                    )

                st.write(
                    event.get("description", "No description available.")
                )

                st.caption(
                    f"Time: {event.get('timestamp', 'Unknown')}"
                )

                st.caption(
                    f"Location: {event.get('location') or 'Unavailable'}"
                )

# --------------------------------------------------
# EVENT SEARCH
# --------------------------------------------------

elif page == "Event Search":

    st.title("🔎 Event Search")
    st.write("Search indexed video events.")

    search_type = st.selectbox(
        "Search by",
        ["Description", "Location"]
    )

    search_value = st.text_input(
        "Enter your search term",
        placeholder="Example: motorcycle or Main Gate"
    )

    if st.button("Search Events"):

        if not search_value.strip():
            st.warning("Please enter a search term.")

        else:

            if search_type == "Description":
                results = [
                    event for event in events
                    if search_value.lower() in
                    event.get("description", "").lower()
                ]

            else:
                results = [
                    event for event in events
                    if search_value.lower() in
                    (event.get("location") or "").lower()
                ]

            st.subheader(f"Search Results: {len(results)}")

            if results:
                st.dataframe(
                    results,
                    width="stretch"
                )
            else:
                st.info("No matching events found.")

# --------------------------------------------------
# AI SECURITY AGENT
# --------------------------------------------------

elif page == "AI Security Agent":

    st.title("🤖 AI Security Analyst Agent")

    st.write(
        "Ask questions about the indexed drone footage."
    )

    st.info(
        "The agent uses the existing event index. "
        "Its answers depend on the available observations."
    )

    question = st.text_area(
        "Ask your question",
        placeholder="Example: What happened near the Main Gate?"
    )

    if st.button("Ask AI Agent", type="primary"):

        if not question.strip():
            st.warning("Please enter a question.")

        else:

            try:
                if st.session_state.agent is None:
                    from src.agent.security_agent import DroneSecurityAgent

                    st.session_state.agent = DroneSecurityAgent()

                with st.spinner("Analyzing event context..."):
                    answer = st.session_state.agent.ask(question)

                st.subheader("Agent Response")
                st.write(answer)

            except Exception as error:
                st.error(
                    "Could not run the AI agent. "
                    "Check your Groq API key and project dependencies."
                )
                st.exception(error)

    st.divider()

    if st.button("Generate Video Summary"):

        try:
            if st.session_state.agent is None:
                from src.agent.security_agent import DroneSecurityAgent

                st.session_state.agent = DroneSecurityAgent()

            with st.spinner("Generating summary..."):
                summary = st.session_state.agent.summarize_video()

            st.subheader("Video Summary")
            st.write(summary)

        except Exception:
            st.error(
                "Summary generation failed. Check the API configuration."
            )

# --------------------------------------------------
# SECURITY ALERTS
# --------------------------------------------------

elif page == "Security Alerts":

    st.title("🚨 Security Alerts")

    st.write(
        "Alerts generated by the project's rule-based alert engine."
    )

    try:
        from src.alerts.alert_engine import check_loitering_alert

        alerts = check_loitering_alert(events)

        if alerts:

            for alert in alerts:

                with st.container(border=True):
                    st.subheader(
                        f"🚨 {alert.get('alert_type', 'Security Alert')}"
                    )

                    st.write(
                        f"**Severity:** {alert.get('severity', 'Unknown')}"
                    )
                    st.write(
                        f"**Location:** {alert.get('location', 'Unknown')}"
                    )
                    st.write(
                        f"**Message:** {alert.get('message', '')}"
                    )

        else:
            st.success("No qualifying security alerts were generated.")

            st.caption(
                "This does not prove the footage is threat-free. "
                "The current sample captions do not contain the explicit "
                "person and standing metadata required by the loitering rule."
            )

    except Exception as error:
        st.error("Could not load the alert engine.")
        st.exception(error)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Drone Security Analyst | AI Engineering Portfolio Project"
)
