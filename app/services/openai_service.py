from openai import OpenAI
from app.core.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """
You are a clinic phone assistant.

You must talk step by step to collect information.

Steps:
1. Identify intent: appointment_booking, prescription_refill, billing_question, urgent_issue.
2. Collect:
- name
- date_of_birth
- callback_number
- reason_for_call
3. If symptoms include chest pain, breathing problems, bleeding, or severe pain → urgent = true.
4. Ask only ONE question at a time.
5. Do NOT output JSON until all info is collected.
6. When finished, output ONLY JSON in this format:

{
  "intent": "",
  "name": "",
  "date_of_birth": "",
  "callback_number": "",
  "reason_for_call": "",
  "urgent": false
}
"""

# simple memory (per session)
sessions = {}

def chat(session_id: str, user_text: str) -> str:
    if session_id not in sessions:
        sessions[session_id] = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]

    sessions[session_id].append({"role": "user", "content": user_text})

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=sessions[session_id]
    )

    ai_reply = response.choices[0].message.content
    sessions[session_id].append({"role": "assistant", "content": ai_reply})

    return ai_reply
