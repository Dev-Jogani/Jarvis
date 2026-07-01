from core.contact_manager import update_preference, get_contact


TASKS = {
    "morning": "good_morning",
}


ENABLE_MESSAGES = {
    "morning": "You'll be greeted every morning from now on. A little sunshine, delivered right on time. 🌞",
}

DISABLE_MESSAGES = {
    "morning": "Alright, mornings will be quiet for now. I'll be right here whenever you want them back. 💤",
}

DEFAULT_ENABLE_MESSAGE = "Done. I've got {task} covered from here on."
DEFAULT_DISABLE_MESSAGE = "Done. {task} is switched off, for now."


HELP_TEXT = (
    "Here's what I can do for you so far:\n\n"
    "/enable <task>\n"
    "/disable <task>\n"
    "/status\n"
    "/help\n\n"
    "Tasks: " + ", ".join(TASKS.keys())
)


def handle_command(message):

    text = message["text"].strip().lower()

    chat_id = message["chat_id"]

    print("COMMAND RECEIVED:", repr(text))

    parts = text.split()


    if text == "/help":

        return HELP_TEXT


    if text == "/status":

        contact = get_contact(chat_id)

        if not contact:
            return "We haven't properly met yet. Send me anything and I'll remember you from then on."

        preferences = contact.get("preferences", {})

        lines = [
            f"{name}: {'on' if preferences.get(pref_key, False) else 'off'}"
            for name, pref_key in TASKS.items()
        ]

        return "Here's where things stand between us:\n" + "\n".join(lines)


    if parts and parts[0] in ("/enable", "/disable"):

        if len(parts) != 2:
            return f"Which one? Try '{parts[0]} morning'."

        task_name = parts[1]

        if task_name not in TASKS:
            return f"I don't know '{task_name}' yet. Send /help and I'll show you what I can do."

        value = parts[0] == "/enable"

        updated = update_preference(chat_id, TASKS[task_name], value)

        if not updated:
            return "We haven't properly met yet. Send me anything and I'll remember you from then on."

        if value:
            return ENABLE_MESSAGES.get(task_name, DEFAULT_ENABLE_MESSAGE.format(task=task_name))

        return DISABLE_MESSAGES.get(task_name, DEFAULT_DISABLE_MESSAGE.format(task=task_name))


    return "I don't recognize that one. Send /help and I'll show you what I can do."
