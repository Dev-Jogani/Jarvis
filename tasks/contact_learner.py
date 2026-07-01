from core.contact_manager import add_contact


def learn_from_message(message):

    contact = {
        "name": message["name"],
        "chat_id": message["chat_id"],
        "preferences": {
            "good_morning": False
        }
    }

    return add_contact(contact)
