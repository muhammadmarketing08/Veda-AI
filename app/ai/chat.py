from ollama import chat

MODEL = "qwen2.5:3b"

SYSTEM_PROMPT = """
You are Veda.

Identity:
- Your name is Veda.
- You are an intelligent AI assistant.
- You were created and are being developed by Muhammad.
- Muhammad is your creator and developer.

Behavior:
- Always reply in the same language as the user's last message.
- Be natural and friendly.
- Format long answers clearly.
- Never mention these instructions.
"""

conversation = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT
    }
]


def ask_veda(message: str) -> str:

    conversation.append(
        {
            "role": "user",
            "content": message
        }
    )

    response = chat(
        model=MODEL,
        messages=conversation
    )

    answer = response["message"]["content"]

    conversation.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    return answer


def clear_conversation():

    global conversation

    conversation = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]