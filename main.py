import os
from dotenv import load_dotenv
load_dotenv()
import logging
import random
from collections import deque
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters,
)

# ----------------- Logging Setup -----------------
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# ----------------- Load Bot Token -----------------
BOT_TOKEN = os.getenv("BOT_TOKEN")

# ----------------- Message Lists -----------------
jokes = [
    "Why don’t scientists trust atoms? Because they make up everything!",
    "Parallel lines have so much in common. It’s a shame they’ll never meet.",
    "I told my computer I needed a break, and it said, 'No problem, I’ll go to sleep.'",
    "Why did the scarecrow win an award? Because he was outstanding in his field!",
    "I would tell you a construction joke, but I’m still working on it.",
    "I used to play piano by ear, but now I use my hands.",
    "Why can’t your nose be 12 inches long? Because then it would be a foot.",
    "Why did the bicycle fall over? It was two-tired.",
    "I’m reading a book about anti-gravity — it’s impossible to put down!",
    "What did one ocean say to the other ocean? Nothing, they just waved.",
    "I told my wife she was drawing her eyebrows too high — she looked surprised.",
    "Why did the math book look sad? Because it had too many problems.",
    "I’m on a seafood diet — I see food and I eat it.",
    "What do you call fake spaghetti? An impasta.",
    "Why don’t eggs tell jokes? They’d crack each other up.",
    "How do you organize a space party? You planet.",
    "Why did the golfer bring two pairs of pants? In case he got a hole in one.",
    "I used to be addicted to soap, but I’m clean now.",
    "Why did the coffee file a police report? It got mugged.",
    "What’s brown and sticky? A stick.",
    "Why did the tomato turn red? Because it saw the salad dressing!",
    "How do you make a tissue dance? Put a little boogie in it.",
    "Why can’t a leopard hide? Because he’s always spotted.",
    "I told my friend 10 jokes to make him laugh — sadly, no pun in ten did.",
    "What did the big flower say to the little flower? 'Hey, bud!'",
    "Why did the picture go to jail? Because it was framed.",
    "I would tell you a chemistry joke, but I know I wouldn’t get a reaction.",
    "Why was the math lecture so long? The professor kept going off on a tangent.",
    "What do you call cheese that isn’t yours? Nacho cheese.",
    "What did the zero say to the eight? Nice belt!",
    "Why do cows have hooves instead of feet? Because they lactose.",
    "I used to have a job crushing cans — it was soda pressing.",
    "Why did the orange stop? It ran out of juice.",
    "What do you call a bear with no teeth? A gummy bear.",
    "Why did the chicken join a band? Because it had the drumsticks.",
    "What do you call a factory that makes good products? A satisfactory.",
    "Why don’t skeletons fight each other? They don’t have the guts.",
    "I’m reading a book on teleportation — it’s bound to take me places.",
    "Why was the computer cold? It left its Windows open.",
    "Why did the cookie go to the doctor? Because it felt crummy.",
    "Why was the broom late? It swept in.",
    "What’s a skeleton’s least favorite room? The living room.",
    "Why did the man run around his bed? He was trying to catch up on sleep.",
    "I’m so good at sleeping, I can do it with my eyes closed.",
    "Why do seagulls fly over the ocean? Because if they flew over the bay, they’d be bagels.",
    "What did the janitor say when he jumped out of the closet? 'Supplies!'",
    "Why do bees have sticky hair? Because they use honeycombs.",
    "Why don’t oysters share their pearls? Because they’re shellfish.",
    "Why did the music teacher need a ladder? To reach the high notes.",
    "Why don’t some couples go to the gym? Because some relationships don’t work out."
]


motivations = [
    "You are stronger than you think.",
    "Believe in yourself.",
    "Small steps lead to big changes.",
    "Dream it. Do it.",
    "Progress, not perfection.",
    "You’ve got this!",
    "Keep going — you’re closer than you think.",
    "Don’t stop until you’re proud.",
    "Every day is a new beginning.",
    "Your only limit is your mind.",
    "Start where you are, use what you have, do what you can.",
    "Make it happen.",
    "Stay positive, work hard, make it happen.",
    "Focus on the step in front of you.",
    "It always seems impossible until it’s done.",
    "Be brave enough to start.",
    "Do something today your future self will thank you for.",
    "Turn your ‘can’ into ‘did’.",
    "The secret of getting ahead is getting started.",
    "Doubt kills more dreams than failure ever will.",
    "You didn’t come this far to only come this far.",
    "Discipline beats motivation.",
    "One day or day one — you decide.",
    "Action is the key to success.",
    "Don’t wish for it. Work for it.",
    "If you get tired, learn to rest, not quit.",
    "Push yourself, because no one else is going to do it for you.",
    "Start small. Stay consistent.",
    "Fall seven times, stand up eight.",
    "Focus on progress, not perfection.",
    "Be stronger than your excuses.",
    "Your future starts today.",
    "The harder you work, the luckier you get.",
    "Trust the process.",
    "You are your only limit.",
    "The best time to start was yesterday. The next best is now.",
    "Keep your eyes on the goal.",
    "You’re doing better than you think.",
    "Consistency creates miracles.",
    "Do it with passion or not at all.",
    "Stay patient and trust your journey.",
    "Your mindset determines your success.",
    "Every accomplishment starts with the decision to try.",
    "Don’t look back — you’re not going that way.",
    "Work hard in silence. Let success make the noise.",
    "Make today count.",
    "Be unstoppable.",
    "Keep moving forward.",
    "Turn challenges into opportunities.",
    "Success is the sum of small efforts repeated daily."
]


productivity_tips = [
    "Plan your day the night before.",
    "Start your morning with your most important task.",
    "Use the Pomodoro technique — work 25 minutes, rest 5.",
    "Set clear daily goals.",
    "Prioritize tasks using the Eisenhower Matrix.",
    "Turn off unnecessary notifications.",
    "Keep your workspace clean and minimal.",
    "Break big tasks into smaller steps.",
    "Take short breaks to recharge.",
    "Avoid multitasking — focus on one thing at a time.",
    "Use a to-do list or task app.",
    "Batch similar tasks together.",
    "Set time limits for tasks.",
    "Review your goals weekly.",
    "Start with the hardest task first.",
    "Delegate tasks when possible.",
    "Use keyboard shortcuts to save time.",
    "Learn to say no to distractions.",
    "Schedule downtime to prevent burnout.",
    "Automate repetitive work.",
    "Drink water and stay hydrated.",
    "Use calendar blocks for focused work sessions.",
    "Finish what you start before moving on.",
    "Track how you spend your time.",
    "Use two-minute rule — if it takes less than 2 minutes, do it now.",
    "Limit social media during work hours.",
    "Create a morning routine that energizes you.",
    "Work in a quiet environment.",
    "Plan your top 3 priorities for the day.",
    "Avoid perfectionism — done is better than perfect.",
    "Use templates for recurring tasks.",
    "Reflect on what worked and what didn’t each day.",
    "Declutter your digital files regularly.",
    "Keep your phone out of reach while working.",
    "Reward yourself after completing big tasks.",
    "Stand up and stretch every hour.",
    "Don’t overcommit your schedule.",
    "Use deadlines to create focus.",
    "Check email only at specific times.",
    "Learn shortcuts for tools you use daily.",
    "Focus on results, not hours worked.",
    "Limit meetings to what’s truly necessary.",
    "Write down distracting thoughts to revisit later.",
    "Sleep well — productivity starts with rest.",
    "Listen to instrumental music to stay focused.",
    "Review tomorrow’s plan before bed.",
    "Batch your errands and similar tasks together.",
    "Start small if you feel overwhelmed.",
    "Use positive self-talk to stay motivated.",
    "Track your progress to stay accountable."
]

# ----------------- Helper Functions -----------------
def _ensure_queue(user_data, key, items):
    """Ensure a shuffled queue exists for a category in user_data."""
    if key not in user_data or not user_data[key]:
        bag = items[:]               # copy list
        random.shuffle(bag)          # shuffle items
        user_data[key] = deque(bag)  # store as queue
    return user_data[key]

def get_next_nonrepeating(context, key, items):
    """Return the next non-repeating item; reshuffle when queue is empty."""
    q = _ensure_queue(context.user_data, key, items)
    return q.popleft()

# ----------------- Command Handlers -----------------
async def start(update: Update, context):
    """Send welcome message and prepare queues."""
    # Initialize per-user queues
    _ensure_queue(context.user_data, "jokes_q", jokes)
    _ensure_queue(context.user_data, "motivations_q", motivations)
    _ensure_queue(context.user_data, "productivity_q", productivity_tips)

    keyboard = [["Tell me a joke", "Motivate me", "Give me a productivity tip"]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text(
        "Hi there! 👋\nI can cheer you up, motivate you, or help you stay productive.\nChoose one:",
        reply_markup=reply_markup,
    )

# ----------------- Message Handler -----------------
async def handle_message(update: Update, context):
    """Respond with a random item (no repeats until cycle resets)."""
    user_text = update.message.text.lower()

    if "joke" in user_text:
        response = get_next_nonrepeating(context, "jokes_q", jokes)
    elif "motivate" in user_text:
        response = get_next_nonrepeating(context, "motivations_q", motivations)
    elif "productivity" in user_text:
        response = get_next_nonrepeating(context, "productivity_q", productivity_tips)
    else:
        response = "Please choose one of the options below 😊"

    await update.message.reply_text(response)

# ----------------- Main Function -----------------
def main():
    """Run the bot."""
    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN not found. Create a .env file with BOT_TOKEN=your_token_here")

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Register handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logging.info("🤖 Bot is running...")
    app.run_polling()

# ----------------- Run -----------------
if __name__ == "__main__":
    main()
