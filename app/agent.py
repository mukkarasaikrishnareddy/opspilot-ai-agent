
import json
import httpx

from app.tools import check_service_health


OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
MODEL = "qwen2.5:3b"


# 1. Describe the tool to the LLM
tools = [
    {
        "type": "function",
        "function": {
            "name": "check_service_health",
            "description": (
                "Check the health status of a registered service. "
                "Use this when the user asks about service health, "
                "CPU usage, or memory usage."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "service_name": {
                        "type": "string",
                        "description": "Name of the service to check"
                    }
                },
                "required": ["service_name"]
            }
        }
    }
]


# 2. Connect the advertised tool to the real Python function
available_functions = {
    "check_service_health": check_service_health
}


def run_agent(user_prompt: str) -> str:

    messages = [
        {
            "role": "system",
            "content": (
                "You are OpsPilot, an AI operations assistant. "
                "Use the available health-check tool when relevant. "
                "Never invent service health results. "
                "If a request is unrelated to the available tools, "
                "explain your limitation."
            )
        },
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    # 3. Ask the LLM to decide whether a tool is needed
    response = httpx.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "messages": messages,
            "tools": tools,
            "stream": False
        },
        timeout=120,
        trust_env=False
    )

    response.raise_for_status()

    assistant_message = response.json()["message"]

    print("\n--- DEBUG: INITIAL LLM RESPONSE ---")
    print(json.dumps(assistant_message, indent=4))

    tool_calls = assistant_message.get("tool_calls") or []

    # 4. If no tool was requested, return the LLM response
    if not tool_calls:
        return assistant_message.get("content", "")

    # Preserve the assistant's tool-call message in the conversation
    messages.append(assistant_message)

    # 5. Execute the requested Python tool
    for tool_call in tool_calls:

        function_name = tool_call["function"]["name"]
        arguments = tool_call["function"]["arguments"]
        print("\n--- DEBUG: TOOL EXECUTION ---")
        print("Function:", function_name)
        print("Arguments:", arguments)

        if function_name not in available_functions:
            result = {"error": "Tool not available"}

        elif not isinstance(arguments, dict):
            result = {"error": "Invalid tool arguments"}

        elif not isinstance(arguments.get("service_name"), str):
            result = {"error": "Invalid service_name argument"}

        else:
            try:
                function = available_functions[function_name]
                result = function(**arguments)
                print("Tool result:", result)

            except ValueError as error:
                result = {"error": str(error)}

        # 6. Send the actual tool result back to the LLM
        messages.append({
            "role": "tool",
            "tool_name": function_name,
            "content": json.dumps(result)
        })

    # 7. Ask the LLM to explain the tool result
    final_response = httpx.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "messages": messages,
            "tools": tools,
            "stream": False
        },
        timeout=120,
        trust_env=False
    )

    final_response.raise_for_status()

    return final_response.json()["message"]["content"]
