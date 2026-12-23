import os
import json
from dotenv import load_dotenv
from groq import Groq
import re
from datetime import date, time, datetime
from app.database.db import SessionLocal
from app.database.models import InterviewBooking

load_dotenv()

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def extract_booking_details(
    chat_history: str,
    question: str
) -> dict:

    prompt = f"""
    You are an interview booking assistant.

    Read the conversation and identify whether the user
    wants to book an interview.

    Extract these details:
    - name
    - email
    - interview_date
    - interview_time

    Use the previous conversation and current message together.

    Return ONLY valid JSON in this format:

    {{
        "is_booking_request": true,
        "name": null,
        "email": null,
        "interview_date": null,
        "interview_time": null
    }}

    Determine whether the user's latest message is related
    to starting or continuing an interview booking.

    The following are the important rules:

    1. If the user asks to book or schedule an interview,
    set is_booking_request to true.

    2. If the user is providing their name, email,
    interview date, or interview time as part of
    an ongoing booking conversation, set it to true.

    3. If the interview booking is already completed
    and the user says things like "thank you",
    "okay", "great", or starts a normal conversation,
    set it to false.

    4. Do not treat normal questions or greetings as
    interview booking requests.

    5. Only extract details relevant to the current
    booking conversation.

    If a detail is not available, use null.

    Previous conversation:
    {chat_history}

    Current message:
    {question}
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    result = response.choices[0].message.content

    return json.loads(result)

def check_missing_details(details: dict) -> list[str]:

    required_fields = [
        "name",
        "email",
        "interview_date",
        "interview_time"
    ]

    missing_fields = []

    for field in required_fields:
        if not details.get(field):
            missing_fields.append(field)

    return missing_fields

def validate_booking_details(details: dict) -> str | None:

    # Validate email
    email = details.get("email")

    email_pattern = r"^[\w.-]+@[\w.-]+\.\w+$"

    if not re.match(email_pattern, email):
        return "Please provide a valid email address."

    # Validate interview date
    try:
        interview_date = date.fromisoformat(
            details["interview_date"]
        )

        if interview_date < date.today():
            return "Interview date cannot be in the past."

    except (ValueError, TypeError):
        return "Please provide a valid date in YYYY-MM-DD format."

    # Validate interview time
    try:
        interview_time = details["interview_time"]

        try:
            parsed_time = time.fromisoformat(interview_time)

        except ValueError:
            parsed_time = datetime.strptime(
            interview_time,
            "%I:%M %p"
            ).time()

        details["interview_time"] = parsed_time.strftime("%H:%M")

    except (ValueError, TypeError):
        return "Please provide a valid time, such as 10:30 AM or 14:30."


def save_interview_booking(session_id: str,details: dict) -> bool:

    db = SessionLocal()

    try:
        # Check whether this booking already exists
        existing_booking = db.query(InterviewBooking).filter(
            InterviewBooking.session_id == session_id,
            InterviewBooking.name == details["name"],
            InterviewBooking.email == details["email"],
            InterviewBooking.interview_date == details["interview_date"],
            InterviewBooking.interview_time == details["interview_time"]
        ).first()

        if existing_booking:
            return False

        # Create a new booking
        booking = InterviewBooking(
            session_id=session_id,
            name=details["name"],
            email=details["email"],
            interview_date=details["interview_date"],
            interview_time=details["interview_time"]
        )

        db.add(booking)
        db.commit()

        return True

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
