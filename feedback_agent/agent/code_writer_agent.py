from autogen import ConversableAgent

code_writer_system_message = """
You have been given coding capability to solve tasks using Python code.
When using code, you must indicate the script type in the code block.
Do not suggest incomplete code.
If you want the user to save the code in a file before executing it, put '# filename: <filename>' inside the code block as the first line.
Do not ask users to copy and paste results — use print statements for output.
"""


def create_code_writer_agent() -> ConversableAgent:
    return ConversableAgent(
        name="Code_Writer_Agent",
        system_message=code_writer_system_message,
        llm_config={
            "model": "llama3.1:8b",
            "base_url": "http://localhost:11434/v1",
            "api_key": "ollama",
        },
        code_execution_config=False,
        max_consecutive_auto_reply=2,
        human_input_mode="NEVER",
    )
