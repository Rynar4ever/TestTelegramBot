import telebot
import json
import requests

bot = telebot.TeleBot('8592262509:AAEKYGxh22V7wFnnmJo9PkmVR-cFhK9Zmlo') # @WheaserShowerBot
Weather_API = '6cc02761cac710f89972fcf5983ce495'

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id, 'Привет, Я - бот, который напишет погоду в определенном городе. Достаточно написать в чат свой город и я с радостью оправлю тебе погоду с этого города!')

@bot.message_handler(content_types=['text'])
def get_weather(message):
    city = message.text.strip()
    weather = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={Weather_API}&units=metric&lang=ru')
    data = json.loads(weather.text)
    bot.reply_to(t'Погода в текущем городе {city}: {data["main"]["temp"]}')

bot.polling(none_stop=True)