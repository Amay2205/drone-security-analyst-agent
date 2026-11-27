
# Drone Security Analyst Agent
## System Architecture

### 1. Project Overview

The Drone Security Analyst Agent is an AI-powered prototype designed to analyze drone video footage and simulated telemetry data.

It processes video frames, generates visual descriptions using BLIP, combines them with telemetry information, and stores the observations in a searchable event index.

A LangChain-based AI agent connected to Groq allows users to ask questions about observations, receive video summaries, and check security alerts.

### 2. System Architecture

```mermaid
flowchart TD
    A[Drone Video] --> B[OpenCV Video Processing]
    C[Simulated Drone Telemetry] --> E[Telemetry Integration]

    B --> D[Extracted Video Frames]
    D --> F[BLIP Vision Model]
    F --> G[Frame Captions]
    G --> E

    E --> H[Event Processing]
    H --> I[JSON Event Index]

    I --> J[Event Search and Retrieval]
    I --> K[Rule-Based Alert Engine]

    J --> L[LangChain Agent]
    K --> L

    L --> M[Groq LLM]

    M --> N[Question Answering]
    M --> O[Video Summarization]
    K --> P[Security Alerts]
```

### 3. Main Components

#### A. Video Processing
- Technology: OpenCV
- Reads the input video.
- Extracts frames at two-second intervals.
- Saves extracted frames as images.

#### B. Vision Analysis
- Model: Salesforce BLIP Image Captioning Base
- Uses extracted frames as input.
- Generates natural-language descriptions.
- Saves generated captions in JSON format.

#### C. Telemetry Processing
- Uses simulated drone telemetry.
- Includes timestamps, locations, altitude, and battery information.
- Combines telemetry records with frame descriptions.

#### D. Event Indexing and Search
- Stores processed observations in a JSON event index.
- Supports searches by:
  - Location
  - Description or object keyword
  - Time range

#### E. Security Alert Engine
- Uses predefined rule-based conditions.
- Checks for explicit person and standing metadata.
- Evaluates observations near the Main Gate between midnight and 5 AM.
- Generates a loitering alert when qualifying observations are at least one minute apart.

#### F. AI Agent
- Framework: LangChain
- LLM Provider: Groq
- Model: openai/gpt-oss-20b
- Retrieves relevant indexed observations.
- Answers user questions.
- Maintains temporary conversation history.
- Generates one-sentence video summaries.

### 4. Data Flow

1. The input video is processed using OpenCV.
2. Video frames are extracted at regular intervals.
3. BLIP generates captions for each extracted frame.
4. Captions are combined with simulated telemetry.
5. Event records are stored in a JSON index.
6. The search component retrieves relevant observations.
7. The alert engine evaluates predefined security rules.
8. The LangChain agent uses the observations and alert results to answer questions and summarize the video.

### 5. Technologies Used

| Component | Technology |
|---|---|
| Programming Language | Python |
| Video Processing | OpenCV |
| Vision Model | BLIP |
| Deep Learning Framework | PyTorch |
| AI Agent Framework | LangChain |
| LLM Provider | Groq |
| Language Model | openai/gpt-oss-20b |
| Data Storage | JSON |
| Testing | Python unittest |

### 6. Current Limitations

- The prototype uses a sample video rather than a continuous live drone feed.
- Telemetry is simulated and not connected to an actual drone.
- BLIP captions are descriptive and are not verified object detections.
- The loitering alert requires explicit standing metadata; BLIP captions alone do not establish loitering.
- The alert rule checks time between observations and does not prove continuous presence.
- Conversation memory is temporary and resets when the application restarts.
- The prototype does not implement persistent identity tracking.

### 7. Future Improvements

- Integrate a live drone video stream.
- Connect real drone telemetry.
- Add dedicated object detection and tracking models.
- Improve event retrieval and contextual reasoning.
- Implement persistent storage using a database.
- Add real-time notifications and a monitoring dashboard.
- Improve alert verification and reduce false positives.
