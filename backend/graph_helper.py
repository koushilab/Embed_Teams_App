import requests

GRAPH_BASE_URL = "https://graph.microsoft.com/v1.0"

def get_headers(token):
    return {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

def get_current_user(token):
    response = requests.get(
        f"{GRAPH_BASE_URL}/me",
        headers=get_headers(token)
    )
    return response.json()

def get_chats(token):
    """Retrieves all chats the user is in."""
    response = requests.get(
        f"{GRAPH_BASE_URL}/me/chats",
        headers=get_headers(token)
    )
    return response.json().get("value", [])

def get_messages(token, chat_id):
    """Retrieves messages for a specific chat."""
    response = requests.get(
        f"{GRAPH_BASE_URL}/chats/{chat_id}/messages",
        headers=get_headers(token)
    )
    return response.json().get("value", [])

def send_message(token, chat_id, message_content):
    """Sends a chat message."""
    payload = {
        "body": {
            "content": message_content
        }
    }
    response = requests.post(
        f"{GRAPH_BASE_URL}/chats/{chat_id}/messages",
        headers=get_headers(token),
        json=payload
    )
    return response.json()
