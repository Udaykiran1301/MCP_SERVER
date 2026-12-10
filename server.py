from typing import Literal
from uuid import uuid4

from fastmcp import FastMCP
from database import (
    get_all_tasks,
    init_db,
    save_task,
    update_task_status_in_db
)

mcp=FastMCP("MCP SERVER ACL")

tasks=[]

@mcp.tool(name="create_task",description="This tool is created to create new tasks")
def create_task(title:str, description:str="") -> dict:
    """
    This function is created to be used as a tool in our server. it creates
    the new todo task to be done later
    """
    task_id=str(uuid4())
    status="to-do"
    
    task = {
        "task_id": task_id,
        "title": title,
        "description": description,
        "status": status,
        "priority": "medium" 
    }
    tasks.append(task)
    save_task(task)
    return task


@mcp.tool

def list_tasks() -> list[dict]:
    """
    This function return all the tasks present in our database
    """
    return get_all_tasks()

@mcp.tool
def update_task_status(task_id:str, status:Literal["todo","inprogress","done"]) -> dict:
    """
    This function will update the status of a specific task based on its ID
    """
    return update_task_status_in_db(task_id, status)


if __name__ == "__main__":
    init_db()
    mcp.run(transport="http", port=8030)
    

