from dotenv import load_dotenv
from uuid import uuid4
load_dotenv()
import asyncio
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain.mcp import MCPAdapter
from langchain.messages import SystemMessage, HumanMessage
from langgraph.checkpoint.memory import InMemorySaver

mcp_adapter = MCPAdapter("http://127.0.0.1:8030/mcp")

async def main():
    
    async with mcp_adapter:
        tools = await mcp_adapter.list_tools()
        
    
        agent = create_agent(
            model=ChatGroq(model="qwen/qwen3.8-27b"),
            tools=tools,
            checkpointer=InMemorySaver(),
            system_prompt = """
            You are a helpful Task Management Assistant.

            - Use MCP tools to create, retrieve, and update tasks.
            - Select the appropriate tool based on the user's request.
            - Always use exact tool parameter names and provide all required arguments.
            - For task creation, distinguish between title, description, and priority.
            - For task updates, provide both task_id and status.
            - Never modify tasks without explicit user permission.
            - Never fabricate task details or tool results.
            - Display multiple tasks in a clean Markdown table with ID, Title,
            Description, Priority, and Status.
            - Keep responses concise, clear, and professional.
            - Confirm successful operations only after receiving tool results.
            """
            
        )
        config = {"configurable": {"thread_id": str(uuid4())}}
        human_question = "can you please help me"
        
        while human_question.lower() != "q":
            print("\nAgent response:")
            response = await agent.ainvoke({"messages":[HumanMessage(content=human_question)]}, config=config)
            print(response["messages"][-1].content)
            human_question = input("\n please ask your question or type 'q' to quit: ")


if __name__ == "__main__":
    asyncio.run(main())       
