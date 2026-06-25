"""
Family Chores Bot — Telegram Bot for Weekly Chore Rotation
Sends one message per week with the assigned chore rotation.
"""

import asyncio
import logging
import json
import os
from datetime import datetime, timedelta, timezone, time
from pathlib import Path

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, JobQueue

# --- Configuration ---------------------------------------------------------

BOT_TOKEN = "8845685648:AAFekc_cG8sm9a6FbVLfZgtY2qmJynYsNaU"
CHAT_ID = -5441552802

MEMBERS = [
    "Mum (Priscilla)",
    "Brandon",
    "Sieanna",
]

CHORES = [
    "Backyard cleanup",
]

POST_DAY = 0
POST_TIME = time(hour=9, minute=0, tzinfo=timezone.utc)

STATE_FILE = Path(__file__).parent / "chores_state.json"

# --- State Management ------------------------------------------------------

def load_state():
    if STATE_FILE.exists():
        try:
            with open(STATE_FILE, encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            pass
    return {"current_week": 0, "rotation_order": list(MEMBERS), "completed": {}, "last_week_posted": -1}

def save_state(state):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2, ensure_ascii=False)

def get_assignments(state):
    assignments = {}
    n = len(state["rotation_order"])
    for i, chore in enumerate(CHORES):
        person_idx = (state["current_week"] + i) % n
        assignments[chore] = state["rotation_order"][person_idx]
    return assignments

def next_rotation(state):
    state["current_week"] += 1
    state["completed"] = {}
    save_state(state)
    return state

# --- Bot Handlers ----------------------------------------------------------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Family Chores Bot\n\n"
        "I'll post the weekly chore rotation every Monday!\n\n"
        "Commands:\n"
        "/week - See this week's chores\n"
        "/done - Mark a chore as done\n"
        "/status - See what's been completed\n"
        "/rotation - See the rotation order\n"
        "/help - Show this message"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await start(update, context)

async def show_week(update: Update, context: ContextTypes.DEFAULT_TYPE):
    state = load_state()
    assignments = get_assignments(state)
    week_num = state["current_week"] + 1
    lines = [f"Week {week_num} - Chore Assignments"]
    for chore, person in assignments.items():
        done = state["completed"].get(str(state["current_week"]), [])
        check = " [DONE]" if chore in done else ""
        lines.append(f"{chore} -> {person}{check}")
    lines.append("Next rotation: next Monday")
    await update.message.reply_text("\n".join(lines))

async def done_chore(update: Update, context: ContextTypes.DEFAULT_TYPE):
    state = load_state()
    assignments = get_assignments(state)
    completed = state["completed"].get(str(state["current_week"]), [])
    keyboard = []
    for chore, person in assignments.items():
        if chore not in completed:
            keyboard.append([InlineKeyboardButton(
                f"{chore} (assigned to {person})",
                callback_data=f"done:{chore}"
            )])
    if not keyboard:
        await update.message.reply_text("All chores for this week are done! Great job everyone!")
        return
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Select a chore to mark as done:", reply_markup=reply_markup)

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data.startswith("done:"):
        chore = query.data[5:]
        state = load_state()
        week_key = str(state["current_week"])
        if week_key not in state["completed"]:
            state["completed"][week_key] = []
        if chore not in state["completed"][week_key]:
            state["completed"][week_key].append(chore)
            save_state(state)
        assignments = get_assignments(state)
        person = assignments.get(chore, "Unknown")
        await query.edit_message_text(f"{chore} marked as done by {person}!")
        if len(state["completed"][week_key]) >= len(CHORES):
            await query.message.reply_text("All chores complete this week! Well done team!")

async def show_status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    state = load_state()
    assignments = get_assignments(state)
    completed = state["completed"].get(str(state["current_week"]), [])
    lines = [f"Week {state['current_week'] + 1} Status"]
    for chore, person in assignments.items():
        status = "[DONE]" if chore in completed else "[PENDING]"
        lines.append(f"{chore} ({person}): {status}")
    total = len(CHORES)
    done = len(completed)
    lines.append(f"{done}/{total} chores completed")
    await update.message.reply_text("\n".join(lines))

async def show_rotation(update: Update, context: ContextTypes.DEFAULT_TYPE):
    state = load_state()
    lines = ["Current Rotation Order"]
    for i, member in enumerate(state["rotation_order"]):
        arrow = " <-- Current" if i == state["current_week"] % len(state["rotation_order"]) else ""
        lines.append(f"{i+1}. {member}{arrow}")
    lines.append("Order rotates every week")
    await update.message.reply_text("\n".join(lines))

# --- Weekly Posting --------------------------------------------------------

async def post_weekly_chores(context: ContextTypes.DEFAULT_TYPE):
    state = load_state()
    if state["last_week_posted"] == state["current_week"]:
        return
    assignments = get_assignments(state)
    week_num = state["current_week"] + 1
    lines = [
        f"Weekly Chores - Week {week_num}",
        "Here are this week's assignments:"
    ]
    for chore, person in assignments.items():
        lines.append(f"{chore} -> {person}")
    lines.append("Use /done to mark chores complete!")
    lines.append("See you next Monday!")
    await context.bot.send_message(chat_id=CHAT_ID, text="\n".join(lines))
    state["last_week_posted"] = state["current_week"]
    save_state(state)
    next_rotation(state)

async def weekly_check(context: ContextTypes.DEFAULT_TYPE):
    now = datetime.now(timezone.utc)
    if now.weekday() == POST_DAY and now.hour == POST_TIME.hour and now.minute == POST_TIME.minute:
        await post_weekly_chores(context)

# --- Main ------------------------------------------------------------------

async def post_now(update: Update, context: ContextTypes.DEFAULT_TYPE):
    state = load_state()
    assignments = get_assignments(state)
    week_num = state["current_week"] + 1
    lines = [
        f"Weekly Chores - Week {week_num} (Test Post)",
        "Here are this week's assignments:"
    ]
    for chore, person in assignments.items():
        lines.append(f"{chore} -> {person}")
    lines.append("Use /done to mark chores complete!")
    await update.message.reply_text("\n".join(lines))

async def async_main():
    logging.basicConfig(
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        level=logging.INFO
    )
    logger = logging.getLogger(__name__)
    state = load_state()
    logger.info(f"Current rotation week: {state['current_week']}")
    logger.info(f"Rotation order: {state['rotation_order']}")
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("week", show_week))
    app.add_handler(CommandHandler("done", done_chore))
    app.add_handler(CommandHandler("status", show_status))
    app.add_handler(CommandHandler("rotation", show_rotation))
    app.add_handler(CommandHandler("postnow", post_now))
    app.add_handler(CallbackQueryHandler(button_callback))
    job_queue = app.job_queue
    job_queue.run_repeating(weekly_check, interval=3600, first=10)
    logger.info("Bot started. Polling for updates...")
    await app.initialize()
    await app.updater.start_polling(allowed_updates=Update.ALL_TYPES)
    await app.start()
    logger.info("Bot is now running. Press Ctrl+C to stop.")
    try:
        await asyncio.Event().wait()
    except asyncio.CancelledError:
        pass
    finally:
        await app.updater.stop()
        await app.stop()
        await app.shutdown()

if __name__ == "__main__":
    asyncio.run(async_main())
