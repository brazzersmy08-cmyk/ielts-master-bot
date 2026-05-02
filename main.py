# IELTS Bot Code

import os
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.contrib.fsm_storage.memory import MemoryStorage
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher import State, StatesGroup
from dotenv import load_dotenv

load_dotenv()

# Initialize bot and dispatcher
API_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
ADMIN_ID = os.getenv('ADMIN_ID')
CHANNELS = os.getenv('CHANNELS').split(',')

bot = Bot(token=API_TOKEN)
storage = MemoryStorage()
dispatcher = Dispatcher(bot, storage=storage)

# Setting up logging
logging.basicConfig(level=logging.INFO)

class Form(StatesGroup):
    name = State()
    email = State()

@dispatcher.message_handler(commands=['start'])
async def cmd_start(message: types.Message):
    await message.answer("Welcome to the IELTS bot!")

# Add more handlers and logic as needed

if __name__ == '__main__':
    from aiogram import executor
    executor.start_polling(dispatcher, skip_updates=True)
