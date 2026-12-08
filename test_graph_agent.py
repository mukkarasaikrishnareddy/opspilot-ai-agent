from langchain_core.messages import HumanMessage
from app.graph_agent import graph

question = "What is Kubernetes? Explain in three simple points."
result = graph.invoke({
    "messages": [
        HumanMessage(content=question)
        ]
})

print("\n---- OpsPilot LangGraph Response ----")
print(result["messages"][-1].content)