from core.message_handler import handle_message


message = {
    "name": "Rahul",
    "chat_id": 987654321,
    "text": "Hello"
}


result = handle_message(message)

print(result)
