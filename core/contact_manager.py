import json
import os


CONTACT_FILE = "data/contacts.json"


def load_contacts():
    if not os.path.exists(CONTACT_FILE):
        return []

    with open(CONTACT_FILE, "r") as file:
        data = json.load(file)

    return data.get("contacts", [])


def save_contacts(contacts):
    with open(CONTACT_FILE, "w") as file:
        json.dump(
            {
                "contacts": contacts
            },
            file,
            indent=4
        )


def get_contacts_for(task_name):
    contacts = load_contacts()

    result = []

    for contact in contacts:
        preferences = contact.get(
            "preferences",
            {}
        )

        if preferences.get(task_name, False):
            result.append(contact)

    return result


def contact_exists(chat_id):
    contacts = load_contacts()

    return any(
        contact["chat_id"] == chat_id
        for contact in contacts
    )


def get_contact(chat_id):
    contacts = load_contacts()

    for contact in contacts:
        if contact["chat_id"] == chat_id:
            return contact

    return None


def add_contact(contact):
    contacts = load_contacts()

    if contact_exists(contact["chat_id"]):
        return False

    contacts.append(contact)

    save_contacts(contacts)

    return True


def update_preference(chat_id, preference, value):

    contacts = load_contacts()

    for contact in contacts:

        if contact["chat_id"] == chat_id:

            if "preferences" not in contact:
                contact["preferences"] = {}

            contact["preferences"][preference] = value

            save_contacts(contacts)

            return True

    return False
