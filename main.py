import requests

API_KEY = "YOUR_NEW_GEMINI_KEY"

URL = f"https://generativelanguage.googleapis.com/v1/models/gemini-1.5-flash:generateContent?key={API_KEY}"

def generate_user_stories(transcript):
    prompt = f"""
    You are a Business Analyst.

    Convert the following meeting transcript into:

    1. Epic (1 line)
    2. User Stories (in 'As a... I want... so that...' format)
    3. Acceptance Criteria (bullet points)

    Keep it clear, structured, and JIRA-ready.

    Transcript:
    {transcript}
    """

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    headers = {
        "Content-Type": "application/json"
    }

    response = requests.post(URL, json=payload, headers=headers)

    print(response.text)  # 👈 ADD THIS (important for debugging)

    response.raise_for_status()

    data = response.json()
    return data["candidates"][0]["content"]["parts"][0]["text"]


if __name__ == "__main__":
    transcript = """
    We need a login system where users can sign in using email and password.
    The system should validate credentials and show an error if login fails.
    """

    print(generate_user_stories(transcript))