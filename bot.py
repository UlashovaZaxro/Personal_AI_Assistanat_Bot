import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Enable logging for debugging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# ---- Your To-Do list storage ----
todo_list = []

# --- Start Command ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Hello! I'm your personal Assistant Bot.\n\n"
        "Here’s what I can do:\n"
        "✅ /add <task> - Add a new task\n"
        "📋 /list - Show your tasks\n"
        "❌ /done <task_number> - Remove a task\n"
        "💧 /drink - Remind you to drink water\n"
        "📖 /read - Remind you to read a book\n"
        "💡 /recommend - Get a useful recommendation"
    )

# --- Add task to To-Do list ---
async def add_task(update: Update, context: ContextTypes.DEFAULT_TYPE):
    task = " ".join(context.args)
    if not task:
        await update.message.reply_text("❗ Please type a task after /add")
    else:
        todo_list.append(task)
        await update.message.reply_text(f"✅ Task added: {task}")

# --- Show To-Do list ---
async def list_tasks(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not todo_list:
        await update.message.reply_text("📋 Your to-do list is empty.")
    else:
        tasks = "\n".join([f"{i+1}. {task}" for i, task in enumerate(todo_list)])
        await update.message.reply_text(f"📋 Your To-Do List:\n{tasks}")

# --- Mark task as done ---
async def done_task(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("❗ Please give me the task number to remove. Example: /done 1")
        return

    try:
        task_num = int(context.args[0]) - 1
        if 0 <= task_num < len(todo_list):
            removed = todo_list.pop(task_num)
            await update.message.reply_text(f"✅ Task completed & removed: {removed}")
        else:
            await update.message.reply_text("❗ Invalid task number.")
    except ValueError:
        await update.message.reply_text("❗ Please enter a valid number.")

# --- Drink water reminder ---
async def drink(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("💧 Don’t forget to drink a glass of water!")

# --- Read book reminder ---
async def read(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📖 Time to read a few pages of your book!")

# --- Recommendations ---
async def recommend(update: Update, context: ContextTypes.DEFAULT_TYPE):
    tips = [
        "💡 Take a 5-minute break after 25 minutes of work.",
        "💡 Write down 3 goals for today and complete them.",
        "💡 Drink water regularly to stay focused.",
        "💡 Read 10 pages of a book daily.",
        "💡 Practice gratitude: write down 1 thing you're thankful for."
    ]
    import random
    await update.message.reply_text(random.choice(tips))

# --- Handle unknown messages ---
async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("❓ Sorry, I don’t understand that command. Type /start to see options.")

# --- Main Function ---
def main():
    # Replace YOUR_TOKEN_HERE with your token
    application = Application.builder().token("8357108486:AAF4NdMXqlW4DbHCiviZgIgMDC0VT6lMopk").build()

    # Commands
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("add", add_task))
    application.add_handler(CommandHandler("list", list_tasks))
    application.add_handler(CommandHandler("done", done_task))
    application.add_handler(CommandHandler("drink", drink))
    application.add_handler(CommandHandler("read", read))
    application.add_handler(CommandHandler("recommend", recommend))

    # Handle unknown messages
    application.add_handler(MessageHandler(filters.COMMAND, unknown))

    # Run bot
    print("🤖 Bot is running...")
    application.run_polling()

if __name__ == "__main__":
    main()
