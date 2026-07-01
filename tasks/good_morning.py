from core.contact_manager import get_contacts_for
from core.notifier import notify


def run_good_morning():

    contacts = get_contacts_for(
        "good_morning"
    )

    for contact in contacts:

        message = f"""
🌞 Good Morning, {contact['name']}!

Have a wonderful day.
Keep smiling! 😊
"""

        notify(
            contact,
            message
        )
