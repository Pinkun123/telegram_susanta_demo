import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

TOKEN = '7024314390:AAFV909l6oB6bWEJfyyPsFxDJcWJFrWmkEs'

SITE_URL = 'https://www.bigbasket.com/sh/b93c3'

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = InlineKeyboardMarkup()
    markup.add(
        InlineKeyboardButton(
            text='Open Susanta App',
            web_app=WebAppInfo(url=SITE_URL)
        )
    )

    bot.send_message(
        message.chat.id,
        'Click the button below to open the app',
        reply_markup=markup
    )

bot.infinity_polling()
