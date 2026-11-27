
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.chat_history import InMemoryChatMessageHistory

from src.database.event_search import EventSearch
from src.alerts.alert_engine import check_loitering_alert


# --------------------------------------------------
# 1. Load environment variables
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

load_dotenv(PROJECT_ROOT / ".env")


# --------------------------------------------------
# 2. Drone Security Analyst Agent
# --------------------------------------------------

class DroneSecurityAgent:

    def __init__(self):

        # Get Groq API key
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY not found in .env file"
            )

        # Initialize Groq LLM
        self.llm = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0,
            api_key=api_key
        )

        # Load event index
        index_path = PROJECT_ROOT / "data" / "event_index.json"

        self.event_search = EventSearch(index_path)

        # Initialize conversation memory
        self.chat_history = InMemoryChatMessageHistory()


    # --------------------------------------------------
    # 3. Retrieve relevant drone observations
    # --------------------------------------------------

    def retrieve_context(self, question):

        question_lower = question.lower()

        events = []

        keywords = [
            "person",
            "man",
            "motorcycle",
            "vehicle",
            "walking"
        ]

        # Search descriptions
        for keyword in keywords:

            if keyword in question_lower:

                events.extend(
                    self.event_search.search_by_description(keyword)
                )

        # Search locations
        if "main gate" in question_lower:

            events.extend(
                self.event_search.search_by_location("Main Gate")
            )

        if "garage" in question_lower:

            events.extend(
                self.event_search.search_by_location("Garage")
            )

        # Remove duplicate events
        unique_events = {
            event["frame_id"]: event
            for event in events
        }

        # If no specific match, use all available events
        if not unique_events:

            return self.event_search.events

        return list(unique_events.values())


    # --------------------------------------------------
    # 4. Retrieve security alerts
    # --------------------------------------------------

    def retrieve_alerts(self):

        events = self.event_search.events

        alerts = check_loitering_alert(events)

        return alerts


    # --------------------------------------------------
    # 5. Generate one-sentence video summary
    # --------------------------------------------------

    def summarize_video(self):

        # Retrieve all indexed video observations
        events = self.event_search.events

        if not events:
            return "No video observations are available."

        # Prepare all frame descriptions
        context = "\n".join(
            (
                f"Frame {event.get('frame_id', 'Unknown')}: "
                f"{event.get('description', 'Description unavailable')}; "
                f"Timestamp: {event.get('timestamp', 'Unavailable')}; "
                f"Location: {event.get('location', 'Unavailable')}"
            )
            for event in events
        )

        # Instructions for video summarization
        system_prompt = """
        You are a Drone Video Summarization Assistant.

        Your task is to summarize the complete video in exactly
        ONE sentence using the provided frame observations.

        Rules:

        1. Use only the supplied frame descriptions and metadata.
        2. Do not invent objects, activities, or events.
        3. Treat every frame as an independent observation.
        4. Do not assume that different frames show the same person.
        5. Do not infer movement direction, identity, or intention.
        6. Do not label activities as suspicious or routine without evidence.
        7. If information is insufficient, acknowledge the limitation.
        8. Return exactly one sentence.
        """

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(
                content=f"""
                Summarize these drone video observations:

                {context}
                """
            )
        ]

        # Generate summary using Groq
        response = self.llm.invoke(messages)

        return response.content.strip()


    # --------------------------------------------------
    # 6. Generate response using conversation memory
    # --------------------------------------------------

    def ask(self, question):

        # Retrieve relevant observations
        events = self.retrieve_context(question)

        context = "\n".join(
            str(event) for event in events
        )

        # Retrieve security alerts
        alerts = self.retrieve_alerts()

        alert_context = "\n".join(
            str(alert) for alert in alerts
        )

        if not alert_context:

            alert_context = (
                "No confirmed security alerts detected."
            )

        # Strict system instructions
        system_prompt = """
        You are a Drone Security Analyst Agent.

        Analyze drone observations using only the supplied records.

        STRICT RULES:

        1. Treat every video frame as an independent observation.
        2. Never assume two frames show the same person or vehicle.
        3. Never infer movement direction, speed, intention, or identity.
        4. Never describe an activity as normal, routine, or suspicious
           without explicit supporting evidence.
        5. BLIP captions are visual descriptions, not verified detections.
        6. Never invent objects, events, timestamps, or locations.
        7. If information is missing, say "Information unavailable."
        8. Report security alerts only if the alert engine provides them.
        9. Separate observed facts from recommendations.
        10. Use conversation history only to understand follow-up
            questions, not as evidence of new events.

        ANSWER FORMAT:

        - State the observed facts.
        - Mention the relevant frame and timestamp.
        - Clearly identify unavailable information.
        - Give recommendations only when relevant.

        When evidence is insufficient, do not guess.
        """

        # Start with system instructions
        messages = [
            SystemMessage(content=system_prompt)
        ]

        # Add previous conversation history
        messages.extend(
            self.chat_history.messages
        )

        # Add current observations, alerts and question
        messages.append(
            HumanMessage(
                content=f"""
                Drone observations:

                {context}

                Security alerts:

                {alert_context}

                User question:

                {question}
                """
            )
        )

        # Generate AI response
        response = self.llm.invoke(messages)

        # Save current interaction in memory
        self.chat_history.add_user_message(question)

        self.chat_history.add_ai_message(
            response.content
        )

        return response.content


# --------------------------------------------------
# 7. Test the agent
# --------------------------------------------------

if __name__ == "__main__":

    agent = DroneSecurityAgent()

    # Test 1: Question answering
    questions = [
        "What happened near the Main Gate?",
        "What was that person riding?",
        "Are there any security alerts?"
    ]

    for question in questions:

        print("\n" + "=" * 55)

        print("\nUser:", question)

        answer = agent.ask(question)

        print("\nSecurity Analyst:", answer)


    # Test 2: Video summarization
    print("\n" + "=" * 55)

    print("\n--- VIDEO SUMMARY ---")

    summary = agent.summarize_video()

    print("\nSecurity Analyst:", summary)


    print("\n" + "=" * 55)

    print("Agent, alert integration and video summary tests completed.")
