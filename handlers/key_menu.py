import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from vkbottle.bot import Bot, Message
from vkbottle import EMPTY_KEYBOARD

from keyboards.key import get_menu



async def register_handlers(bot: Bot):
    @bot.on.message(text=["меню", "menu"])
    async def rules_handler(message: Message):
        await message.answer("вот ваше меню", keyboard=get_menu())