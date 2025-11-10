from autogen import ConversableAgent
from autogen.code_utils import create_virtual_env
from autogen.coding import LocalCommandLineCodeExecutor, CodeBlock



def create_code_executor_agent() -> ConversableAgent:
    venv_dir = ".venv_exec"
    venv_context = create_virtual_env(venv_dir)
    executor = LocalCommandLineCodeExecutor(virtual_env_context=venv_context)

    
    print(executor.execute_code_blocks([
        CodeBlock(language="python", code="import sys; print('Executor Python:', sys.executable)")
    ]))

    return ConversableAgent(
        name="Code_Executor_Agent",
        llm_config=False,
        code_execution_config={"executor": executor},
        human_input_mode="NEVER",
    )
