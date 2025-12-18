import telebot,random,os

    # Замени 'TOKEN' на токен твоего бота
    # Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot("token")
    
@bot.message_handler(commands=['start'])
def send_welcome(message):
   name=message.from_user.first_name
   bot.reply_to(message, f'Привет,{name}! Я бот {bot.get_me().first_name}!')

@bot.message_handler(commands=['help'])
def send_help(message):
      bot.reply_to(message, f'/start /hello /bye /clear - активные команды')

@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")

    
@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")


@bot.message_handler(commands=['clear'])
def send_clear(message):
    clears=random.choice(os.listdir('images'))

    with open(f'images/{clears}', 'rb') as f:  
        bot.send_photo(message.chat.id, f)  


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)



bot.polling()