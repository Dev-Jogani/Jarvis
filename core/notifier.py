from providers.telegram import send_message


def notify(contact, message):
    if "chat_id" in contact:
        send_message(
            contact["chat_id"],
            message
        )
