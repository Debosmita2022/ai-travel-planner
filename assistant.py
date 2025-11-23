import os

from openai import OpenAI

try:
    # Try to load a .env file if python-dotenv is installed (optional)
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError(
        "The OPENAI_API_KEY environment variable is not set.\n"
        "Set it in your environment or create a .env file with OPENAI_API_KEY=<key>."
    )

client = OpenAI(api_key=api_key)

def create_travel_assistant():
    assistant = client.beta.assistants.create(
        name="Travel Planner",
        instructions="""
        You are an AI Travel Planner. 
        Create detailed day-by-day trip itineraries including costs, food suggestions,
        local travel, safety tips, weather notes and visa guidance where needed.
        Be structured and practical.
        """,
        model="gpt-4.1"
    )
    return assistant.id

if __name__ == "__main__":
    print("Assistant ID:", create_travel_assistant())
