import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

model = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_answer(
    question: str,
    context: str,
    chat_history: str = ""
) -> str:

    prompt = f"""
    You are a helpful and friendly AI assistant.

    Your job is to support both normal conversations
    and questions about uploaded documents.

    Follow these rules:

    1. For general questions and normal conversations,
       answer naturally using your general knowledge.

    2. For questions related to uploaded documents,
       use the provided context to answer.

    3. If the user asks something about the uploaded
       documents and the answer is not available in
       the context, clearly say that you could not
       find the answer in the uploaded documents.

    4. Do not invent information from the documents.

    5. Use previous conversation history when it helps
       understand the user's question.

    Previous Conversation:
    {chat_history}

    Retrieved Document Context:
    {context if context.strip() else "No document context available."}

    User Question:
    {question}

    Answer:
    """

    response = model.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content or ""
