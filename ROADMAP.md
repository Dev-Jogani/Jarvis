# JARVIS ROADMAP

## Vision

Build a modular personal automation platform (Jarvis) that can automate daily tasks, interact with different providers, and eventually become an AI-powered personal assistant.

---

# Version 1 - Messaging Platform (Current)

## Goal

Create a provider-independent messaging platform.

### Completed

- [x] Project setup
- [x] Python installation
- [x] Telegram Bot integration
- [x] First message sent
- [x] Initial project structure

### Remaining

- [x] Contact Manager
- [x] Notification Layer
- [x] Multiple Contacts
- [x] Generalized commands (`/enable`, `/disable`, `/status`, `/help`)
- [x] Personalized, human-toned replies (including edge cases: bare `/enable`, plain chat, unknown commands)
- [x] Fail-fast startup check for a missing/invalid `BOT_TOKEN`
- [x] End-to-end test against a real Telegram bot
- [x] Refactor architecture — moved Telegram-specific receiving logic out of `core/` into `providers/telegram.py`; `core/` is now fully provider-agnostic on both send and receive paths
- [x] Git repository initialized, first commit made
- [x] Fixed-time scheduler — `good_morning` now fires daily at `GOOD_MORNING_TIME` via the `schedule` package, not just once at startup
- [ ] Logging
- [ ] Configuration
- [ ] Documentation
- [ ] GitHub Repository (push local repo to a remote)
- [ ] Release v1.0.0

---

# Version 2

- Weather Notifications
- Reminder System
- Birthday Wishes
- Daily Quotes

---

# Version 3

- WhatsApp Provider
- Email Provider
- Discord Provider

---

# Version 4

- AI Brain
- Memory
- LangGraph
- Tool Calling

---

# Version 5

- Voice Assistant
- Offline Support
- Local LLM
