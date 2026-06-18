import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.enums import content_type
from aiogram.filters import CommandStart

# Инициализируем бот и диспетчер по правилам v3
bot = Bot('8709738212:AAHOCtOyag3aMdcooppmh4J39zTmKEtWzbI')
dp = Dispatcher()  # В v3 bot в Dispatcher передавать не нужно

# Обработчик команды /start
@dp.message(F.text)
async def start(message: types.Message):
    #await message.answer('Hello')
    await message.reply('Hello')
    #file = open('/some.png', 'rb')
    #await message.answer_photo(file)

@dp.message(F.text)
async def start(message: types.Message):
    # 1. Создаем сборщик клавиатуры
    builder = ReplyKeyboardBuilder()
    
    # 2. Добавляем кнопки (исправлена опечатка 'marcum' -> 'markup')
    builder.add(KeyboardButton(text="Привет 👋"))
    builder.add(KeyboardButton(text="Как дела? 😊"))
    
    # Сжимаем клавиатуру, чтобы она не была на весь экран
    markup = builder.as_markup(resize_keyboard=True)
    
    # 3. Отправляем сообщение вместе с клавиатурой (строка 23)
    await message.reply('Выберите действие:', reply_markup=markup)

# Главная функция для асинхронного запуска
async def main():
    # Удаляем вебхуки и запускаем опрос сервера (polling)
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == '__main__':
    # Запуск асинхронного приложения
    asyncio.run(main())

