import telebot
#https://

API_TOKEN = ""
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id, 'Привет!')

@bot.message_handler(content_types=['text'])

def msg(message):
    if "https://" in message.text:
        bot.delete_message(message.chat.id, message.id)

bot.infinity_polling()


