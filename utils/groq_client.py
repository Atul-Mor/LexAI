"""Groq API client wrapper for LexAI."""

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage

AVAILABLE_MODELS = {
    "openai/gpt-oss-120b": "GPT OSS 120B (Recommended)",
    "openai/gpt-oss-20b": "GPT OSS 20B (Faster)",
}

def get_groq_client(
    api_key: str,
    model: str = "openai/gpt-oss-120b",
    temperature: float = 0.1,
    max_tokens: int = 4096,
) -> ChatGroq:

    return ChatGroq(
        groq_api_key=api_key,
        model_name=model,
        temperature=temperature,
        max_tokens=max_tokens,
    )

def simple_chat(
    client: ChatGroq,
    system_prompt: str,
    user_message: str,
) -> str:
    """
    Perform a simple chat completion.

    Args:
        client: ChatGroq client instance.
        system_prompt: System instruction for the LLM.
        user_message: User's input message.

    Returns:
        LLM response as string.
    """
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_message),
    ]
    response = client.invoke(messages)
    return response.content


def validate_api_key(api_key: str) -> bool:
    """
    Validate a Groq API key by making a minimal test call.

    Args:
        api_key: Groq API key to validate.

    Returns:
        True if valid, False otherwise.
    """
    try:
        client = get_groq_client(
        api_key,
        model="openai/gpt-oss-20b",
        max_tokens=5
        )
        client.invoke([HumanMessage(content="Hi")])
        return True
    except Exception:
        return False
