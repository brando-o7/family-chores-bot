---
name: set-up-a-weekly-chore-rotation-telegram-bot
description: Set up a weekly chore rotation Telegram bot
version: 1.0.0
category: general
tags: [Telegram bot, chore rotation, python-telegram-bot, automation, group chat]
status: draft
confidence: 0.85
source: learned
owner: admin
created: "2026-06-24T20:40:48Z"
---

## When to Use

Need a Telegram bot that sends rotating weekly chore assignments to a group chat automatically.

## Procedure

1. Create a new bot via @BotFather on Telegram and save the token.
2. Add the bot to your Telegram group chat.
3. Send `/start` in the group to register the chat, then extract the chat ID from bot updates using `/getUpdates`.
4. Write a Python script using `python-telegram-bot` that handles `/week` command (or scheduled job) to send the next chore assignment based on a rotating list of members.
5. Handle asyncio event loop correctly: use `asyncio.run(main())` with `app.run_polling()` inside an async main function (Python 3.14+ may need extra care).
6. Run the script persistently (on Windows: `start /B python bot.py` or a proper service; on Linux: a systemd service or screen/tmux).

Build a custom Python bot using python-telegram-bot with in-memory rotation logic and a `/week` command, deployed as a persistent background process.
