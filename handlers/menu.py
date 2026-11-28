import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from vkbottle.bot import Bot, Message
from utils.logger import logger

async def register_handlers(bot: Bot):
    """Меню с payload (Задание №2 Middle)"""

    @bot.on.message(payload={"action": "rules"})
    async def rules_payload(message: Message):
        logger.info(f"Пользователь {message.from_id} нажал кнопку Правила")
        await message.answer("Правила чата: без спама и рекламы.")

    @bot.on.message(payload={"action": "help"})
    async def help_payload(message: Message):
        logger.info(f"Пользователь {message.from_id} нажал кнопку Помощь")
        await message.answer("Помощь: напиши 'правила' или 'привет'.")

    # Fallback: если payload неизвестен
    @bot.on.message(payload=True)
    async def unknown_payload(message: Message):
        await message.answer("Выбери кнопку из меню.")