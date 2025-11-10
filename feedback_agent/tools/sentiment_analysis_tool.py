from typing import Literal, Union
from autogen import AssistantAgent
from feedback_agent.config import LLM_CONFIG

SENTIMENT_VALUES = {"positive", "negative", "neutral"}


def analyze_sentiment(text: str) -> Union[Literal["positive"], Literal["negative"], Literal["neutral"]]:
    """
    Analyze the sentiment of a given feedback string.
    Uses Llama through Ollama when possible, and falls back to keyword-based logic
    if the model returns an invalid or empty response.
    """
    agent = AssistantAgent(
        name="Sentiment_Analysis_Agent",
        system_message=(
            "You are a helpful AI assistant that performs sentiment analysis. "
            "Respond ONLY with one of the following words: positive, negative, or neutral."
        ),
        llm_config=LLM_CONFIG,
    )

    # try to get a model reply
    try:
        reply = agent.generate_reply(
            messages=[{"role": "user", "content": f"Analyze the sentiment: {text}"}]
        )
    except Exception as e:
        print(f"[warn] Model call failed: {e}")
        reply = None

    reply_value = ""
    if isinstance(reply, dict):
        reply_value = reply.get("content", "").strip().lower()
    elif isinstance(reply, str):
        reply_value = reply.strip().lower()

    # ---- fallback if the model returned nothing useful ----
    if reply_value not in SENTIMENT_VALUES:
        lowered = text.lower()
        if any(w in lowered for w in ["love", "great", "good", "excellent", "amazing", "happy"]):
            reply_value = "positive"
        elif any(w in lowered for w in ["bad", "hate", "terrible", "awful", "poor", "sad"]):
            reply_value = "negative"
        else:
            reply_value = "neutral"

    return reply_value
