from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.embedding_services import generate_embeddings
from app.services.vector_services import search_vectors
from app.services.rag_services import generate_answer
from app.services.redis_services import get_chat_history, save_chat_history
from app.services.booking_services import extract_booking_details,check_missing_details,validate_booking_details,save_interview_booking


router = APIRouter()


# Request model
class ChatRequest(BaseModel):
    session_id: str
    question: str


@router.post("/chat")
async def chat(request: ChatRequest):

    if not request.session_id.strip():
        raise HTTPException(
            status_code=400,
            detail="Session ID cannot be empty"
        )

    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:
        # Get previous conversation from Redis
        chat_history = await get_chat_history(request.session_id)

        # Extract interview booking details
        details = extract_booking_details(
            chat_history=chat_history,
            question=request.question
        )

        # Check whether this is an interview booking request
        if details.get("is_booking_request"):

            missing_fields = check_missing_details(details)

            if missing_fields:
                field = missing_fields[0].replace("_", " ")

                answer = f"Please provide your {field} to continue the interview booking."

            else:
                error = validate_booking_details(details)

                if error:
                    answer = error

                else:
                    booking_saved = save_interview_booking(
                        session_id=request.session_id,
                        details=details
                    )
                    
                    if booking_saved:
                        answer = (
                                    "Your interview has been booked successfully! "
                                    f"Name: {details['name']}, "
                                    f"Date: {details['interview_date']}, "
                                    f"Time: {details['interview_time']}."
                                )
                    else:
                        answer = "This interview booking already exists."

                    answer = (
                        "Your interview has been booked successfully! "
                        f"Name: {details['name']}, "
                        f"Date: {details['interview_date']}, "
                        f"Time: {details['interview_time']}."
                    )

            # Save booking conversation in Redis
            await save_chat_history(
                session_id=request.session_id,
                user_message=request.question,
                assistant_message=answer
            )

            return {
                "session_id": request.session_id,
                "question": request.question,
                "answer": answer
            }

        # Normal RAG conversation
        question_embedding = generate_embeddings(
            [request.question]
        )[0]

        retrieved_chunks = search_vectors(
            question_embedding,
            top_k=3
        )

        context = "\n\n".join(retrieved_chunks)

        answer = generate_answer(
            question=request.question,
            context=context,
            chat_history=chat_history
        )

        # Save normal conversation in Redis
        await save_chat_history(
            session_id=request.session_id,
            user_message=request.question,
            assistant_message=answer
        )

        return {
            "session_id": request.session_id,
            "question": request.question,
            "answer": answer
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Chat failed: {str(e)}"
        )
