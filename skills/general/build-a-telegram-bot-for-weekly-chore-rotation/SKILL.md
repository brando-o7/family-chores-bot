---
name: build-a-telegram-bot-for-weekly-chore-rotation
description: Build a Telegram bot for weekly chore rotation
version: 1.0.0
category: general
tags: [telegram bot, python, chore rotation, automation, group chat]
status: draft
confidence: 0.85
source: learned
owner: admin
created: "2026-06-25T15:22:22Z"
---

## When to Use

A family needed a Telegram bot in a group chat that shows who cleans the backyard each week, rotating between three members.

## Procedure

1. 1. Create a bot via BotFather on Telegram, save the API token.
2. 2. Install python-telegram-bot (e.g., `pip install python-telegram-bot`).
3. 3. Write a Python script that uses `Application.builder().token(TOKEN).build()` and adds command handlers for /start, /help, and /week.
4. 4. Implement rotation logic: store assignments (e.g., in a dictionary or file) and calculate the current week's assignee from a start date.
5. 5. Get the group chat ID by having a user send /start in the group and fetching the update via `get_updates()` or the first update.
6. 6. Run the script with `app.run_polling()`. Keep the process running (e.g., using `start /B python bot.py` on Windows or a screen session on Linux).

Created a Python Telegram bot using python-telegram-bot library that responds to /week with the current assignee and updates the rotation weekly, launched via polling on a local machine.
