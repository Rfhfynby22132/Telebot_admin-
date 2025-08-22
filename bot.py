from config import TOKEN
from random import choice
import telebot 
import random

# Класс Car 
class Cars:
        def __init__(self, color, brand):
            self.color = color
            self.brand = brand
        
        def info(self):
             return f"Машина: {self.brand}\nЦвет: {self.color}"


# Списки цветов и марок для случайной генерации (если нужно)
car_color = ['Blue','Red','White','Black']
car_brands = ['BMW', 'Mercedes', 'Bugatti', 'Lamborghini']


bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id,'Всем привет')

@bot.message_handler(commands=['photo']) #-- фото 
def photo(message):
    bot.send_photo(message.chat.id,'https://printskrin.ru/i/hohary')

@bot.message_handler(commands=['sticker']) #-- стикер 
def sticker(message):
    bot.send_sticker(message.chat.id,'CAACAgIAAxkBAAEPGbpolf6hBExcekc7n9jFAVpyOtiEmAACBQADm0VGMpgPP7NFS4wTNgQ')

@bot.message_handler(commands=['audio'])
def video(message):
    bot.send_video(message.chat.id,video=open('C:/Test.3/audio/smaher_-_ESTA_NOCHE_79364079.mp3','rb'))

@bot.message_handler(commands=['coin'])
def coin_handler(message):
    coin = choice(['Орел','Решка'])
    bot.reply_to(message, coin)



@bot.message_handler(commands=['car'])
def car_handler(message):
    args_text = telebot.util.extract_arguments(message.text)
    
    if not args_text:
        # Если аргументов нет, создаем случайную машину
        color = random.choice(car_color)
        brand = random.choice(car_brands)
        car = Cars(color, brand)
        bot.send_message(message.chat.id, f"Случайная машина:\n{car.info()}")
        return
    
    # Аргемент цвет и марки
    parts = args_text.split(maxsplit=1)
    
    if len(parts) < 2:
        bot.reply_to(message, "❌ Укажите и цвет, и марку машины\nПример: /car серебристый BMW")
        return
    
    color, brand = parts[0], parts[1]
    car = Cars(color.strip(), brand.strip())
    
    # Информацию о машине
    bot.send_message(message.chat.id, car.info())
    
        
    telebot.util.extract_arguments(message.text)





bot.infinity_polling()

