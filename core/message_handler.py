from core.contact_manager import contact_exists
from tasks.contact_learner import learn_from_message
from core.command_handler import handle_command


def handle_message(message):

    text = message["text"]

    chat_id = message["chat_id"]


    if text.startswith("/"):

        return handle_command(message)


    if not contact_exists(chat_id):

        learn_from_message(message)

        return "Welcome! You've been registered. Send /help to see available commands."


    return f"I hear you, {message['name']}. Send /help anytime you want to see what I can do."
