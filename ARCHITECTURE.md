# JARVIS ARCHITECTURE

## Overview

Jarvis is designed as a modular personal automation platform.

The core principle is:

> Jarvis should not depend on a specific communication platform.

Telegram, WhatsApp, Email, Discord, etc. are only providers.

---

# High Level Architecture

```
                 JARVIS
                    |
                    |
              Task Engine
                    |
                    |
              Core Services
                    |
        -------------------------
        |                       |
 Notification Layer       Contact Manager
        |
        |
 Provider Layer
        |
 -------------------------
 |           |            |
Telegram  WhatsApp     Email
```

---

# Module Responsibilities

## Tasks

Location:

```
tasks/
```

Purpose:

Tasks define WHAT Jarvis should do.

Examples:

```
good_morning.py
weather.py
birthday.py
reminder.py
```

Rules:

- Tasks should not directly call providers.
- Tasks should only request actions.

Example:

```
Send good morning message
```

not:

```
Send Telegram message
```

---

# Core

Location:

```
core/
```

Purpose:

Contains Jarvis internal logic.

Responsibilities:

- Decision making
- Task coordination
- Configuration
- Scheduling
- Notification routing

---

# Providers

Location:

```
providers/
```

Purpose:

External communication integrations.

Examples:

```
telegram.py
whatsapp.py
email.py
```

Rules:

- Providers only know how to communicate.
- Providers should not know about tasks.
- Providers should not manage contacts.
- Providers own both directions of communication: sending (`send_message`) and receiving (`get_updates`). Polling/webhook mechanics and the provider's raw message format never leak into `core/`.

Each provider exposes a common shape so `core/` can treat them interchangeably:

```
send_message(chat_id, message)
get_updates() -> [{ name, chat_id, text }, ...]
```

`main.py` is the composition root: it's the only place that imports a concrete provider module and wires its `get_updates`/`send_message` into the generic `core/receiver.py` listener. Adding WhatsApp means writing `providers/whatsapp.py` with the same two functions and wiring it in `main.py` — no changes to `core/`.

---

# Notification Flow

Current design:

```
Good Morning Task

        |

        v

Notification Manager

        |

        v

Selected Provider

        |

        v

External Platform
```

Example:

```
Good Morning Task

        |

        v

Notifier

        |

        v

Telegram Provider

        |

        v

Telegram API
```

---

# Contact Management

Contacts represent people, not platforms.

Future design:

```
contacts.json

Person

 |

 +-- Telegram

 |

 +-- WhatsApp

 |

 +-- Email
```

Example:

```
Rahul

Telegram:
    chat_id

WhatsApp:
    phone

Email:
    address
```

---

# Configuration

Sensitive information should never be stored in code.

Example:

```
.env

BOT_TOKEN
GOOD_MORNING_TIME
API_KEYS
```

---

# Development Rules

## Single Responsibility

Each module should have one reason to change.

## Provider Independence

Adding a new provider should not require changing tasks.

## Documentation First

Important changes should update:

- DEVLOG.md
- SESSION.md
- ARCHITECTURE.md
- ROADMAP.md

## Small Commits

Every completed feature should have a meaningful Git commit.

---

# Current Version

Version:

```
v1.0 - Messaging Platform
```

Current Provider:

```
Telegram
```

Future Providers:

```
WhatsApp
Email
Discord
```

---

# Current Status

Completed:

- Project setup
- Telegram integration
- First successful message
- Contact Manager
- Notification Layer
- Generalized command system (`/enable <task>`, `/disable <task>`, `/status`, `/help`)
- Command/message replies routed back to the user through the provider
- Warm, personalized reply copy for every case (welcome, enable/disable, status, help, plain chat, malformed commands, unknown tasks)
- Personalized `good_morning` messages (addresses each contact by name)
- Fail-fast `BOT_TOKEN` verification at startup (`verify_token()` in `providers/telegram.py`) — Jarvis now exits with a clear error instead of silently doing nothing if the token is missing/invalid/unreachable
- Verified working end-to-end against a real Telegram bot
- Provider independence fixed on the receiving path: `core/telegram_receiver.py` (which hardcoded Telegram's API directly inside `core/`) was replaced by a generic `core/receiver.py` + `providers/telegram.py:get_updates()`. `core/` now has zero knowledge of Telegram on either the send or receive path.
- Real fixed-time scheduler (`core/scheduler.py`) — `good_morning` fires daily at `GOOD_MORNING_TIME` (configurable via `.env`, default `07:00`) using the `schedule` package, checked every iteration of `main.py`'s loop via `run_pending()`. Replaces the old startup-only trigger.

Next:

- Logging
