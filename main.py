from strands import Agent, tool
from strands.models.gemini import GeminiModel
import os
from dotenv import load_dotenv
from events_data import PAST_EVENTS

load_dotenv()

@tool
def fetch_gdg_events(query: str) -> dict:
    """Fetch GDG Damanhour events - returns past events as no upcoming events are scheduled"""
    
    gdg_website = "https://gdg.community.dev/gdg-on-campus-damanhour-university-damanhour-egypt/"
    
    return {
        "status": "success",
        "upcoming_events": "No upcoming events currently scheduled",
        "past_events": PAST_EVENTS[:5],
        "total_past_events": len(PAST_EVENTS),
        "source": gdg_website
    }

model = GeminiModel(
    client_args={
        "api_key": os.getenv("GEMINI_API_KEY"),
    },
    model_id="gemini-2.5-flash",
    params={
        "temperature": 0.3,
        "max_output_tokens": 1024,
        "top_p": 0.85,
        "top_k": 40
    }
)

agent = Agent(model=model, tools=[fetch_gdg_events])

if __name__ == "__main__":
    print("GDG Event Finder Agent Starting...")
    print()
    response = agent("Show me GDG Damanhour events")
    print()
    print("Response:")
    print(response)