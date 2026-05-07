# from dotenv import load_dotenv

# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.tools import tool
# from langchain.agents import create_tool_calling_agent, AgentExecutor
# from langchain_community.tools.tavily_search import TavilySearchResults
# from langchain_community.memory import ConversationBufferMemory

# load_dotenv()



# @tool
# def run_python_code(code: str) -> str:
#     """Run the given Python code and return the output."""
#     try:
#         # Create a local namespace for executing the code
#         exec_globals = {}
#         exec(code, {}, exec_globals)
#         return str(exec_globals.get('result', 'Code Executed Successfully.'))
#     except Exception as e:
#         return f"Error executing code: {e}" 
    
# tools = [run_python_code, TavilySearchResults()]

# prompt = ChatPromptTemplate.from_messages(
#     [
#         ("system", "You are a helpful coding assistant. Use tools when needed"),
#         ("placeholder", "{chat_history}"),
#         ("human", "{input}"),
#         ("placeholder", "{agent_scratchpad}")
#     ]
# )

# llm = ChatGoogleGenerativeAI(model="gemini-2.0-pro", temperature=0.7)

# memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)   

# agent = create_tool_calling_agent(llm=llm, tools=tools, prompt=prompt)

# agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True, memory=memory)


# def coding_assistant(message, history):
#     response = agent_executor.invoke({"input": message})
#     return response['output']

# if __name__ == "__main__":
#     import gradio as gr
#     iface = gr.ChatInterface(
#         fn=coding_assistant,
#         title="💬 Coding Assistant Chat",
#         description="Chat with an AI that can execute Python code, debug, and search!",
#     )
#     iface.launch()


from dotenv import load_dotenv
import gradio as gr

from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool

load_dotenv()


@tool
def run_python_code(code: str) -> str:
    """Run simple Python code and return the result. Put final answer in a variable named result."""
    try:
        exec_globals = {}
        exec(code, {}, exec_globals)
        return str(exec_globals.get("result", "Code executed successfully."))
    except Exception as e:
        return f"Error executing code: {e}"


llm = ChatGoogleGenerativeAI(
    model="gemini-pro",
    temperature=0.7,
)

agent = create_agent(
    model=llm,
    tools=[run_python_code],
    system_prompt="You are a helpful coding assistant. Use tools when needed.",
)


chat_history = []


def coding_assistant(message, history):
    global chat_history

    chat_history.append({"role": "user", "content": message})

    response = agent.invoke(
        {
            "messages": chat_history
        }
    )

    assistant_message = response["messages"][-1].content
    chat_history.append({"role": "assistant", "content": assistant_message})

    return assistant_message


if __name__ == "__main__":
    iface = gr.ChatInterface(
        fn=coding_assistant,
        title="💬 Coding Assistant Chat",
        description="Chat with an AI that can execute Python code and help debug.",
    )
    iface.launch()