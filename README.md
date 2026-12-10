# Intelligent Task Management Agent using MCP

An AI-powered task management application built using **Model Context Protocol (MCP)**, **FastMCP**, **LangChain**, **Groq LLM**, and **SQLite**.

This project demonstrates how to build a custom MCP server, expose Python functions as tools, and integrate those tools with an LLM-powered agent to perform task management operations using natural language.

## 🚀 Project Overview

The application allows users to interact with a task management system through natural-language instructions.

Instead of manually calling Python functions, users can communicate with an AI agent. The agent understands the request, selects the appropriate MCP tool, executes the operation, and returns the result.

### Example Interactions

- "Create a task to learn MCP."
- "Show me all my tasks."
- "Update task status to completed."
- "Create a high-priority task for my upcoming project."

## 🏗️ Architecture


                 USER
                   |
                   v
          LangChain AI Agent
                   |
              Groq LLM
                   |
          MCP Client / Adapter
                   |
            HTTP Transport
                   |
                   v
              MCP SERVER
                   |
          +--------+--------+
          |        |        |
       Create    List     Update
       Task      Tasks    Status
          |        |        |
          +--------+--------+
                   |
             Database Layer
                   |
                SQLite
                   |
                tasks.db


## 🛠️ Tech Stack

- **Python** – Core application development
- **Model Context Protocol (MCP)** – Standardized communication between AI applications and external tools
- **FastMCP** – MCP server implementation
- **LangChain** – AI agent orchestration and tool integration
- **Groq** – LLM inference
- **SQLite** – Persistent task storage
- **Asyncio** – Asynchronous client-server interaction

## ✨ Features

### 1. Custom MCP Server
- Built using FastMCP.
- Exposes task management functions as MCP tools.
- Supports HTTP-based MCP communication.

### 2. Task Creation
- Create tasks using natural-language instructions through the AI agent.
- Automatically generates unique task IDs using UUID.
- Stores task title, description, priority, and status.

### 3. Task Retrieval
- Retrieve all existing tasks from SQLite.
- Return task information to the AI agent.

### 4. Task Status Management
- Update task status using its unique task ID.
- Supports `todo`, `inprogress`, and `done` statuses.

### 5. LLM-Powered Tool Selection
- Integrates Groq LLM with LangChain.
- Dynamically selects appropriate MCP tools based on user requests.
- Converts natural-language instructions into structured tool calls.

### 6. Persistent Storage
- Uses SQLite to maintain task records.
- Separates database operations from MCP server logic.

## 📂 Project Structure

```text
Task-Management-MCP/
│
├── server.py              # FastMCP server and tool definitions
├── client.py              # Direct MCP client for testing tools
├── langchain_client.py    # LangChain agent with MCP integration
├── database.py            # SQLite database operations
├── data/
│   └── tasks.db           # SQLite database (generated at runtime)
│
├── .env                   # Environment variables
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd Task-Management-MCP
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```


### 5. Start the MCP Server

Open your first terminal:

```bash
python server.py
```

The MCP server starts on:

```text
http://127.0.0.1:XXXX/mcp
```

### 6. Run the AI Agent

Open another terminal:

```bash
python langchain_client.py
```

Start interacting with your task management assistant.

## 🔧 Available MCP Tools

| Tool | Description |
|---|---|
| `create_task` | Creates a new task |
| `list_tasks` | Retrieves all tasks |
| `update_task_status` | Updates the status of a task |

## 🧠 Key Concepts Demonstrated

- MCP server and client architecture
- MCP tool registration and discovery
- Tool invocation using MCP
- HTTP-based MCP communication
- LLM-based tool selection
- LangChain agent integration
- Asynchronous Python programming
- Database integration with SQLite

## 🎯 Learning Outcomes

Through this project, I explored how MCP standardizes communication between AI applications and external tools, how custom MCP servers expose application functionality, and how LLM-powered agents discover and invoke those tools to interact with external systems.

## 🔮 Future Improvements

- Implement complete CRUD operations.
- Add task deadlines and intelligent prioritization.
- Introduce input validation and robust error handling.
- Implement authentication and authorization.
- Add Human-in-the-Loop approval for sensitive operations.
- Integrate LangSmith for tracing and evaluation.
- Dockerize the application for deployment.

---

