from core.message_handler import handle_message


def run_listener(get_updates, send_message):

    messages = get_updates()

    for message in messages:

        reply = handle_message(message)

        if reply:
            send_message(message["chat_id"], reply)
