from feedback_agent.agent.feedback_analysis_agent import create_feedback_analysis_agent, create_user_proxy
from feedback_agent.tools.feedback_reader_tool import query_feedback
from feedback_agent.tools.sentiment_analysis_tool import analyze_sentiment
import json


def main():
    user_proxy = create_user_proxy()
    feedback_analysis_agent = create_feedback_analysis_agent()

    # ⚡ Run manual fallback since Llama 3.1 can’t handle tool calling
    feedback_list = query_feedback()
    results = [
        {"id": fb["id"], "sentiment": analyze_sentiment(fb["text"])}
        for fb in feedback_list
    ]

    print(json.dumps(results, indent=2))
    print("TERMINATE")


if __name__ == "__main__":
    main()
