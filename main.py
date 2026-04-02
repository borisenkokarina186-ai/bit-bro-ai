import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Вставь сюда свой токен от BotFather
API_TOKEN = '8717458573:AAFBG7oMvwekvQ6ogZML_TaE9TDIQjZ8q_c'

# Настройка логирования, чтобы видеть ошибки в консоли
logging.basicConfig(level=logging.INFO)

# Инициализация бота и диспетчера
bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Обработка команды /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Бит-Бро на связи! 🚀\n\n"
        "Я работаю напрямую через GitHub. Теперь я могу стать намного умнее!\n"
        "Что мне сделать для тебя?"
    )

# Эхо-ответ (бот повторяет твои сообщения)
@dp.message()
async def echo(message: types.Message):
    await message.answer(f"Ты написал: {message.text}\nЯ пока только учусь, но скоро стану профи!")

async def main():
    # Запуск процесса поллинга (проверки новых сообщений)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logging.error("Бот остановлен!")


