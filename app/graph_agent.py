from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from langgraph.graph import StateGraph, MessagesState, START
from langgraph.prebuilt import ToolNode, tools_condition

from app.tools import check_service_health

@tool
def health_check_tool(service_name: str) -> dict:
    """Check the health status, CPU usage, and memory usage of a registered service."""
    return check_service_health(service_name=service_name)

llm = ChatOllama(model="qwen2.5:3b", temperature=0)
tools = [health_check_tool]
llm_with_tools = llm.bind_tools(tools)

def call_model(state:MessagesState):
    response = llm_with_tools.invoke(state["messages"])

    return {
        "messages": [response]
    }

builder = StateGraph(MessagesState)

# 1. Register BOTH nodes before adding edges referencing them
builder.add_node("agent", call_model)
builder.add_node("tools", ToolNode(tools))

# 2. Define the edges after both nodes exist
builder.add_edge(START, "agent")
builder.add_conditional_edges("agent", tools_condition)
builder.add_edge("tools", "agent")

graph = builder.compile()
