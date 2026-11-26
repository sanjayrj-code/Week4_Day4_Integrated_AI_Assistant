
import os
import json
import requests

from dotenv import load_dotenv

from app.tools.crm import get_customer_details
from app.tools.task4 import get_order_status, get_customer_orders

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openrouter/free")

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


# Available tools for the AI assistant
AI_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_customer_details",
            "description": "Get customer details from the CRM using a customer ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "customer_id": {"type": "integer"}
                },
                "required": ["customer_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_order_status",
            "description": "Get the status and details of a specific order using its order ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "integer"}
                },
                "required": ["order_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_customer_orders",
            "description": "Get all orders belonging to a specific customer using their customer ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "customer_id": {"type": "integer"}
                },
                "required": ["customer_id"]
            }
        }
    }
]


def call_openrouter(messages, tools=None):

    if not OPENROUTER_API_KEY:
        raise ValueError("OPENROUTER_API_KEY is missing from .env")

    payload = {
        "model": OPENROUTER_MODEL,
        "messages": messages,
        "temperature": 0.2
    }

    if tools:
        payload["tools"] = tools
        payload["tool_choice"] = "auto"

    response = requests.post(
        OPENROUTER_URL,
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json"
        },
        json=payload,
        timeout=60
    )

    response.raise_for_status()

    return response.json()["choices"][0]["message"]



def execute_tool(tool_name, arguments, customer_id=None):

    if tool_name == "get_customer_details":
        return get_customer_details(
            arguments["customer_id"]
        )

    elif tool_name == "get_order_status":
        if customer_id is None:
            return {"error": "Please provide an authenticated customer ID."}

        order = get_order_status(arguments["order_id"])

        if "error" in order:
            return order

        if order["customer_id"] != customer_id:
            return {"error": "Access denied. You cannot view another customer's order."}

        return order

    elif tool_name == "get_customer_orders":
        if customer_id is None:
            return {"error": "Please provide an authenticated customer ID."}

        requested_customer_id = arguments["customer_id"]

        if requested_customer_id != customer_id:
            return {"error": "Access denied. You cannot view another customer's orders."}

        return get_customer_orders(customer_id)

    return {"error": "Unknown tool requested"}


def generate_answer(message, context, history=None, customer_id=None):

    messages = [
        {
            "role": "system",
            "content": (
                "You are an integrated AI assistant. "
                "Answer document questions using only the supplied document context. "
                "If document information is missing, say you don't know. "
                "Use get_customer_details for CRM questions. "
                "Use get_order_status for individual order questions. "
                "Use get_customer_orders for customer order history. "
                "Never invent customer or order information. "
                "Never write or execute SQL yourself. "
                "Only use the provided tools for CRM and order data. "
                "Explain errors clearly."
            )
        }
    ]

    if history:
        for item in history[-5:]:
            messages.append({
                "role": "user",
                "content": item["user"]
            })
            messages.append({
                "role": "assistant",
                "content": item["assistant"]
            })

    messages.append({
        "role": "user",
        "content": (
            f"Document context:\n{context}\n\n"
            f"Question: {message}"
        )
    })

    # Ask the model to select a tool if needed
    assistant_message = call_openrouter(
        messages,
        tools=AI_TOOLS
    )

    tool_calls = assistant_message.get("tool_calls", [])

    if not tool_calls:
        return assistant_message["content"]

    messages.append(assistant_message)

    # Execute each requested tool
    for tool_call in tool_calls:

        tool_name = tool_call["function"]["name"]

        try:
            arguments = json.loads(
                tool_call["function"]["arguments"]
            )

            result = execute_tool(
    tool_name,
    arguments,
    customer_id=customer_id
)

        except Exception as error:
            result = {"error": str(error)}

        messages.append({
            "role": "tool",
            "tool_call_id": tool_call["id"],
            "content": json.dumps(result, default=str)
        })

    # Generate the final natural-language answer
    final_message = call_openrouter(messages)

    return final_message["content"]



def generate_email_draft(history, tone="formal"):

    if not history:
        raise ValueError("No conversation history found for this session.")

    conversation = []

    for item in history:
        conversation.append({
            "user": item["user"],
            "assistant": item["assistant"]
        })

    messages = [
        {
            "role": "system",
            "content": (
                "You are a professional email writing assistant. "
                "Create a polite email based on the supplied conversation. "
                "Use the requested tone: formal or friendly. "
                "Include a suitable subject and email body. "
                "Include recipient details only if available in the conversation. "
                "Do not invent names, email addresses, or facts. "
                "Return ONLY valid JSON with two fields: "
                "subject and body. Never send the email."
            )
        },
        {
            "role": "user",
            "content": (
                f"Tone: {tone}\n\n"
                f"Conversation:\n{json.dumps(conversation)}"
            )
        }
    ]

    response = call_openrouter(messages)

    content = response.get("content", "")

    try:
        draft = json.loads(content)
    except json.JSONDecodeError:
        raise ValueError("AI did not return valid JSON for the email draft.")

    if not isinstance(draft, dict):
        raise ValueError("Invalid email draft format.")

    if not isinstance(draft.get("subject"), str) or not isinstance(draft.get("body"), str):
        raise ValueError("Email draft must contain a subject and body.")

    return {
        "subject": draft["subject"],
        "body": draft["body"]
    }
