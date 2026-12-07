import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from vkbottle.bot import Bot, Message
from utils.logger import logger
from keyboards.keyboards2_0 import get_menu_keyboard
async def register_handlers(bot: Bot):
    
    
    # здесь включаем клаву
    @bot.on.message(text=["меню", "menu"])
    async def rules_handler(message: Message):
        logger.info(f"Пользователь {message.from_id} запросил правила")
        await message.answer(
            "Правила чата: без спама и рекламы.",
            keyboard=get_menu_keyboard()
        )
    

    # здесь пишем обработчики с пейлауд для клавы
   
    @bot.on.message(payload={"action": "rules"})
    async def rules_payload(message: Message):
        logger.info(f"Пользователь {message.from_id} нажал кнопку Правила")
        await message.answer("Правила с пейлоуд")

    @bot.on.message(payload={"action": "help"})
    async def help_payload(message: Message):
        logger.info(f"Пользователь {message.from_id} нажал кнопку Помощь")
        await message.answer("Помощь: напиши 'правила' или 'привет'.")

    # Fallback: если payload неизвестен
    @bot.on.message(payload=True)
    async def unknown_payload(message: Message):
        await message.answer("Выбери кнопку из меню.")