# AI Tool Calling System with LangChain, Gemini, and Gradio

An AI-powered coding assistant built with **LangChain**, **Google Gemini**, and **Gradio** that demonstrates dynamic tool calling, Python code execution, and conversational AI workflows.

This project showcases how Large Language Models (LLMs) can use external tools to solve coding tasks, execute Python code, and interact with users through a real-time chat interface.

---

# Project Overview

This project implements an AI coding assistant capable of:

- Conversational interactions
- Dynamic tool usage
- Executing Python code
- Returning computed results
- Assisting with coding and debugging tasks
- Maintaining chat history
- Running through a web-based Gradio interface

The system uses:

- **Gemini Pro** as the LLM
- **LangChain Agents** for orchestration
- Custom Python execution tools
- Gradio for the frontend interface

The project demonstrates the growing AI engineering pattern of **LLM Tool Calling**.

---

# Technologies Used

- Python
- LangChain
- Google Gemini API
- Gradio
- Python Tool Calling
- dotenv
- AI Agents

---

# Project Structure

```text
ai-tool-calling-system/
│
├── project_1.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Key Features

## 1. AI Tool Calling

The application demonstrates how LLMs can use external tools dynamically.

A custom LangChain tool is created using:

```python
@tool
def run_python_code(code: str) -> str:
```

This allows the AI agent to:

- Execute Python code
- Compute results dynamically
- Solve programming tasks
- Return execution outputs

---

## 2. Python Code Execution

The system can execute generated Python code safely inside a controlled environment.

```python
exec(code, {}, exec_globals)
```

The AI places the final answer inside:

```python
result
```

and the application returns the computed output to the user.

Example:

```python
result = 5 + 10
```

Output:

```text
15
```

---

## 3. Gemini-Powered AI Assistant

The assistant uses Google's Gemini model:

```python
ChatGoogleGenerativeAI(
    model="gemini-pro",
    temperature=0.7
)
```

This enables:

- Natural language understanding
- Coding assistance
- Reasoning
- Tool selection
- Conversational interactions

---

## 4. LangChain Agent Architecture

The project uses LangChain agents to orchestrate:

- User messages
- Tool calls
- LLM responses
- Workflow management

```python
agent = create_agent(
    model=llm,
    tools=[run_python_code],
)
```

This demonstrates modern AI agent engineering patterns.

---

## 5. Conversational Memory

The application maintains chat history:

```python
chat_history = []
```

This allows multi-turn interactions and conversational continuity.

---

## 6. Gradio Chat Interface

The project includes a real-time web interface using Gradio.

```python
gr.ChatInterface(
    fn=coding_assistant
)
```

Features:

- Interactive AI chat
- Simple web UI
- Real-time responses
- Easy local deployment

---

# Example Use Cases

## Mathematical Computation

User:

```text
Calculate the factorial of 5 using Python
```

The AI:

1. Generates Python code
2. Executes it through the tool
3. Returns the result

---

## Debugging Assistance

User:

```text
Why does this Python loop fail?
```

The assistant can explain and suggest fixes conversationally.

---

## Code Generation

User:

```text
Write Python code to reverse a string
```

The model generates executable Python code dynamically.

---

# How the System Works

## Step 1 — User Message

The user sends a request through the Gradio interface.

---

## Step 2 — LangChain Agent Processing

The LangChain agent determines whether tool usage is needed.

---

## Step 3 — Tool Invocation

If required, the agent calls:

```python
run_python_code()
```

---

## Step 4 — Python Execution

The generated code executes dynamically.

---

## Step 5 — Final Response

The AI returns the result back to the user in conversational format.

---

# Requirements

Install dependencies using:

```bash
pip install -r requirements.txt
```

---

# Environment Variables

This project requires a Google Gemini API key.

Create a `.env` file:

```env
GOOGLE_API_KEY=your_api_key_here
```

The `.env` file should never be pushed to GitHub.

---

# How to Run

## 1. Clone the repository

```bash
git clone https://github.com/mhditani/ai-tool-calling-system.git
cd ai-tool-calling-system
```

---

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 3. Add your API key

Create a `.env` file:

```env
GOOGLE_API_KEY=your_api_key_here
```

---

## 4. Run the application

```bash
python project_1.py
```

---

## 5. Open the Gradio Interface

The terminal will provide a local URL similar to:

```text
http://127.0.0.1:7860
```

Open it in your browser to interact with the AI assistant.

---

# Learning Outcomes

Through this project, I practiced:

- Building AI agents with LangChain
- Implementing tool-calling workflows
- Integrating Google Gemini APIs
- Executing Python dynamically
- Designing conversational AI systems
- Building interactive AI web interfaces
- Managing agent memory and context
- Combining LLM reasoning with external tools

---

# Why This Project Matters

Tool calling is one of the most important capabilities in modern AI systems.

Models like:

- ChatGPT
- Claude
- Gemini
- Cursor
- Devin

all rely heavily on external tool usage to perform real-world tasks.

This project demonstrates practical understanding of:

- AI agents
- Tool orchestration
- LLM workflows
- Conversational AI engineering
- Dynamic code execution

These are highly valuable skills in modern AI engineering roles.

---

# Future Improvements

Potential future enhancements include:

- Sandboxed code execution
- Multiple tool integrations
- File handling support
- Memory persistence
- Web search tools
- RAG integration
- Docker deployment
- Authentication
- Streaming responses
- Multi-agent workflows

---

# Author

Created by Mohamamd Itani
