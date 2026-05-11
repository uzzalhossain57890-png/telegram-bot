import telebot
from telebot import types
import json
import os

TOKEN = "8625919339:AAGl9YEP-IAQouk3jCC1Eaoo-srOloZc198"
ADMIN_ID = 7750636787

CPA_LINK = "https://optilinklock.com/script_include.php?id=1895441"
bot = telebot.TeleBot(TOKEN)

DATA_FILE = "users.json"

if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w") as f:
        json.dump({}, f)

def load_data():
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f)

TASK_LINK = "https://singingfiles.com/show.php?l=0&u=2526065&id=54747"
TASK_REWARD = 100
REF_BONUS = 50
MIN_WITHDRAW = 60

@bot.message_handler(commands=['start'])
def start(message):
    user_id = str(message.chat.id)
    data = load_data()

    if user_id not in data:
        data[user_id] = {
            "balance": 0,
            "ref": 0
        }

        args = message.text.split()

        if len(args) > 1:
            ref_id = args[1]

            if ref_id != user_id and ref_id in data:
                data[ref_id]["balance"] += REF_BONUS
                data[ref_id]["ref"] += 1

                bot.send_message(
                    ref_id,
                    f"🎉 New Referral Joined!\n+{REF_BONUS} Coins Added"
                )

    save_data(data)

    bot.send_message(
        message.chat.id,
        "💰 Welcome To Earning Bot\n\nUse:\n/task\n/balance\n/refer\n/withdraw"
    )

@bot.message_handler(commands=['task'])
def task(message):
    text = f"""
🔥 Complete Task & Earn

Reward: {TASK_REWARD} Coins

Task Link:
{TASK_LINK}

After completing send:
 /done
"""
    bot.send_message(message.chat.id, text)

@bot.message_handler(commands=['done'])
data = load_data()

    if user_id not in data:
        data[user_id] = {"balance": 0}

    data[user_id]["balance"] += TASK_REWARD

    save_data(data)

    bot.send_message(
        message.chat.id,
        f"✅ Task Completed\n💰 {TASK_REWARD} Coins Added"
    )@bot.message_handler(commands=['balance'])
def balance(message):
    user_id = str(message.chat.id)

    data = load_data()

    bal = data.get(user_id, {}).get("balance", 0)

    bot.send_message(
        message.chat.id,
        f"💰 Your Balance: {bal} Coins"
    )
def done(message):
    user_id = str(message.chat.id)
    data = load_data()

    data[user_id]["balance"] += TASK_REWARD

    save_data(data)

    bot.send_message(
        message.chat.id,
        f"✅ Task Completed\n💰 {TASK_REWARD} Coins Added"
    )

@bot.message_handler(commands=['balance'])
def balance(message):
    user_id = str(message.chat.id)
    data = load_data()

    bal = data[user_id]["balance"]

    bot.send_message(
        message.chat.id,
        f"💰 Your Balance: {bal} Coins"
    )

@bot.message_handler(commands=['refer'])
def refer(message):
    user_id = str(message.chat.id)

    link = f"https://t.me/Tajbirearning_bot?start={user_id}"

    bot.send_message(
        message.chat.id,
        f"👥 Invite Friends & Earn\n\nYour Link:\n{link}"
    )

@bot.message_handler(commands=['withdraw'])
def withdraw(message):
    user_id = str(message.chat.id)
    data = load_data()

    bal = data[user_id]["balance"]

    if bal < MIN_WITHDRAW:
        bot.send_message(
            message.chat.id,
            f"❌ Minimum Withdraw {MIN_WITHDRAW} Coins"
        )
        return

    msg = """
Send Withdraw Like:

/cashout bkash 017xxxxxxxx
"""
    bot.send_message(message.chat.id, msg)

@bot.message_handler(commands=['cashout'])
def cashout(message):
    user_id = str(message.chat.id)
    data = load_data()

    bal = data[user_id]["balance"]

    text = message.text.split()

    if len(text) < 3:
        bot.send_message(message.chat.id, "❌ Wrong Format")
        return

    method = text[1]
    number = text[2]

    admin_text = f"""
💸 New Withdraw Request

👤 User: {user_id}
💰 Coins: {bal}
🏦 Method: {method}
📱 Number: {number}
"""

    bot.send_message(ADMIN_ID, admin_text)

    data[user_id]["balance"] = 0
    save_data(data)

    bot.send_message(
        message.chat.id,
        "✅ Withdraw Request Sent"
    )

print("Bot Running...")
@bot.message_handler(commands=['addbalance'])
def add_balance(message):

    if message.chat.id != ADMIN_ID:
        return

    text = message.text.split()

    if len(text) < 3:
        bot.send_message(message.chat.id, "Usage: /addbalance userid amount")
        return

    user_id = text[1]
    amount = int(text[2])

    data = load_data()

    if user_id not in data:
        bot.send_message(message.chat.id, "User not found")
        return

    data[user_id]["balance"] += amount

    save_data(data)

    bot.send_message(
        user_id,
        f"✅ {amount} Coins Added By Admin"
    )

    bot.send_message(
        message.chat.id,
        "✅ Balance Added Successfully"
    )
@bot.message_handler(commands=['task'])
def task(message):
    bot.send_message(message.chat.id, "🔥 Task system working")

@bot.message_handler(commands=['balance'])
def balance(message):
    bot.send_message(message.chat.id, "💰 Balance: 0 Coins")

@bot.message_handler(commands=['refer'])
def refer(message):
    bot.send_message(message.chat.id, "👥 Refer system working")

@bot.message_handler(commands=['withdraw'])
def withdraw(message):
    bot.send_message(message.chat.id, "💸 Withdraw system working")
bot.infinity_polling()

from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

@bot.message_handler(commands=['task'])
def task(message):

    markup = InlineKeyboardMarkup()

    btn = InlineKeyboardButton(
        "🔥 Complete Task",
        url=CPA_LINK
    )

    markup.add(btn)

    bot.send_message(
        message.chat.id,
        "Complete task and earn reward",
        reply_markup=markup
    )
