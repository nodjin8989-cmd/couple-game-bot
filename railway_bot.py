# railway_bot.py
import os
import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
import random

# Токен из переменных окружения
API_TOKEN = os.getenv('TELEGRAM_TOKEN', '8348722589:AAHsTadP8bLYUUwqts2EAKEfmk8xcdbBTSc')

bot = telebot.TeleBot(API_TOKEN)
user_games = {}

class CoupleGame:
    def __init__(self):
        self.questions = [
            "Какая ваша первая совместная фотография?",
            "Где было ваше первое свидание?",
            "Что вас больше всего раздражает друг в друге?",
            "Какая ваша общая мечта?",
            "Какой самый романтичный поступок был в ваших отношениях?",
            "Что вас больше всего привлекает друг в друге?",
            "Какая ваша любимая совместная традиция?",
            "Как вы помиряетесь после ссоры?",
            "Что для вас значит 'идеальный вечер' вместе?",
            "Какое ваше самое запоминающееся путешествие?",
        ]
        self.used_questions = []

    def get_random_question(self):
        available = [q for q in self.questions if q not in self.used_questions]
        if not available:
            self.used_questions = []
            available = self.questions
        question = random.choice(available)
        self.used_questions.append(question)
        return question

def create_main_keyboard():
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(KeyboardButton("🎲 Начать игру"))
    return keyboard

def create_game_keyboard():
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(KeyboardButton("➡️ Следующий вопрос"))
    keyboard.add(KeyboardButton("🔄 Начать заново"))
    keyboard.add(KeyboardButton("🏠 В главное меню"))
    return keyboard

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = """
    💕 *Игра для пар* 💕

    *Как играть:*
    1. Нажмите "🎲 Начать игру"
    2. Читайте вопрос и обсуждайте его вместе
    3. Когда будете готовы - нажмите "➡️ Следующий вопрос"
    4. Отвечайте честно и слушайте друг друга!

    💬 *Обсуждайте, слушайте, сближайтесь!*
    """
    bot.send_message(
        message.chat.id, 
        welcome_text, 
        parse_mode='Markdown',
        reply_markup=create_main_keyboard()
    )

@bot.message_handler(func=lambda message: message.text == "🎲 Начать игру")
def start_game(message):
    chat_id = message.chat.id
    user_games[chat_id] = CoupleGame()
    question = user_games[chat_id].get_random_question()
    
    response = f"💖 *Первый вопрос:*\n\n{question}\n\n*Обсудите вопрос вместе и нажмите 'Следующий вопрос', когда будете готовы!*"
    bot.send_message(
        chat_id, 
        response, 
        parse_mode='Markdown',
        reply_markup=create_game_keyboard()
    )

@bot.message_handler(func=lambda message: message.text == "➡️ Следующий вопрос")
def next_question(message):
    chat_id = message.chat.id
    if chat_id in user_games:
        question = user_games[chat_id].get_random_question()
        bot.send_message(
            chat_id, 
            f"💖 *Следующий вопрос:*\n\n{question}\n\n*Обсудите и нажимайте 'Следующий вопрос'!*", 
            parse_mode='Markdown',
            reply_markup=create_game_keyboard()
        )
    else:
        start_game(message)

@bot.message_handler(func=lambda message: message.text == "🔄 Начать заново")
def restart_game(message):
    start_game(message)

@bot.message_handler(func=lambda message: message.text == "🏠 В главное меню")
def main_menu(message):
    chat_id = message.chat.id
    if chat_id in user_games:
        del user_games[chat_id]
    send_welcome(message)

@bot.message_handler(func=lambda message: True)
def handle_other_messages(message):
    chat_id = message.chat.id
    if chat_id in user_games:
        bot.send_message(chat_id, "Используйте кнопки для управления игрой! 🎮", reply_markup=create_game_keyboard())
    else:
        bot.send_message(chat_id, "Нажмите '🎲 Начать игру', чтобы начать!", reply_markup=create_main_keyboard())

print("🤖 Бот запускается на Railway...")
bot.infinity_polling()