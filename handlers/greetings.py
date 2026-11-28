import sys
from pathlib import Path
from keyboards.main_kb import get_payload_keyboard

sys.path.append(str(Path(__file__).parent.parent))

from vkbottle.bot import Bot, Message
from utils.logger import logger

async def register_handlers(bot: Bot):
    """Приветствия и правила (Задание №1 Junior)"""

    @bot.on.message(text=["привет", "здравствуй"])
    async def hello_handler(message: Message):
        logger.info(f"Пользователь {message.from_id} поздоровался")
        await message.answer("Привет! Напиши правила")

    @bot.on.message(text="правила")
    async def rules_handler(message: Message):
        logger.info(f"Пользователь {message.from_id} запросил правила")
        await message.answer(
            "Правила чата: без спама и рекламы.",
            keyboard=get_payload_keyboard()
        )