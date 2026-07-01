# Jarvis

Jarvis is a personal automation assistant. It is designed to be provider-independent: Telegram is currently the only communication channel, but the architecture keeps tasks, contacts, and notifications decoupled from any specific provider so WhatsApp, email, etc. can be added later without rewriting core logic.

See [ARCHITECTURE.md](ARCHITECTURE.md) for the module design, [ROADMAP.md](ROADMAP.md) for what's done and what's next, and [DEVLOG.md](DEVLOG.md) for session-by-session history.

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Create a `.env` file with your Telegram bot token:
   ```
   BOT_TOKEN=your_telegram_bot_token
   GOOD_MORNING_TIME=07:00
   ```
   `GOOD_MORNING_TIME` is optional (defaults to `07:00`, 24-hour format).
3. Run Jarvis and leave it running:
   ```
   python main.py
   ```

## What it does today

- Listens for incoming Telegram messages and automatically learns new contacts
- Supports commands: `/enable <task>`, `/disable <task>`, `/status`, `/help`
- Sends warm, personalized replies back to the user for every message and command (including edge cases like a bare `/enable` or an unknown command)
- Sends a personalized good-morning message every day at `GOOD_MORNING_TIME` to every contact who has enabled it — as long as Jarvis is running at that time
- Checks that `BOT_TOKEN` is valid at startup and exits with a clear error instead of running silently if it's missing or wrong

## Available tasks

| Command name | Preference key | Task |
|---|---|---|
| `morning` | `good_morning` | Sends a good morning message |
