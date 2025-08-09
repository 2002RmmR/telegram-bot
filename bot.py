import telebot
from telebot import types

# توكن البوت
TOKEN = "7979338324:AAGHORBK_NgKR8m2jj8QRxdeI451pF_1aE4"
bot = telebot.TeleBot(TOKEN)

# لما المستخدم يكتب /start أو يفتح البوت
@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("ابدا ♥️")
    markup.add(btn1)
    bot.send_message(message.chat.id, "اهلا بيك في البوت 🤍", reply_markup=markup)

# لما المستخدم يضغط على الزر
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    if message.text == "ابدا ♥️":
        bot.send_message(message.chat.id, "نورت في البوت 🌟")
    else:
        bot.send_message(message.chat.id, "جرب تضغط على الزر ♥️")

# تشغيل البوت باستمرار
print("Bot is running...")
bot.infinity_polling()