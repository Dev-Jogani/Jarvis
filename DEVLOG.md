# DEVELOPMENT LOG

## Session 1

### Completed

- Created Jarvis project
- Installed Python
- Installed requests
- Installed python-dotenv
- Created project structure
- Implemented Telegram Provider
- Successfully sent first Telegram message

### Important Decisions

- Jarvis is NOT a Telegram bot.
- Telegram is only one notification provider.
- Tasks should never communicate directly with providers.
- Providers should only implement communication logic.
- Future providers include WhatsApp, Email, Discord, etc.

### Git Milestone

Committed together with Sessions 1-4 in the initial commit below.

## Session 2

### Completed

- Generalized command system: `/enable <task>`, `/disable <task>`, `/status`, `/help` (replaces hardcoded `/enable morning` string match)
- Added `TASKS` mapping in `command_handler.py` (command keyword -> preference key) so new tasks can be added without touching parsing logic
- Added `get_contact(chat_id)` to `contact_manager.py`, used by `/status`
- Telegram receiver now sends the command/message handler's reply back to the user (previously replies were computed but discarded)
- Added `core/scheduler.py` with `run_startup_tasks()`, called from `main.py` before the listener loop starts, so `good_morning` is sent to all opted-in contacts each time Jarvis is started

### Important Decisions

- Scheduler is intentionally a startup trigger for now, not a real daily-time scheduler. The final goal is a fixed daily time (e.g. 07:00), but `run_startup_tasks()` is the seam where that logic will be added later without changing `main.py`'s call site.
- Command replies are sent directly through `providers.telegram.send_message`, not through `core/notifier.py`. `notifier.py` remains for task-initiated push notifications (e.g. good_morning); direct replies to an incoming command are a different flow.
- Gave Jarvis a warmer voice: command replies (welcome, enable/disable, status, help, unknown command/task) use human, personable copy instead of terse status strings. Per-task enable/disable messages live in `ENABLE_MESSAGES`/`DISABLE_MESSAGES` dicts in `command_handler.py`, with a generic fallback for tasks that don't have custom copy yet.

### Git Milestone

Committed together with Sessions 1-4 in the initial commit below.

## Session 3

### Completed

- `good_morning` messages are now personalized with the contact's name ("Good Morning, Dev!" instead of a static generic message)
- `/enable`/`/disable` sent without a task name now get specific guidance ("Which one? Try '/enable morning'.") instead of falling into the generic unknown-command reply
- Plain chat messages from an already-known contact now get a warm, personalized reply instead of the flat "Message received"
- Added `verify_token()` to `providers/telegram.py` (calls Telegram's `getMe`); `main.py` now checks it at startup and exits with a clear error if `BOT_TOKEN` is missing/invalid/unreachable, instead of silently doing nothing forever

### Important Decisions

- Startup token verification is a fail-fast check, not a retry loop: if the token is bad, Jarvis should stop immediately with a clear message rather than spin silently (this is exactly the bug we hit and debugged before this session).

### Git Milestone

Committed together with Sessions 1-4 in the initial commit below.

## Session 4 — Architecture fix

### Completed

- Fixed a real provider-independence violation: `core/telegram_receiver.py` hardcoded Telegram's API URL, offset tracking, and response shape directly inside `core/`
- Moved all Telegram-specific polling/parsing into `providers/telegram.py` as `get_updates()`, which returns normalized `{name, chat_id, text}` dicts — same shape `core/` already expected
- Replaced `core/telegram_receiver.py` with a fully generic `core/receiver.py` (`run_listener(get_updates, send_message)`) that has zero knowledge of Telegram
- `main.py` is now the composition root: it imports the concrete `providers.telegram` functions and wires them into the generic `run_listener`. `core/` no longer imports `providers.telegram` at all.

### Important Decisions

- Adding a new provider (WhatsApp, email) now only requires writing a module with matching `get_updates()`/`send_message()` functions and wiring it in `main.py` — no changes to `core/` needed.
- `main.py`, not `core/`, is the one place allowed to know about concrete providers, since it's the assembly point, not business logic.

### Git Milestone

`44ef74c` — initial commit, covering all of Sessions 1-4. `.env` excluded via `.gitignore`; `data/contacts.json` tracked as-is (decided to version real contact data rather than gitignore it).

## Session 5 — Real fixed-time scheduler

### Completed

- Added the `schedule` package as a dependency
- `config.py` now exposes `GOOD_MORNING_TIME` (from `.env`, defaults to `07:00`)
- `core/scheduler.py` rewritten: `setup_schedule()` registers `run_good_morning` against `GOOD_MORNING_TIME`; `run_pending()` checks and fires it. Replaces the old `run_startup_tasks()` which only ran once at process start.
- `main.py` calls `setup_schedule()` once at startup, then `run_pending()` every loop iteration alongside the Telegram poll, so the job fires automatically at the configured time every day

### Important Decisions

- The old "run once on startup" behavior was fully replaced, not kept alongside the new scheduler — it was explicitly a temporary testing shortcut, and the real goal was always a fixed daily time.
- `good_morning` still only fires while `main.py` is running. This isn't a bug in the scheduler — it's inherent to any process-based scheduler. Reliable daily delivery requires Jarvis to be running continuously (laptop awake, or eventually hosted on an always-on device), which is a deployment concern, not a scheduling one.

### Git Milestone

Not committed yet.
