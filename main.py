import os
from fastapi import FastAPI
from pydantic import BaseModel
from google import genai
from google.genai import types

app = FastAPI(title="DevFest Scalable AI Agent")

# Uses Cloud Run's attached Service Account automatically on Vertex AI
client = genai.Client(
    vertexai=True,
    project=os.environ.get("GOOGLE_CLOUD_PROJECT"),
    location=os.environ.get("GOOGLE_CLOUD_LOCATION", "us-central1"),
)

# Define a real Python tool the Gemini agent can invoke autonomously
def get_devfest_track_info(track_name: str) -> str:
    """Returns schedule and room details for a DevFest Bujumbura track."""
    tracks = {
        "cloud": "Cloud & AI Track: Main Auditorium, 10:00 AM – 4:00 PM EAT.",
        "mobile": "Android & Flutter Track: Room B, 11:00 AM – 3:00 PM EAT.",
        "web": "Modern Web & Firebase Track: Room C, 11:30 AM – 3:30 PM EAT.",
    }
    return tracks.get(track_name.lower(), "Track not found. Available tracks: cloud, mobile, web.")

class AgentRequest(BaseModel):
    prompt: str

@app.get("/")
def health_check():
    return {"status": "healthy", "service": "cloud-run-ai-agent"}

@app.post("/ask")
def run_agent(req: AgentRequest):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=req.prompt,
        config=types.GenerateContentConfig(
            system_instruction=(
                "You are a helpful DevFest Bujumbura AI Assistant. "
                "Use the get_devfest_track_info tool whenever someone asks about event tracks or rooms."
            ),
            tools=[get_devfest_track_info],
            temperature=0.3,
        ),
    )
    return {"reply": response.text}
