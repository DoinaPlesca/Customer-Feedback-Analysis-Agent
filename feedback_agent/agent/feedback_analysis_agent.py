from autogen import ConversableAgent
from feedback_agent.tools.feedback_reader_tool import query_feedback
from feedback_agent.tools.sentiment_analysis_tool import analyze_sentiment
from feedback_agent.config import LLM_CONFIG

def create_feedback_analysis_agent() -> ConversableAgent:
    # define the agent
    agent = ConversableAgent(
        name="Feedback_Analysis_Agent",
        system_message="You are a helpful AI assistant. "
                      "You can perform sentiment analysis on customer feedback. "
                      "You can read customer feedback using the feedback_reader tool. It will return a list of feedback, that consists of id, text, and source. "
                      "Given a customer feedback, you can use the sentiment_analysis tool to analyze the sentiment. "
                      # "You can also categorize the feedback into themes using the categorization tool. "
                      # "You can also extract keywords from the feedback using the keyword_extraction tool. "
                      "Don't include any other text in your response. "
                      "Return 'TERMINATE' when the task is done.",
        llm_config=LLM_CONFIG,
        max_consecutive_auto_reply=2
    )

    # add the tools to the agent
    agent.register_for_llm(name="feedback_reader", description="Read customer feedback")(query_feedback)
    agent.register_for_llm(name="sentiment_analysis_tool", description="Analyze sentiment")(analyze_sentiment)

    # agent.register_for_llm(name="categorization", description="Categorize feedback into themes")(categorize_feedback)
    # agent.register_for_llm(name="keyword_extraction", description="Extract keywords from a customer feedback")(extract_keywords)

    return agent

def create_user_proxy():
    user_proxy = ConversableAgent(
        name="User",
        llm_config=False,
        is_termination_msg=lambda msg: msg.get("content") is not None and "TERMINATE" in msg["content"],
        human_input_mode="NEVER",
    )
    user_proxy.register_for_execution(name="feedback_reader")(query_feedback)
    user_proxy.register_for_execution(name="sentiment_analysis_tool")(analyze_sentiment)

    # user_proxy.register_for_execution(name="categorization")(categorize_feedback)
    # user_proxy.register_for_execution(name="keyword_extraction")(extract_keywords)
    return user_proxy

