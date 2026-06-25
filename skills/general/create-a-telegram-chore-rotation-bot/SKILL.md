---
name: create-a-telegram-chore-rotation-bot
description: Create a Telegram Chore Rotation Bot
version: 1.0.0
category: general
tags: [telegram bot, chore rotation, python-telegram-bot, family automation, weekly reminders]
status: draft
confidence: 0.85
source: learned
owner: admin
created: "2026-06-24T20:28:25Z"
---

## When to Use

A family wanted to automate weekly chore rotation reminders in a Telegram group, without using existing bots that lack rotation logic.

## Procedure

1. Create a new Telegram bot via @BotFather, get the API token, and choose a username ending in _bot.
2. Add the bot to your family group chat by searching its username and selecting 'Add Members'.
3. Send a command (e.g., /start) in the group so the bot receives an update; use the Telegram getUpdates API to retrieve the chat ID (e.g., -123456789).
4. Write a Python script using python-telegram-bot that defines a list of chore assignees and a rotation index, and schedules a weekly job (e.g., using JobQueue) to send a message like 'This week's chore: [name] does [task]'.
5. Set the bot to poll for updates (application.run_polling()) and run it continuously (e.g., on a VPS, Raspberry Pi, or your own computer 24/7).
6. Test by checking if the first weekly message appears, and add/remove members by editing the script and restarting.

A custom Telegram bot was built in Python using python-telegram-bot, storing a rotating list of family members and sending a weekly assignment message to the group.
