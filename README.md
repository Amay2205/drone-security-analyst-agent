
# 🚁 Drone Security Analyst Agent

🚀 **Live Demo:** https://amay2205-drone-security-analyst-agent-app-wfodtc.streamlit.app/

💻 **GitHub Repository:** https://github.com/Amay2205/drone-security-analyst-agent


An AI-powered drone security monitoring prototype that analyzes video footage and simulated telemetry data to generate frame descriptions, searchable security events, alerts, and natural-language summaries.

## 📌 Project Overview

The Drone Security Analyst Agent processes drone video footage using OpenCV and the BLIP vision-language model.

It extracts video frames, generates image captions, combines them with simulated drone telemetry, and stores the resulting observations in a searchable JSON event index.

A LangChain-based AI agent powered by Groq allows users to ask questions about the recorded observations, check security alerts, and generate a one-sentence video summary.

## ✨ Key Features

- **Video Processing:** Extracts frames from video using OpenCV at two-second intervals.
- **Image Captioning:** Uses Salesforce BLIP to generate natural-language descriptions of extracted frames.
- **Telemetry Integration:** Combines frame descriptions with simulated timestamps, locations, altitude, and battery information.
- **Event Indexing:** Stores frame-level observations in a JSON event index.
- **Event Search:** Supports searches by location, description, and time range.
- **Security Alerts:** Implements a rule-based loitering alert engine using explicit standing metadata.
- **AI Question Answering:** Uses LangChain and Groq to answer questions about indexed observations.
- **Conversation Memory:** Maintains temporary conversation history for follow-up questions.
- **Video Summarization:** Generates a one-sentence summary using indexed frame observations.

## 🏗️ System Architecture

The system follows this processing pipeline:

1. Drone video and simulated telemetry are provided as inputs.
2. OpenCV extracts video frames at regular intervals.
3. BLIP generates captions for the extracted frames.
4. Frame captions are combined with telemetry information.
5. Processed observations are stored in a JSON event index.
6. The event search component retrieves relevant observations.
7. The alert engine evaluates predefined security rules.
8. The LangChain agent uses Groq to answer questions and summarize observations.

For the detailed architecture diagram, see [SYSTEM_ARCHITECTURE.md](SYSTEM_ARCHITECTURE.md).

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Video processing and frame extraction |
| PyTorch | Deep learning framework |
| Hugging Face Transformers | BLIP model integration |
| BLIP | Image caption generation |
| LangChain | AI agent and conversation management |
| Groq | LLM inference |
| openai/gpt-oss-20b | Language model |
| JSON | Event and telemetry storage |
| unittest | Automated testing |

## 📂 Project Structure

```text
drone-security-agent/
│
├── data/
│   ├── sample_frames/
│   ├── sample_frames.json
│   ├── sample_telemetry.json
│   ├── blip_captions.json
│   └── event_index.json
│
├── docs/
├── reports/
│
├── src/
│   ├── agent/
│   │   └── security_agent.py
│   │
│   ├── alerts/
│   │   └── alert_engine.py
│   │
│   ├── database/
│   │   ├── event_processor.py
│   │   └── event_search.py
│   │
│   ├── telemetry/
│   │   └── telemetry_processor.py
│   │
│   └── vision/
│       ├── blip_analyzer.py
│       ├── frame_processor.py
│       ├── video_processor.py
│       └── test_video.py
│
├── tests/
│   ├── test_alert_engine.py
│   └── test_event_search.py
│
├── videos/
│   └── security_test.mp4
│
├── SYSTEM_ARCHITECTURE.md
├── main.py
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd drone-security-agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install opencv-python torch torchvision transformers pillow langchain langchain-groq python-dotenv
```

### 5. Configure the Groq API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload your `.env` file or expose your API key publicly.

## ▶️ Running the Project

### Step 1: Extract video frames

```bash
python -m src.vision.test_video
```

### Step 2: Generate BLIP captions

```bash
python -m src.vision.blip_analyzer
```

### Step 3: Process indexed events

```bash
python -m src.database.event_processor
```

### Step 4: Run the AI agent

```bash
python -m src.agent.security_agent
```

The agent demonstrates:
- Security-related question answering.
- Motorcycle observation retrieval.
- Security alert checking.
- One-sentence video summarization.

## 🧪 Testing

Run the event search tests:

```bash
python tests/test_event_search.py
```

Run the loitering alert scenario:

```bash
python tests/test_alert_engine.py
```

Run all discovered tests:

```bash
python -m unittest discover -s tests -v
```

The current test suite verifies event searches and executes a simulated loitering alert scenario.

## ⚠️ Limitations

- Uses sample video footage rather than a live drone stream.
- Drone telemetry is simulated.
- BLIP captions are visual descriptions, not verified object detections.
- Loitering detection requires explicit standing metadata.
- Two observations separated by one minute do not prove continuous presence.
- Conversation memory is temporary and resets when the agent restarts.
- No persistent person or vehicle identity tracking is implemented.

## 🚀 Future Improvements

- Integrate real-time drone video feeds.
- Connect actual drone telemetry.
- Implement dedicated object detection and tracking.
- Improve contextual retrieval and agent reasoning.
- Add persistent database storage.
- Implement real-time security notifications.
- Develop a web-based monitoring dashboard.

## 👨‍💻 Author

Developed as an AI engineering project to explore computer vision, vision-language models, telemetry processing, event indexing, and AI agent development.
