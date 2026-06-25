---
name: deploy-python-discord-bot-to-railway-24-7
description: Deploy Python Discord bot to Railway 24/7
version: 1.0.0
category: general
tags: [discord bot, railway, deployment, 24/7 hosting, python]
status: draft
confidence: 0.7
source: learned
owner: admin
created: "2026-06-25T15:32:11Z"
---

## When to Use

User's Discord bot only runs while their terminal is open; they need it hosted 24/7 without keeping their computer on.

## Procedure

1. Create a dedicated deployment folder (e.g., `chores_bot_deploy/`) and copy the bot script into it.
2. Write `requirements.txt` listing all Python dependencies (e.g., discord.py, python-dotenv).
3. Write `Procfile` with the command to run the bot: `worker: python bot.py`.
4. Write `runtime.txt` specifying the Python runtime version (e.g., `python-3.11.0`).
5. Modify the bot script to read the bot token from an environment variable (e.g., `os.getenv('BOT_TOKEN')`).
6. Initialize a git repository in the folder, add remote to your GitHub repo, commit, and push.
7. Log into Railway.app, create a new project from your GitHub repo, set the `BOT_TOKEN` environment variable, and deploy.

Prepare a deployment folder with proper config files (requirements.txt, Procfile, runtime.txt) and a bot script that reads token from environment, then push to GitHub and connect the repo to Railway for automatic deployment.
